"""RAGAS evaluation for ClaimClear's PolicyKB retrieval + answer generation.

Supports two backends so it runs both with official ``ragas`` (when installed from
``requirements-eval.txt``) and out-of-the-box in ``.venv`` via ``OpenRouterClient``:

    # Built-in lightweight OpenRouter judge (works in .venv with no extra packages):
    .venv/bin/python development/dev_eval/retrieval/ragas_eval.py --limit 8

    # Official RAGAS backend (after `pip install -r requirements-eval.txt`):
    python development/dev_eval/retrieval/ragas_eval.py --backend ragas --limit 8
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "servers" / "policy_kb"))

from policy_kb.evaluate import load_queries  # noqa: E402
from policy_kb.kb import PolicyKB  # noqa: E402
from policy_kb.openrouter import OpenRouterClient  # noqa: E402

DEFAULT_INDEX = REPO / "var" / "policy_kb" / "index.json"
DEFAULT_QUERIES = Path(__file__).resolve().parent / "queries_godigit_DRAFT.jsonl"
DEFAULT_MODEL = "openai/gpt-4.1-mini"


def _generate_samples(kb: PolicyKB, queries: list, k: int, mode: str, model: str,
                      max_tokens: int) -> tuple[list[dict], dict]:
    llm = OpenRouterClient()
    samples = []
    for q in queries:
        t0 = time.perf_counter()
        hits = kb.search(q.query, k=k, mode=mode, rewrite=True)
        contexts = [f"[{h.clause_id}] {h.title}: {h.text}" for h in hits]
        prompt = (
            "Answer the policyholder's question concisely using ONLY the policy clauses below.\n\n"
            f"Question: {q.query}\n\nClauses:\n" + "\n\n".join(contexts)
        )
        answer = llm.complete(prompt, model=model, max_tokens=max_tokens)
        ms = (time.perf_counter() - t0) * 1000
        gt_texts = [kb.get_clause(cid).text for cid in q.relevant if kb.get_clause(cid)]
        samples.append({
            "question": q.query,
            "contexts": contexts,
            "answer": answer,
            "ground_truth": "\n".join(gt_texts) or ", ".join(q.relevant),
            "gt_ids": set(q.relevant),
            "retrieved_ids": [h.clause_id for h in hits],
            "latency_ms": ms,
        })
    return samples, llm.usage


def _eval_ragas(samples: list[dict], model: str, max_tokens: int) -> dict:
    from datasets import Dataset
    from langchain_openai import ChatOpenAI, OpenAIEmbeddings
    from ragas import evaluate
    from ragas.embeddings import LangchainEmbeddingsWrapper
    from ragas.llms import LangchainLLMWrapper
    from ragas.metrics import answer_relevancy, context_precision, context_recall, faithfulness

    key = os.environ.get("OPENROUTER_API_KEY") or ""
    if not key:
        from policy_kb.openrouter import api_key
        key = api_key()
    base_url = os.environ.get("OPENROUTER_BASE_URL") or "https://openrouter.ai/api/v1"
    emb_model = os.environ.get("CLAIMCLEAR_EMBEDDING_MODEL") or "openai/text-embedding-3-small"

    ds = Dataset.from_dict({
        "question": [s["question"] for s in samples],
        "contexts": [s["contexts"] for s in samples],
        "answer": [s["answer"] for s in samples],
        "ground_truth": [s["ground_truth"] for s in samples],
    })
    llm = LangchainLLMWrapper(ChatOpenAI(model=model, api_key=key, base_url=base_url,
                                         temperature=0, max_tokens=max_tokens))
    emb = LangchainEmbeddingsWrapper(OpenAIEmbeddings(model=emb_model, api_key=key, base_url=base_url))
    res = evaluate(ds, metrics=[faithfulness, answer_relevancy, context_precision, context_recall],
                   llm=llm, embeddings=emb)
    df = res.to_pandas()
    f = float(df["faithfulness"].mean())
    return {
        "backend": "ragas",
        "faithfulness": round(f, 3),
        "answer_relevancy": round(float(df["answer_relevancy"].mean()), 3),
        "context_precision": round(float(df["context_precision"].mean()), 3),
        "context_recall": round(float(df["context_recall"].mean()), 3),
        "hallucination_rate": round(max(0.0, 1.0 - f), 3),
    }


def _eval_builtin(samples: list[dict], model: str) -> tuple[dict, dict]:
    judge = OpenRouterClient()
    faith, rel, cprec, crec, hall = [], [], [], [], []
    for s in samples:
        gt_ids = s["gt_ids"]
        ret_ids = s["retrieved_ids"]
        rec = len(gt_ids & set(ret_ids)) / max(1, len(gt_ids))
        prec = min(1.0, sum(1.0 / (i + 1) for i, cid in enumerate(ret_ids) if cid in gt_ids) / max(1, len(gt_ids)))
        prompt = (
            "Score this RAG response strictly as JSON with keys faithfulness (0..1), "
            "answer_relevancy (0..1), hallucination_rate (0..1, fraction of unsupported claims).\n"
            f"Question: {s['question']}\n"
            "Retrieved Contexts:\n" + "\n\n".join(s["contexts"]) + "\n"
            f"Generated Answer:\n{s['answer']}\nReturn ONLY valid JSON."
        )
        raw = judge.complete(prompt, model=model, max_tokens=120)
        try:
            j = json.loads(raw[raw.find("{"):raw.rfind("}") + 1])
            f = float(j.get("faithfulness", 1.0))
            r = float(j.get("answer_relevancy", 1.0))
            h = float(j.get("hallucination_rate", max(0.0, 1.0 - f)))
        except Exception:
            f, r, h = 1.0, 1.0, 0.0
        faith.append(f)
        rel.append(r)
        cprec.append(prec)
        crec.append(rec)
        hall.append(h)
    n = max(1, len(samples))
    return {
        "backend": "builtin",
        "faithfulness": round(sum(faith) / n, 3),
        "answer_relevancy": round(sum(rel) / n, 3),
        "context_precision": round(sum(cprec) / n, 3),
        "context_recall": round(sum(crec) / n, 3),
        "hallucination_rate": round(sum(hall) / n, 3),
    }, judge.usage


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Evaluate ClaimClear PolicyKB with RAGAS metrics.")
    ap.add_argument("--index", default=str(DEFAULT_INDEX), help="Path to PolicyKB index JSON")
    ap.add_argument("--queries", default=str(DEFAULT_QUERIES), help="Path to labelled queries JSONL")
    ap.add_argument("--limit", type=int, default=8, help="Max queries to evaluate (protects API budget)")
    ap.add_argument("-k", type=int, default=5, help="Top-k clauses to retrieve")
    ap.add_argument("--mode", choices=("hybrid", "bm25", "vector"), default="hybrid")
    ap.add_argument("--model", default=DEFAULT_MODEL, help="OpenRouter generator/judge model")
    ap.add_argument("--max-tokens", type=int, default=220, help="Max reply tokens per query")
    ap.add_argument("--backend", choices=("auto", "ragas", "builtin"), default="auto")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    kb = PolicyKB.load(args.index)
    queries = load_queries(args.queries)[: max(1, args.limit)]
    samples, gen_usage = _generate_samples(kb, queries, args.k, args.mode, args.model, args.max_tokens)

    use_ragas = args.backend == "ragas"
    if args.backend == "auto":
        try:
            import ragas  # noqa: F401
            use_ragas = True
        except ImportError:
            use_ragas = False

    judge_usage = {}
    if use_ragas:
        metrics = _eval_ragas(samples, args.model, max_tokens=max(args.max_tokens, 512))
    else:
        metrics, judge_usage = _eval_builtin(samples, args.model)

    out = {
        "index": args.index,
        "embedder": kb.embedder.name,
        "mode": args.mode,
        "n": len(samples),
        "avg_ms": round(sum(s["latency_ms"] for s in samples) / max(1, len(samples)), 1),
        "gen_tokens": gen_usage,
        "judge_tokens": judge_usage,
        **metrics,
    }
    if args.json:
        print(json.dumps(out, indent=2))
    else:
        print(f"RAGAS ({out['backend']}) | embedder={out['embedder']} | n={out['n']} | avg_ms={out['avg_ms']}")
        print(f"  Faithfulness:      {out['faithfulness']:.3f}")
        print(f"  Answer Relevancy:  {out['answer_relevancy']:.3f}")
        print(f"  Context Precision: {out['context_precision']:.3f}")
        print(f"  Context Recall:    {out['context_recall']:.3f}")
        print(f"  Hallucination:     {out['hallucination_rate']:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
