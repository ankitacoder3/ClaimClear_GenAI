# ClaimClear v2: Member 2's work (knowledge, memory and tools)

> Moved here from the repository root when Member 3's orchestration was merged in. Links are relative to `additional_resources/`. The combined system's entry point is the [main guide, `info.md`](../../info.md).


This branch holds **only Member 2's part** of ClaimClear, the post-settlement assistant for health-insurance policyholders. Its history has one commit per part: the dataset first, then each server, the libraries, the evaluation, CI and the docs.

In one sentence: Member 2 builds the parts that **know things and compute things**, so the agents never have to. That means:

* the policy wording search;
* the settlement engine, which works out every rupee;
* document reading and OCR;
* the long-term memory.

All of it is exposed through MCP tools and small Python APIs that Member 3's agents and Member 4's app call.

> **The rule behind every line:** the model proposes, code decides. No LLM computes a rupee figure; document text is data, never instructions; every tool is reached through a `case_id`; a person approves anything that changes the outside world.

---

## Contents

1. [What is here](#1-what-is-here)
2. [Find your way around](#2-find-your-way-around)
3. [Set up once](#3-set-up-once)
4. [Run it step by step](#4-run-it-step-by-step)
5. [Each component: what it does, how to run it](#5-each-component-what-it-does-how-to-run-it)
6. [Configuration](#6-configuration)
7. [Tests](#7-tests)
8. [How the other members use it](#8-how-the-other-members-use-it)
9. [Production](#9-production)

---

## 1. What is here

| Part | Folder | Port | What it does | Used by |
|---|---|---|---|---|
| **settlement-engine** MCP server | [`servers/settlement_engine`](settlement_engine.md) | 8101 | The policy-correct settlement in tested `Decimal` code, a library of 52 documented calculation methods (22 correct, 30 known wrong), and a matcher that finds which one the insurer used for each letter row | Settlement auditor, critic |
| **case-records** MCP server | [`servers/case_records`](case_records.md) | 8102 | One claim's uploaded documents under neutral IDs, their text (through the document reader), the policy schedule and claim history | Document reader, policy analyst |
| **policy-kb** MCP server | [`servers/policy_kb`](policy_kb.md) | 8103 | The policy wording split one chunk per clause; hybrid search (BM25 + vectors + RRF), query rewriting, optional reranker, Recall@k evaluation; clause lookup by engine rule | Policy analyst, critic, explainer |
| **insurer-portal** MCP interface | [`servers/insurer_portal`](../../servers/insurer_portal) | 8104 | `file_grievance` (write, behind the approval gate) and `grievance_status`, with a dry-run store; Member 4 builds the mock portal behind it | Grievance agent only |
| **document-reader** service | [`servers/document_reader`](document_reader.md) | 8105 | All document reading: PDF/JPG/PNG to text with source spans, hidden text kept apart, Tesseract OCR, input checks, a content cache | case-records, the app's upload pipeline |
| **Memory** | [`memory`](memory.md) | none (a library) | Per-user policy profile, verified claims, sub-limit balances, grievance status; consent, expiry, "forget my data"; context trimming; SQLite or PostgreSQL | Member 3's graph, Member 4's app |
| **Contracts** | [`contracts`](contracts.md) | none (a library) | `CaseState`, the hand-off messages between agents, every tool's schema, error codes and verdict wording, shared by both sides | Member 3, Member 4 |
| **Agents' toolkit** | [`agents/toolkit`](toolkit.md) | none (a library) | One object that connects Member 3's LangGraph agents to every server, gives each agent only its tools, and turns results into graph routes | Member 3 |
| Storage services | [`deploy/storage.compose.yml`](../../deploy/storage.compose.yml) | 5432, 9000 | PostgreSQL + pgvector and MinIO, for the production backends and their tests | Development, CI |
| Whole-application run | [`development/dev_eval/dev_cases`](evaluation_dev_cases.md) | — | Every dev case through the toolkit and all five servers, scored against its answer | Everyone; Member 1's report |
| Memory on vs off | [`development/dev_eval/memory_on_off`](evaluation_memory_on_off.md) | — | The plan's memory-on vs memory-off comparison on the development cases | Member 1's report |
| Dataset | [`development/dev_data/dataset`](dataset_guide.md), guide: [`additional_resources/member2_knowledge_memory_tools/dataset_guide.md`](dataset_guide.md) | — | 95 synthetic cases in one standard format (42 dev, 53 held-out) from two sources, with answers; the Arogya Sanjeevani wording | Every test and run |
| CI | [`.github/workflows/member2.yml`](../../../.github/workflows/member2.yml) (repository root) | — | Every Member 2 suite on every push, with Tesseract, PostgreSQL + pgvector and MinIO; no API keys. The root [`ci.yml`](../../../.github/workflows/ci.yml) runs the app's smoke tests | Everyone |

## 2. Find your way around

Every server has the same four layers, so once you know one you know them all:

```
servers/<name>/
├── <name>_README.md    what it does, tools, errors, configuration, tests: start here
├── <package>/
│   ├── <core>.py        pure logic, no MCP (engine/, store.py, reader.py, kb.py, ...)
│   ├── schemas.py       pydantic inputs and outputs: the contract
│   ├── app.py           create_server(): each tool = validate -> call the core -> structured error
│   └── __main__.py      python -m <package> [--transport streamable-http --port N] [--dump-schemas]
└── tests/
    ├── test_<core>.py   unit tests (most of them)
    ├── test_mcp_server.py   one test per tool, errors, scoping, schema snapshot, stdio
    └── snapshots/<name>_tools.json   pinned tool schemas
```

Where to look for what:

| Question | Open |
|---|---|
| How is a deduction worked out? | `servers/settlement_engine/engine/engine.py` (the 12 steps), `calculators.py`, `hypotheses.py`, `matcher.py` |
| How is a document read? | `servers/document_reader/document_reader/extract.py` (spans, hidden text, OCR), `reader.py` (checks, cache) |
| How is the wording searched? | `servers/policy_kb/policy_kb/ingest.py` (clauses), `kb.py` (hybrid search), `vectorstore.py` (pgvector) |
| What does memory keep and for how long? | `memory/claimclear_memory/store.py`, `additional_resources/member2_knowledge_memory_tools/memory_policy.md` |
| What do the agents put in their state? | `contracts/claimclear_contracts/state.py` |
| How do the agents connect? | [`additional_resources/member2_knowledge_memory_tools/servers_integration.md`](servers_integration.md) (integration guide), `additional_resources/member2_knowledge_memory_tools/toolkit.md` |
| The cases: what is in a case, the format, dev vs held-out, the answers, how the app uses them | [`additional_resources/member2_knowledge_memory_tools/dataset_guide.md`](dataset_guide.md), format reference [`development/dev_data/dataset/`](dataset_guide.md); `scripts/dataset.py check` checks it, `pack` zips it to share |
| How well does the whole app do on the dev cases? | [`development/dev_eval/dev_cases/`](evaluation_dev_cases.md) and its `results/dev_cases.md` |
| Setting up on Fedora Linux | [`additional_resources/setup_fedora.md`](setup_fedora.md) |
| Why these technologies? | [`docs/technology_and_app_flow.md`](technology_and_app_flow.md), `docs/ClaimClear_Member2_Tech_Stack.docx` |
| Everything in one document: every tool with real input/output examples, how Member 3 connects and calls them, where hooks attach, memory, storage, workflow, tests | [`additional_resources/member2_knowledge_memory_tools/technical_handover.md`](technical_handover.md) |
| The whole picture | `docs/diagrams/ClaimClear_Architecture.pdf`, [`docs/member2_work.md`](member2_work.md) |
| Rules and plan, for Claude and teammates | [`.claude/skills/claimclear-member2/`](../.claude/skills/claimclear-member2/SKILL.md) |

## 3. Set up once



Two Python environments, because `langchain-mcp-adapters` needs mcp 1.x while the servers use mcp 2.3. They never share packages; the servers run as separate processes.

| Environment | Python | For | Install |
|---|---|---|---|
| `.venv` | 3.12–3.13 | Servers, document reader, memory, contracts, tests | `python -m venv .venv` then `.venv/Scripts/python.exe -m pip install -r requirements-servers.txt` |
| `.venv-agents` | 3.12–3.13 (`chainlit>=2.12` requires `<3.14`) | The toolkit, UI, and Member 3's agents | `python -m venv .venv-agents` then `.venv-agents/Scripts/python.exe -m pip install -r requirements-agents.txt` |

On macOS / Linux use `.venv/bin/python`. Then:

1. **Tesseract OCR** (to read scans and photos): Windows `winget install --id UB-Mannheim.TesseractOCR -e`; Debian `sudo apt-get install tesseract-ocr tesseract-ocr-eng`; macOS `brew install tesseract`. The reader finds it by itself.
2. **OpenRouter key** (only for OpenRouter embeddings or LLM rewriting): copy `.env.example` to `.env` and fill `OPENROUTER_API_KEY`. Never commit `.env`. Everything works offline without it (hashing embeddings, glossary rewriting).
3. **Docker** (only for the production backends and their tests): Docker Desktop running.

## 4. Run it step by step

From the repository root, in this order. `var/` is git-ignored: every machine builds its own.

| Step | Command | Result |
|---|---|---|
| 1. Check everything works | see [Tests](#7-tests) | all suites green |
| 2. Build the policy index | `cd servers/policy_kb && ../../.venv/Scripts/python.exe -m policy_kb build --wording ../../development/dev_data/wordings/policy-wordings-arogya-sanjeevani-policy-go-digit.pdf` | `var/policy_kb/index.json` (add `--embedder openrouter` for bge-m3 vectors) |
| 3. Load the development cases | `cd servers/case_records && ../../.venv/Scripts/python.exe -m case_records.register_dataset --split dev` | `var/case_store/` (never load the held-out split for development) |
| 4. Try one case end to end | `.venv/Scripts/python.exe scripts/try_case_records.py development/dev_data/dataset/dev/cases/syn-dev-001 --ocr` | upload, every case-records tool, both safety checks (any folder in `development/dev_data/dataset/dev/cases`, e.g. `gen-dev-147e01`) |
| 5. Audit a settlement letter | `cd servers/settlement_engine && ../../.venv/Scripts/python.exe -m engine.cli SET-01 --audit` | the plan's worked example: ₹8,522.86 may be disputable |
| 6. Search the wording | `cd servers/policy_kb && ../../.venv/Scripts/python.exe -m policy_kb search "they cut my medicine bill"` | clause IDs with scores |
| 7. Start all five servers | `.venv/Scripts/python.exe scripts/dev_servers.py` (`--check` to start, confirm and stop) | HTTP on 8101–8105; agents use `CLAIMCLEAR_MCP_MODE=http` |
| 8. Connect the agents | `.venv-agents/Scripts/python.exe agents/toolkit/examples/verify_settlement_demo.py` | the whole chain through the toolkit |
| 9. Every dev case through the whole app | `.venv-agents/Scripts/python.exe development/dev_eval/dev_cases/run.py` (`--http` against step 7) | `development/dev_eval/dev_cases/results/dev_cases.md`: each case's route, verdicts and amounts against its answer |
| 9b. Memory on vs off | `.venv/Scripts/python.exe development/dev_eval/memory_on_off/run.py` | `development/dev_eval/memory_on_off/results/memory_on_off_<date>.md` |
| 10. (Production backends) | `docker compose -f deploy/storage.compose.yml up -d`, then set the variables in [Configuration](#6-configuration) | the same servers on PostgreSQL, pgvector and MinIO |

## 5. Each component: what it does, how to run it

Every server runs the same way, from its folder with `.venv`:

```bash
python -m <module>                                                  # stdio (development; the toolkit starts it)
python -m <module> --transport streamable-http --host 0.0.0.0 --port <port>   # HTTP (Docker)
python -m <module> --dump-schemas                                   # every tool's schemas as JSON
```

| Server | `<module>` | Tools |
|---|---|---|
| settlement-engine | `mcp_server` | `expected_settlement`, `reproduce_deduction`, `audit_settlement_letter`, `list_hypotheses` |
| case-records | `case_records` | `list_case_documents`, `get_document_text`, `get_policy`, `get_claim_history` |
| policy-kb | `policy_kb.mcp_server` | `list_policies`, `search_clauses`, `get_clause`, `clauses_for_rule`, `register_uploaded_wording` (app only, write) |
| insurer-portal | `insurer_portal` | `file_grievance` (write, gate), `grievance_status` |
| document-reader | `document_reader` | `read_document`, `reader_status` (app only); also `--read FILE` |

An uploaded policy wording (`register_uploaded_wording`, then `upload:doc_...` on the case) is used for reading, search, citations and a "not reviewed" warning. Verdicts still use the standard Arogya Sanjeevani limits (the engine's default rules) for it, on purpose, as for any wording without a reviewed rules file: the fix is a reviewed rules file for that wording.

Every tool is marked read or write (`read_only_hint`, `_meta.access`). Errors come back as `{"code", "message", "retryable"}`, with every code listed in `contracts/claimclear_contracts/errors.py`.

Libraries:

```python
from claimclear_memory import MemoryStore, merge_history, render          # memory
from claimclear_contracts import CaseState, Plan, GrievanceDraft, tools    # contracts
from claimclear_tools import ClaimClearToolkit                             # agents' toolkit (.venv-agents)
from document_reader import DocumentReader                                 # document reading in Python
```

## 6. Configuration

Everything is an environment variable with a safe default under `var/`. Secrets go in `.env` only.

| Variable | Default | Meaning |
|---|---|---|
| `CLAIMCLEAR_CASE_STORE` | `var/case_store` | Case store root (local index and files) |
| `CLAIMCLEAR_REFERENCE_DIR` | `development/dev_data/dataset/dev/reference` | Policies and claim history (`development/dev_data/dataset/heldout/reference` for an evaluation run) |
| `CLAIMCLEAR_CASE_INDEX` | unset: `index.json` | `postgresql://...`: case index in PostgreSQL |
| `CLAIMCLEAR_BLOB_STORE` | unset: `files/` | `s3://bucket?endpoint=host:9000&secure=0`: documents in MinIO |
| `CLAIMCLEAR_S3_ACCESS_KEY`, `CLAIMCLEAR_S3_SECRET_KEY` | — | MinIO credentials |
| `CLAIMCLEAR_DOCUMENT_CACHE` | `<case store>/text_cache` | Extracted-text cache; `off` turns it off |
| `CLAIMCLEAR_OCR` / `_LANGUAGE` / `_DPI` | `auto` / `eng` / `300` | OCR on/off, Tesseract languages (`eng+hin`), resolution |
| `CLAIMCLEAR_POLICY_KB_INDEX` | `var/policy_kb/index.json` | Policy index file |
| `CLAIMCLEAR_POLICY_KB_VECTORS` | unset: in memory | `postgresql://...`: clause vectors in pgvector |
| `CLAIMCLEAR_POLICY_KB_REWRITER` / `_RERANKER` | `glossary` / `none` | Query rewriting and reranking |
| `CLAIMCLEAR_EMBEDDING_MODEL` | `baai/bge-m3` | OpenRouter embeddings (with `OPENROUTER_API_KEY`) |
| `CLAIMCLEAR_MEMORY_DB` | `var/memory/memory.db` | SQLite file, or `postgresql://...[?schema=memory]` |
| `CLAIMCLEAR_MCP_MODE` | `stdio` | Toolkit: `http` to use running servers (`CLAIMCLEAR_*_URL` per server) |
| `CLAIMCLEAR_SERVER_PYTHON` | `.venv` | Python the toolkit and launcher start the servers with |

## 7. Tests

Run each suite from its folder. Results on 30 November 2026, after merging `MAIN` and the held-out fixes (Windows, Python 3.14, Tesseract installed). "With storage" means PostgreSQL + pgvector and MinIO running from `deploy/storage.compose.yml`; without them those tests skip. Step-by-step testing guides: retrieval ([policy_kb.md](policy_kb.md#how-to-test-it)), memory ([memory.md](memory.md#how-to-test-it)) and the MCP servers ([servers_integration.md](servers_integration.md#14-how-to-test-the-mcp-servers)).

| Suite | Command | Result |
|---|---|---|
| settlement-engine | `cd servers/settlement_engine && ../../.venv/Scripts/python.exe -m pytest` | 362 passed |
| document-reader | `cd servers/document_reader && ../../.venv/Scripts/python.exe -m pytest` | 80 passed (OCR tests skip without Tesseract) |
| case-records | `cd servers/case_records && ../../.venv/Scripts/python.exe -m pytest` | 66 passed with storage; without it 63 passed, 3 skipped (need PostgreSQL + MinIO) |
| policy-kb | `cd servers/policy_kb && ../../.venv/Scripts/python.exe -m pytest` | 116 passed with storage, 113 without (3 need PostgreSQL; the LangChain test runs in `.venv-agents`) |
| insurer-portal | `cd servers/insurer_portal && ../../.venv/Scripts/python.exe -m pytest` | 13 passed |
| memory | `cd memory && ../.venv/Scripts/python.exe -m pytest` | 114 passed with storage, 72 without (42 are the PostgreSQL copies) |
| contracts | `cd contracts && ../.venv/Scripts/python.exe -m pytest` | 22 passed |
| memory on vs off | `cd development/dev_eval/memory_on_off && ../../.venv/Scripts/python.exe -m pytest` | 3 passed |
| agents' toolkit | `cd agents/toolkit && ../../.venv-agents/Scripts/python.exe -m pytest` | 50 passed (live against the four servers the agents use) |
| all servers over HTTP | `.venv/Scripts/python.exe scripts/dev_servers.py --check` | 5 up |
| whole app, every dev case | `.venv-agents/Scripts/python.exe development/dev_eval/dev_cases/run.py` | 42 cases, all to the end: 41/42 overall, 90/93 rows, 31/31 payable, 40/40 disputable on 1 December (first run, 13 November: 20/42 overall, 35/94 rows) (`development/dev_eval/dev_cases/results/dev_cases.md`) |

**Held-out cases (53).** These were run once on 30 November and the misses led to fixes from the wording, the IRDAI list or documents that contradict themselves: cumulative bonus added to the sum insured, the modern-treatment sub-limit (50% of sum insured), conditionally payable items (a deduction of one is "not verifiable" with a question, never "disputable"), a letter whose admission date differs from the bill's, a printed bill total that differs from its lines, and other charges dated outside the stay (`other_lines_outside_stay`, reported but not counted). All 42 dev results stayed the same. Held-out overall verdicts went from 30/53 to 38/53 (rows 116/165 to 126/165, false disputes 9/116 to 7/116). On 1 December Member 4 rebuilt the generated answer keys to IRDAI's 2020 proportionate rule, the rule the engine already applies (branch `irdai2020-cases`, no engine change): held-out 40/53, rows 136/164 (82.9%), payable 34/40, disputable 42/45, false disputes 0/118; dev 41/42. First run to today: held-out 30 → 40 of 53, dev 20 → 41 of 42. Because the fixes came from these cases, the 53 are now seen and **not an unbiased score**. The unbiased number will come from the 17 new evaluation cases (`CC_EVAL_054`–`CC_EVAL_070` in `Complete_Dataset/Golden_Evaluation`): they have not been run, so they stay unbiased for Member 1's final run.

Tests that need the storage services read these variables and skip without them:

```bash
docker compose -f deploy/storage.compose.yml up -d
export CLAIMCLEAR_TEST_POSTGRES=postgresql://claimclear:claimclear@127.0.0.1:5432/claimclear
export CLAIMCLEAR_TEST_S3="s3://claimclear-test?endpoint=127.0.0.1:9000&secure=0"
export CLAIMCLEAR_S3_ACCESS_KEY=claimclear CLAIMCLEAR_S3_SECRET_KEY=claimclear-secret
```

`pytest` hides the summary line (`addopts = -q`); add `-o addopts=""` to see the counts. CI (`.github/workflows/member2.yml` at the repository root) runs all of it on every push.

## 8. How the other members use it

* **Member 3 (agents):** import `claimclear_tools.ClaimClearToolkit` (one session per server, `tk.for_agent("settlement_auditor")`, typed calls, `signals` for graph routes, `critic` checks) and `claimclear_contracts` (`CaseState`, hand-offs, `tools.schema("ClaimIn")` for structured extraction). The app's extraction is Member 3's checked document reader (`agents/orchestration/claimclear_graph/checked_extraction.py`, from `MAIN`): it builds its forms from these schemas, reads the visible text from case-records, and leaves bill-line `non_payable` / `category` and letter-row `kind` for the engine to decide. Read [`servers/README.md`](servers_integration.md) first. Wire Member 4's hooks in: the toolkit's `tool_interceptors` and each agent's `ToolNode(awrap_tool_call=...)`. Never read `var/dataset_map.json` or held-out cases.
* **Member 4 (app, security, deployment):** uploads go through `CaseStore.create_case` / `add_document`; read an upload with document-reader `read_document`; hooks attach at LangGraph's `ToolNode(awrap_tool_call=...)` (knows the agent: permission, budget) and the toolkit's `tool_interceptors` (around every MCP call: logging, scrubbing); the permission hook uses `claimclear_tools.agents.may_use` and `claimclear_contracts.tools.access/app_only`; memory controls are `grant_consent`, `withdraw_consent`, `export`, `forget` and a daily `purge_expired()`; Compose adds the five servers (8101–8105) and the two storage services.
* **Member 1 (evaluation):** golden answers are computed by hand, never by the engine; `python -m policy_kb evaluate <queries.jsonl>` gives Recall@5 before and after rewriting; `development/dev_eval/memory_on_off/run.py` gives the memory comparison. Add same-policy claim sequences to the golden set to make it meaningful.

Copy-ready instructions per member: [`.claude/skills/claimclear-member2/references/for-other-members.md`](../.claude/skills/claimclear-member2/references/for-other-members.md).

## 9. Production

Each piece has its production backend built and tested, switched on by one variable, with the same API:

| Data | Development | Production (built on this branch) |
|---|---|---|
| Uploaded documents | `var/case_store/files/` | MinIO / S3 (`CLAIMCLEAR_BLOB_STORE`) |
| Case index | `var/case_store/index.json` | PostgreSQL (`CLAIMCLEAR_CASE_INDEX`) |
| Clause vectors | in memory, from the index file | PostgreSQL + pgvector (`CLAIMCLEAR_POLICY_KB_VECTORS`) |
| Memory | SQLite file | PostgreSQL (`CLAIMCLEAR_MEMORY_DB`) |
| OCR | Tesseract if installed | Tesseract in the image (`apt-get install tesseract-ocr tesseract-ocr-eng`) |

Order of work and the release checklist: [`.claude/skills/claimclear-member2/references/production.md`](../.claude/skills/claimclear-member2/references/production.md). Still for Member 4: the app's Compose file and Dockerfiles, secrets management, the evaluation gate threshold in CI, Prometheus and Grafana.
