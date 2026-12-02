"""Map ``Complete_Dataset`` (Member 1's master copy, ``CC_DEV_*`` / ``CC_EVAL_*``) to the standard format the runners,
case-records and the evaluation scripts read, so the whole system can be tested on it.

    .venv/Scripts/python.exe scripts/complete_dataset.py                 # writes var/complete_dataset/ (not committed)
    .venv/Scripts/python.exe scripts/complete_dataset.py --check-only    # matching and answer checks, nothing written

Each Complete_Dataset case is matched to its counterpart in the standard dataset (``development/dev_data/dataset``,
split ``dev`` for Golden_Development and the local ``heldout`` split for Golden_Evaluation) by the bill's SHA-256 and
the settlement letter's text. From Complete_Dataset it takes the documents (the master copy) and the answer key
(``gold.json``); from the counterpart it takes what Complete_Dataset does not hold in a machine-readable form: the
policy record and claim history (``reference/``), the document roles and, for synthetic cases, the printed fields the
development stand-in reader uses. Output, one split per folder, in the standard layout:

    var/complete_dataset/dev/      Golden_Development: cases/<CC_ID>/..., answers/<CC_ID>.json, cases.json, reference/
    var/complete_dataset/heldout/  Golden_Evaluation (only when the local heldout split exists; never committed)
    var/complete_dataset/dataset_map.json   CC_ID -> counterpart case ID, and every check's result

Cases with no counterpart (the 17 Golden Evaluation additions, kept unseen for the final run) are listed and left
out. The Red Team is not mapped: it is scored on security behaviour by ``ui_chainlit/ui_judge_eval.py``.

Run a split through the whole system (fixed workflow and the multi-agent graph) with
``CLAIMCLEAR_DATASET=var/complete_dataset`` and ``CLAIMCLEAR_SPLIT=dev`` (or ``heldout``), see ``development/dev_eval/dev_cases/run.py``.
Standard library only (PyMuPDF for the letter text when available).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
COMPLETE = REPO / "Complete_Dataset"
STANDARD = REPO / "development" / "dev_data" / "dataset"
OUT = REPO / "var" / "complete_dataset"
sys.path.insert(0, str(REPO / "scripts"))
import dataset  # noqa: E402  (OVERALL_VERDICT, ROW_VERDICT, role_of: the same mapping as the standard build)

# output split -> (Complete_Dataset folder, counterpart split); the standard split names, so case-records registers them
SPLITS = {"dev": ("Golden_Development", "dev"), "heldout": ("Golden_Evaluation", "heldout")}
# Complete_Dataset file name (number prefix dropped) -> standard file name
STANDARD_NAME = {"itemised_bill": "bill", "policy_schedule": "policy_schedule", "settlement_letter": "settlement_letter",
                 "policy_wording": "policy_wording", "discharge_summary": "discharge_summary", "other_bills": "other_bills",
                 "earlier_settlement_1": "earlier_settlement_1", "earlier_settlement_2": "earlier_settlement_2",
                 "supporting_evidence": "supporting_evidence"}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text(path: Path) -> str:
    try:
        import fitz  # PyMuPDF
    except ImportError:
        return sha(path)
    with fitz.open(path) as doc:
        return re.sub(r"\s+", " ", "".join(p.get_text() for p in doc)).strip()


def standard_name(name: str) -> str | None:
    stem, ext = Path(name).stem, Path(name).suffix.lower()
    base = STANDARD_NAME.get(re.sub(r"^\d+_", "", stem))
    return base + ext if base else None


def expected_from_gold(gold: dict) -> dict:
    """The standard answer's ``expected`` block from a gold.json (as scripts/dataset.py builds it)."""
    rows = []
    for d in gold.get("letter_deductions", []):
        rows.append({"particulars": d["deduction"], "amount": d["amount"], "verdict": dataset.ROW_VERDICT[d["verdict"]],
                     "verdict_source": d["verdict"], "correct_amount": d.get("correct_amount"), "why": d.get("why", "")})
    paid, payable = gold.get("insurer_paid"), gold.get("payable")
    return {"overall_verdict": dataset.OVERALL_VERDICT[gold["overall"]], "overall_verdict_source": gold["overall"],
            "policy_payable": payable, "insurer_paid": paid,
            "gap": (payable - paid) if payable is not None and paid is not None else None,
            "deductions": rows, "notes": gold.get("notes", "")}


def amounts(t: str) -> frozenset:
    """The amounts printed on a document: survives re-formatting and renaming (ClaimSense -> ClaimClear)."""
    return frozenset(re.findall(r"\d[\d,]{3,}", t))


def load_standard(split: str):
    root = STANDARD / split
    if not (root / "cases.json").exists():
        return None
    cases = json.loads((root / "cases.json").read_text(encoding="utf-8"))["cases"]
    by_key, by_amounts = {}, {}
    for c in cases:
        docs = {d["role"]: d for d in c["documents"]}
        bills = [d for d in c["documents"] if d["file"].startswith("bill")]
        letter = docs.get("settlement_letter")
        if bills and letter:
            key = (bills[0]["sha256"], text(root / "cases" / c["case_id"] / letter["file"]))
            by_key[key] = c
            by_amounts.setdefault(amounts(text(root / "cases" / c["case_id"] / bills[0]["file"])), []).append(c)
    return root, cases, (by_key, by_amounts)


