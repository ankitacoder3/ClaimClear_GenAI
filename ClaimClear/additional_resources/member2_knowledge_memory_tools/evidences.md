# Team Member 2 (Deepshikha Yadav): evidence

Knowledge, memory, MCP servers, shared contracts, toolkit, retrieval/RAGAS evaluation, and extraction hardening.

**What role 2 owns:** All five MCP servers (`settlement-engine`, `case-records`, `policy-kb`, `insurer-portal`, `document-reader`), shared schemas/contracts (`claimclear_contracts`), agent toolkit with permission scoping (`claimclear_tools`), long-term and episodic memory (`claimclear_memory` + `memory_policy.md`), `start.py` / `start_llm.py`, and E4 Signature 1 evaluation.

**Work log:** [contribution log, Team Member 2](../../Problem_Description/contribution_log.md#team-member-2-deepshikha-yadav-knowledge-memory-and-tools).

## Links

| Resource | Location / URL | Evidence / Reference |
|---|---|---|
| Live app | https://mithuntnt-iitb-genai-team5.hf.space | [Row-by-row bill comparison UI](../shared/screenshots/ui2_4_row_by_row.jpg) |
| Source code | https://github.com/ankitacoder3/ClaimClear_GenAI | [Member 2 docs overview](overview.md) |
| Member 2 CI | https://github.com/ankitacoder3/ClaimClear_GenAI/actions | [member2.yml](../../../.github/workflows/member2.yml), [CI green](../member4_ui_security_deployment/evidence/3_2_ci_green_with_eval_gate_github.jpg) |
| Testing & benchmarks | [testing_guide.md](testing_guide.md) | Retrieval (`n=35`), OCR, Reranker, RAGAS & full test suites |

## Overview

| # | Deliverable | Evidence asked for | Status | Evidence here |
|---|---|---|---|---|
| **1** | **Tools, MCP Servers & Contracts** | | | |
| 1.1 | Five MCP servers + integration + contracts | Real tool schemas, typed errors, Decimal math | ✅ All 5 servers + contracts | [MCP & contracts tests](evidence/1_1_mcp_servers_tests.txt), [servers_integration.md](servers_integration.md), [contracts.md](contracts.md) |
| 1.2 | Settlement engine (52 methods) | Deterministic payout, hypothesis matching, integrity checks | ✅ 357 passed, 6 skipped | [settlement_engine.md](settlement_engine.md), [bill comparison UI](../shared/screenshots/ui2_3_what_i_found.jpg) |
| 1.3 | Agent toolkit + least privilege | Per-agent allow-list, single MCP session per server | ✅ 50 passed live | [toolkit.md](toolkit.md), [agents.py](../../agents/toolkit/claimclear_tools/agents.py) |
| 1.4 | Document reader + case records | PDF/OCR spans, 6 hidden-text rules, case store | ✅ 69 + 31 passed | [document_reader.md](document_reader.md), [case_records.md](case_records.md) |
| **2** | **Policy Knowledge Base (`policy_kb`)** | | | |
| 2.1 | Hybrid retrieval + reranker | BM25 + vectors + RRF + Precision@K / MAP@K + reranker | ✅ 113 passed; `0.933` Recall@5 | [policy_kb.md](policy_kb.md), [testing_guide.md](testing_guide.md#9-model-retrieval-ocr--ragas-benchmark-comparison-all-35-queries) |
| 2.2 | RAGAS + Generator LLM eval (`n=35`) | Faithfulness, relevancy, context precision/recall, hallucination | ✅ `0.999` faithfulness (`bge-small`) | [ragas_eval.py](../../development/dev_eval/retrieval/ragas_eval.py), [benchmarks](testing_guide.md#c-ragas-evaluation-across-all-4-embedders-n35-queries-generator--judge-openaigpt-41-mini) |
| **3** | **Memory & Privacy Policy** | | | |
| 3.1 | Long-term + episodic memory & eval | Consent-gated storage, scrubbed topics, memory on/off | ✅ 72 passed, 42 skipped | [memory tests](evidence/3_1_memory_tests.txt), [evaluation_memory_on_off.md](evaluation_memory_on_off.md), [memory.md](memory.md) |
| 3.2 | User-facing memory policy | Retention windows, PII exclusions, user controls | ✅ `memory-policy-v2` | [memory_policy.md](memory_policy.md) |
| **4** | **Evals, Hardening & CI** | | | |
| 4.1 | C0 dev eval + E4 Signature 1 | 42 dev cases + Signature 1 ON vs OFF ablation | ✅ 41/42 C0; 40/42 ON vs 20–24/42 OFF | [evaluation_dev_cases.md](evaluation_dev_cases.md), [E4 Signature 1](../member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E4_signature1_ablation.md), [history.csv](../../development/dev_eval/signature1_ablation/results/history.csv) |
| 4.2 | Golden Evaluation extraction & CI fixes | Normalise IDs/signs/`qty`; pin `opentelemetry-sdk<1.46` | ✅ 103 passed; CI + Docker green | [extraction & auditor tests](evidence/4_1_extraction_auditor_tests.txt), [requirements-ui.txt](../../requirements-ui.txt) |

---

## 1. Tools, MCP Servers & Contracts

### 1.1 Five MCP servers & shared contracts

ClaimClear separates all non-LLM computation and storage into five typed MCP servers (`ClaimClear/servers/`), unified by `claimclear_contracts` (`tool_schemas.json`, `CaseState`, handoffs, `verdicts.py`, `identifiers.py`):

| Server (port) | Responsibility | Test result (`evidence/1_1_mcp_servers_tests.txt`) |
|---|---|---|
| `settlement-engine` (`:8101`) | 12-step policy payable + 52 calculation methods in `Decimal` | **357 passed, 6 skipped** *(held-out split absent)* |
| `case-records` (`:8102`) | Case files, policy schedules, claim history (SQLite/PostgreSQL/MinIO) | **31 passed, 35 skipped** *(held-out + PG)* |
| `policy-kb` (`:8103`) | Clause ingestion, BM25 + vectors + RRF retrieval, rule maps | **113 passed, 4 skipped** *(PG + LangChain)* |
| `insurer-portal` (`:8104`) | Gated `file_grievance` & `grievance_status` (`DryRunPortal`) | **13 passed** |
| `document-reader` (`:8105`) | PyMuPDF spans, Tesseract OCR, 6 hidden-text separation rules | **69 passed, 11 skipped** *(held-out split absent)* |
| `claimclear_contracts` | Pinned tool JSON schemas & shared look-alike identifier table | **22 passed** |
| `claimclear_tools` (`agents/toolkit`) | Persistent MCP sessions & per-agent tool scoping (`AGENT_TOOLS`) | **50 passed** |

Full raw test log: [1_1_mcp_servers_tests.txt](evidence/1_1_mcp_servers_tests.txt).

### 1.2 Settlement engine & UI row-by-row bill comparison

Every rupee figure comes from `Decimal` arithmetic (`settlement-engine`), covering cumulative bonus, modern-treatment sub-limits, conditional items, duplicate claims, and document integrity checks (`discharge < admission`). UI2 displays these outputs in the verdict table and row-by-row bill comparison (`ui_chainlit/findings.py`):

| Verdict table (`SET-01`) | Row-by-row comparison & calculation methods |
|---|---|
| ![Verdict table](../shared/screenshots/ui2_3_what_i_found.jpg) | ![Row-by-row comparison](../shared/screenshots/ui2_4_row_by_row.jpg) |

---

## 2. Policy Knowledge Base (`policy_kb`)

### 2.1 Retrieval & reranker benchmark (`n=35` Go Digit queries, `k=5`, `hybrid + glossary`)

Evaluated across `127` clauses of Go Digit `GODHLIP24179V022324` (`ClaimClear/development/dev_eval/retrieval/queries_godigit_DRAFT.jsonl`; full tables in [testing_guide.md](testing_guide.md#9-model-retrieval-ocr--ragas-benchmark-comparison-all-35-queries)):

| Embedder | Reranker | Recall@5 | Precision@5 | MAP@5 | Hit@5 | MRR | Latency |
|---|---|---:|---:|---:|---:|---:|---|
| `hashing-1024` *(offline default)* | None | 0.752 | 0.177 | 0.554 | 0.800 | 0.582 | `41.0 ms/q` |
| `hashing-1024` | `FastEmbedReranker` | 0.890 | 0.211 | 0.715 | 0.943 | 0.760 | `10,671.3 ms/q` |
| **`fastembed:BAAI/bge-small-en-v1.5`** *(local ONNX)* | **None** | **0.933** | **0.223** | **0.787** | **0.971** | **0.814** | `144.9 ms/q` *(16.3 ms hybrid)* |
| `fastembed:BAAI/bge-small-en-v1.5` | `FastEmbedReranker` | 0.862 | 0.200 | 0.706 | 0.914 | 0.755 | `13,116.8 ms/q` |
| `openai/text-embedding-3-small` *(API)* | None | **0.933** | **0.223** | 0.746 | **0.971** | 0.764 | `~1.19 s` single |
| `qwen/qwen3-embedding-8b` *(API)* | None | **0.933** | **0.223** | 0.749 | **0.971** | 0.776 | `~3.90 s` single |

### 2.2 RAGAS evaluation across embedders & generator LLMs (`n=35`)

| Configuration (`n=35` queries) | Faithfulness | Answer Relevancy | Context Precision | Context Recall | Hallucination | Avg E2E |
|---|---:|---:|---:|---:|---:|---|
| **`fastembed:BAAI/bge-small-en-v1.5`** (`gpt-4.1-mini`) | **0.999** | **0.997** | **0.764** | **0.933** | **0.001** | **2,382.6 ms** |
| `qwen/qwen3-embedding-8b` (`gpt-4.1-mini`) | 0.996 | 0.989 | 0.740 | **0.933** | 0.004 | 2,787.7 ms |
| `openai/text-embedding-3-small` (`gpt-4.1-mini`) | 0.994 | 0.991 | 0.724 | **0.933** | 0.006 | 2,604.5 ms |
| `hashing-1024` (`gpt-4.1-mini`) | 0.991 | 0.983 | 0.543 | 0.752 | 0.006 | 2,896.5 ms |
| Generator `openai/gpt-6-luna` (`text-embedding-3-small`) | **0.999** | 0.991 | 0.724 | 0.933 | **0.001** | 3,964.4 ms |

---

## 3. Memory & Privacy Policy

### 3.1 Long-term & episodic memory (`claimclear_memory`)

- **Consent gating:** `Services.memory_for(user_id)` returns `UserMemory` only with consent to `memory-policy-v2`; otherwise `NoMemory`.
- **Tests:** **72 passed, 42 skipped** *(PostgreSQL tests skipped cleanly without PG instance)* — raw output in [3_1_memory_tests.txt](evidence/3_1_memory_tests.txt).
- **Memory ON vs. OFF eval** (`development/dev_eval/memory_on_off/results/memory_on_off_2026-11-13.md`): `19/20` (`95.0%`) verdicts right and `19/19` (`0.00` MAE) disputable amounts across all runs, persisting 19 claims under consent and injecting prior context where relevant.

### 3.2 User-facing policy (`memory_policy.md`)

- **Never stored:** User name/phone/email/address, raw PDFs, hidden text, grievance letter body (only its `SHA-256` hash), or model-invented figures. Episodic topic summaries (`≤ 600` chars) strip numbers, rupee amounts, dates, phones, and emails before storage.
- **Retention:** `730` days for checked claims, `365` days for closed complaints / inactive accounts, `180` days (`≤ 200` LRU) for topic summaries, plus one-click "forget my data".

---

## 4. Evals, Extraction Hardening & CI

### 4.1 Whole-app dev eval (C0) & E4 Signature 1 ablation

- **C0 Dev Cases (`development/dev_eval/dev_cases/results/dev_cases.md`):** `42/42` ran to completion, **41/42** overall verdicts right, **90/93** row verdicts right, **31/31** payable right (±₹1), **40/40** disputable right (±₹1).
- **E4 Signature 1 Ablation (`development/dev_eval/signature1_ablation/results/history.csv`):**
  - **Signature 1 ON (deterministic engine):** **40/42** overall verdicts right, **89/94** row verdicts right, `₹253.41` MAE, `$0` LLM inference cost (`0.53–0.89 s` median).
  - **Signature 1 OFF (`openai/gpt-4.1-mini`):** **20–24/42** overall verdicts right, **58–61/94** row verdicts right, `₹12,869–₹13,845` MAE, `~3.8 s` median.

### 4.2 Golden Evaluation extraction fixes (`ab7d325`) & CI/Docker recovery (`7c510f1`)

- Diagnosed why `5760b84` failed 44/70 `Golden_Evaluation` cases before calculation (`16 pass / 6 partial / 47 fail / 1 KeyError crash`) and fixed four root causes (`ab7d325`): negative JSON numbers bypassing `normalise()`, missing/invalid/duplicate `line_id` & `row_id` (`normalise_item_ids()`), `"2 nights"` unit suffixes on `qty`, and unhandled `KeyError: 'row_id'` in `signals.py` + `INVALID_ARGUMENTS` routing in `settlement_auditor.py`.
- Re-running all `70` cases with `ui_judge_eval.py` (`openai/gpt-6-luna` + `google/gemini-3.1-flash-lite` judge) improved results from **`16 → 30 pass`**, **`47 → 19 fail`**, **`24 → 0` `tool_error`**, **`1 → 0` crashes**, and **`26 → 69/70` insurer-paid accuracy**, with `CC_EVAL_066` `qty` resolved afterwards (`103 passed` regression tests in [4_1_extraction_auditor_tests.txt](evidence/4_1_extraction_auditor_tests.txt)).
- Pinned `opentelemetry-sdk<1.46` in `requirements-ui.txt` (`7c510f1`) after `1.46.1` removed `LogExporter` and broke CI `quick` & `docker` builds.

## Slides

My technical and story slides cover the real-world problem, system architecture, 5 MCP servers, memory/guardrails, and benchmarks in the [team slide deck](https://docs.google.com/presentation/d/1-mzXhCdOBLP6noTQNrPiYdvwEpKY1RgdadcZV1xfwPk/edit).

## Known gaps

- **Held-out dataset (`F1`):** `development/dev_data/dataset/heldout/` is not redistributed in the repository, so held-out tests are explicitly skipped in `conftest.py` (`6` settlement, `31` case-records, `11` document-reader).
- **Mock portal (`F12`):** `insurer-portal` runs `DryRunPortal` locally/in demo mode; external insurer API integration is mocked behind the `Portal` protocol.
- **Default offline embedder:** Docker & CI default to `hashing-1024` for zero-download builds; `fastembed:BAAI/bge-small-en-v1.5` (`0.999` RAGAS faithfulness) is benchmarked via separate env rather than bundled in the base image.
- **Uploaded policy rule maps:** User-uploaded wordings without curated `rule_maps/` return `NO_RULE_MAP` on `clauses_for_rule` and fall back to hybrid `search_clauses`, leaving some edge-case expansion deductions (`Golden_Evaluation` `19 fail / 21 partial`) conservative (`not_verifiable`).