def map_split(name: str, write: bool) -> dict:
    folder, std_split = SPLITS[name]
    std = load_standard(std_split)
    report = {"split": name, "source": f"Complete_Dataset/{folder}", "counterpart_split": std_split,
              "mapped": {}, "no_counterpart": [], "answer_checks": {}}
    if std is None:
        report["skipped"] = f"development/dev_data/dataset/{std_split} not present"
        return report
    std_root, _, (by_key, by_amounts) = std
    out = OUT / name
    if write:
        shutil.rmtree(out, ignore_errors=True)
        (out / "cases").mkdir(parents=True)
        (out / "answers").mkdir()
        (out / "reference").mkdir()
    index, rename = [], {}
    for case_dir in sorted(p for p in (COMPLETE / folder).iterdir() if p.is_dir()):
        cc = case_dir.name
        files = {p.name: p for p in case_dir.iterdir() if p.is_file() and p.suffix.lower() in dataset.MEDIA}
        bill = next((p for n, p in files.items() if n.startswith("02_itemised_bill")), None)
        letter = next((p for n, p in files.items() if n.startswith("03_settlement_letter")), None)
        match = by_key.get((sha(bill), text(letter))) if bill and letter else None
        how = "bill file and letter text"
        if not match and bill and bill.suffix.lower() == ".pdf":        # re-formatted documents: same printed amounts
            cands = by_amounts.get(amounts(text(bill)), [])
            match, how = (cands[0], "printed bill amounts (documents re-formatted)") if len(cands) == 1 else (None, "")
        if not match:
            report["no_counterpart"].append(cc)
            continue
        cid = match["case_id"]
        rename[cid] = cc
        report["mapped"][cc] = {"counterpart": cid, "matched_by": how}
        std_answer = json.loads((std_root / "answers" / f"{cid}.json").read_text(encoding="utf-8"))
        gold = json.loads((case_dir / "answer" / "gold.json").read_text(encoding="utf-8"))
        exp_gold = expected_from_gold(gold)
        exp_std = std_answer.get("expected") or {}
        # Answer checks: Complete_Dataset's gold vs the counterpart's answer.
        diffs = [f"{k}: gold {exp_gold[k]} vs standard {exp_std.get(k)}" for k in ("overall_verdict", "policy_payable", "insurer_paid")
                 if exp_gold[k] != exp_std.get(k)]
        if std_answer["source"] == "gen-data":
            gr = [(d["amount"], d["verdict"], d["correct_amount"]) for d in exp_gold["deductions"]]
            sr = [(d["amount"], d["verdict"], d.get("correct_amount")) for d in exp_std.get("deductions", [])]
            if gr != sr:
                diffs.append("letter rows differ")
        report["answer_checks"][cc] = diffs or "agree"
        roles = {d["file"]: d["role"] for d in match["documents"]}
        entries = []
        for n, p in sorted(files.items()):
            std_n = standard_name(n)
            if std_n is None or std_n not in roles:     # e.g. the wording copy the synthetic counterparts keep apart
                continue
            entries.append({"file": std_n, "role": roles[std_n], "sha256": sha(p), "bytes": p.stat().st_size})
            if write:
                (out / "cases" / cc).mkdir(exist_ok=True)
                shutil.copyfile(p, out / "cases" / cc / std_n)
        missing = sorted(set(roles) - {e["file"] for e in entries})
        if missing:
            report["answer_checks"][cc] = (diffs or []) + [f"documents missing in Complete_Dataset: {missing}"]
        index.append({**{k: v for k, v in match.items() if k not in ("case_id", "documents")}, "case_id": cc,
                      "documents": entries})
        if std_answer["source"] == "gen-data":
            expected = exp_gold                          # the answer key is Complete_Dataset's gold
        else:
            # synthetic: the counterpart's rows (it keeps a rejection apart from the letter rows, as the scorer
            # expects), with the overall verdict and the amounts from Complete_Dataset's gold
            expected = {**exp_std, **{k: exp_gold[k] for k in ("overall_verdict", "policy_payable", "insurer_paid", "gap")}}
        answer = {**std_answer, "case_id": cc, "split": name, "source_case": cid, "expected": expected}
        if write:
            (out / "answers" / f"{cc}.json").write_text(json.dumps(answer, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if write:
        for ref in ("policies.json", "claim_history.json"):
            records = json.loads((std_root / "reference" / ref).read_text(encoding="utf-8"))
            for r in records:                       # records tied to one case carry its new ID
                if r.get("case_id") in rename:
                    r["case_id"] = rename[r["case_id"]]
            (out / "reference" / ref).write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (out / "cases.json").write_text(json.dumps({
            "split": name, "case_count": len(index),
            "note": f"Mapped from Complete_Dataset/{folder} by scripts/complete_dataset.py; documents and answer keys from "
                    "Complete_Dataset, policy records and claim history from the standard dataset.",
            "cases": sorted(index, key=lambda c: c["case_id"])}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check-only", action="store_true", help="match and check, write nothing")
    a = ap.parse_args(argv)
    write = not a.check_only
    reports = [map_split(n, write) for n in SPLITS]
    if write:
        OUT.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(STANDARD / "policy_rules.json", OUT / "policy_rules.json")
        (OUT / "dataset_map.json").write_text(json.dumps(reports, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for r in reports:
        if "skipped" in r:
            print(f"{r['split']}: skipped ({r['skipped']})")
            continue
        bad = {k: v for k, v in r["answer_checks"].items() if v != "agree"}
        print(f"{r['split']}: {len(r['mapped'])} mapped, {len(r['no_counterpart'])} without a counterpart; "
              f"answers agree on {len(r['mapped']) - len(bad)}/{len(r['mapped'])}")
        for k, v in bad.items():
            print(f"   {k}: {v}")
    if write:
        print(f"written to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
