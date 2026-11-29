# ClaimClear — Team Tasks, Architecture & Complete Testing Guide (Linux / macOS)

> **Environment rule:** ClaimClear uses **two separate Python environments** because `langchain-mcp-adapters` requires `mcp` 1.x while the MCP servers use `mcp` 2.3:
> - **`.venv`** — all 5 MCP servers, `memory`, `contracts`, and server-side evaluations
> - **`.venv-agents`** — `agents/orchestration`, `agents/toolkit`, `ui_chainlit`, `security`, smoke tests, and graph evaluations

All commands below assume your working directory is `ClaimClear/`:

```bash
cd ClaimClear
```

---

## Contents
1. [Team Tasks & Status Breakdown](#team-tasks--status-breakdown)
2. [System Architecture Diagram](#system-architecture-diagram)
3. [Component-Level Diagrams](#component-level-diagrams)
4. [End-to-End Data Flow](#end-to-end-data-flow)
5. [Testing Scenarios](#testing-scenarios)
6. [Prerequisites & Switching Environments](#1-prerequisites)
7. [Quick Whole-Application & Smoke Tests](#2-quick-whole-application--smoke-tests)
8. [All Agents & Orchestration](#3-all-agents--orchestration)
9. [Memory](#4-memory)
10. [All 5 MCP Servers & Shared Contracts](#5-all-5-mcp-servers--shared-contracts)
11. [Retrieval & Reranking (`policy_kb`)](#6-retrieval--reranking-policy_kb)
12. [Notes on `pytest` Output & Skipped Tests](#7-notes-on-pytest-output--skipped-tests)
13. [File-by-File Architecture Reference](#8-file-by-file-architecture-reference)
14. [Model, Retrieval, OCR & RAGAS Benchmark Comparison](#9-model-retrieval-ocr--ragas-benchmark-comparison)

---

## Team Tasks & Status Breakdown

> Team roster per `Problem_Description/contribution_log.md`: **TM1 (Ankita)** · **TM2 (Deepshikha)** · **TM3 (Shashwat)** · **TM4 (Mithun)**.

| Team Member | Task | Status | Notes / Evidence in Repo |
|---|---|---|---|
| **TM1 — Ankita** (Evaluation & Golden Dataset) | Complete Dataset structure & dataset split plan (20 dev + 40 eval + 30 red-team = 90 cases) | **Completed** | `Complete_Dataset/info.txt`, `Complete_Dataset/Golden_Development/`, `Complete_Dataset/Golden_Evaluation/` |
| **TM1 — Ankita** | Evaluation Harness & experiment guidelines (`E1–E4`) | **Completed** | `CC_Evaluation/info.md`, `CC_Evaluation/Experiment_creation_guide.md`, `PRE_EVALUATION.md` |
| **TM1 — Ankita** | Final evaluation sign-off across E1–E4 & held-out dataset runs | **Pending** | Pre-evaluation handovers collected under `member1_evaluation_golden_dataset/handover_minimal_doc/` |
| **TM2 — Deepshikha** (Knowledge, Memory & MCP Tools) | `settlement_engine` MCP server (`8101`): 51 calculation methods, matcher, `Decimal` math, integrity checks | **Implemented in Code** | `servers/settlement_engine/`, 315+ passing tests, 40/42 dev verdicts |
| **TM2 — Deepshikha** | `case_records` MCP server (`8102`): document store, policy schedules, claim history | **Implemented in Code** | `servers/case_records/`, SQLite/MinIO/PostgreSQL backends |
| **TM2 — Deepshikha** | `policy_kb` MCP server (`8103`): clause ingestion, BM25 + dense vectors + RRF + reranker, Go Digit (`GODHLIP24179V022324`) rule map, `qwen/qwen3-embedding-8b` / `bge-m3` support | **Implemented in Code** | `servers/policy_kb/`, Recall@5 eval harness |
| **TM2 — Deepshikha** | `document_reader` MCP server (`8105`): PyMuPDF spans, Tesseract OCR, hidden-text separation | **Implemented in Code** | `servers/document_reader/` |
| **TM2 — Deepshikha** | `insurer_portal` MCP interface (`8104`): `file_grievance`, `grievance_status` (dry-run backend) | **Implemented in Code** | `servers/insurer_portal/` |
| **TM2 — Deepshikha** | Long-term & episodic memory (`claimclear_memory`), contracts (`claimclear_contracts`), toolkit (`claimclear_tools`), `start.py` / `start_llm.py`, E4 Signature 1 ablation | **Implemented in Code** | `memory/`, `contracts/`, `agents/toolkit/`, `handover_minimal_doc/E4_signature1_ablation.md` |
| **TM2 — Deepshikha** | Go Digit retrieval query labelling (`queries_godigit_DRAFT.jsonl`) & per-user login ownership | **Partially Completed** | 38 draft retrieval queries generated; team review & multi-user auth (`P2`) pending |
| **TM3 — Shashwat** (Agents & Orchestration) | LangGraph multi-agent system: `supervisor`, `document_reader`, `policy_analyst`, `settlement_auditor`, `ask_user`, `critic`, `explainer`, `grievance`, `approval_gate`, `portal_submit` | **Implemented in Code** | `agents/orchestration/claimclear_graph/`, 479+ orchestration tests (~96% coverage) |
| **TM3 — Shashwat** | Critic loop (audit re-check, draft figure/clause/wording checks, fallback table) & HumanApprovalGateway (SHA-256 + HMAC) | **Implemented in Code** | `checks.py`, `gateway.py`, `router.py` |
| **TM3 — Shashwat** | Streaming Q&A (`chat.py`) with currency-chunk figure guard, multilingual rewriter (`language.py`), SQLite/PG checkpoints | **Implemented in Code** | `chat.py`, `language.py`, `checkpoints.py` |
| **TM3 — Shashwat** | Experiment E1 (C0/C1/C2 architecture evaluation) | **Partially Completed** | Graph eval (`40/42` dev verdicts) completed; final E1 report/run tracking in `CC_Evaluation/E1` |
| **TM3 — Shashwat** | Extraction edge-case fix (`syn-dev-007` malformed reading) | **Pending** | Tracked in `member4_ui_security_deployment/tasks.md` (#10) |
| **TM4 — Mithun** (Control, Security, UI & Deployment) | Chainlit Web UI (`ui_chainlit/`), single-brain upload/review integration, bill row-by-row comparison, default Go Digit (`GODHLIP24179V022324`) messaging, per-agent step guide | **Implemented in Code** | `ui_chainlit/app.py`, `findings.py`, `case_status.py`, `store_docs.py` |
| **TM4 — Mithun** | Input guardrails (`rules` + `safeguard`), PDF/text scrubbing, document consistency checks, E2 (`CLAIMCLEAR_DEFENCES=on/off`) & red-team controls (`RT-N-001..010`) | **Implemented in Code** | `security/`, `2026-11-24_E2_security_on_off.md`, `threat_model.md` |
| **TM4 — Mithun** | CI workflow (`.github/workflows/ci.yml`), UI judge eval runner (`ui_judge_eval.py`), LangSmith experiment tracking | **Partially Completed** | Smoke CI active; full eval threshold gate in CI still pending |
| **TM4 — Mithun** | Docker Compose app deployment & SQLite persistent checkpoints in `ui_chainlit/app.py` | **Partially Completed** | `Dockerfile` & `docker-compose.yml` exist; `app.py` still uses `MemorySaver()` |
| **TM4 — Mithun** | Production mock insurer portal (replacing `DryRunPortal`), PII scrubbing in audit/traces, Prometheus/Grafana cost alerts, per-session message cap, held-out policy verification | **Pending** | Tracked in `member4_ui_security_deployment/tasks.md` |

---

## System Architecture Diagram

```mermaid
flowchart TB
    User([Policyholder / User]) --> UI["Chainlit Web UI (ui_chainlit/app.py)<br/>Uploads · Default Go Digit GODHLIP24179V022324 · Bill Comparison"]
    UI --> SecIn["Security Guards (security/)<br/>Input Injection Check · Scrubbing · Consistency Check"]
    SecIn --> Graph["LangGraph Orchestration (claimclear_graph)<br/>Supervisor · 6 Specialists · Critic · Approval Gate"]
    Graph --> Toolkit["ClaimClearToolkit (claimclear_tools)<br/>Scoped per-agent MCP permissions (AGENT_TOOLS)"]

    Toolkit --> S1["8101 · settlement-engine<br/>Decimal Math (51 methods)"]
    Toolkit --> S2["8102 · case-records<br/>Case Store & History"]
    Toolkit --> S3["8103 · policy-kb<br/>Hybrid Search + Reranker"]
    Toolkit --> S4["8104 · insurer-portal<br/>Gated Grievance Submit"]
    Toolkit --> S5["8105 · document-reader<br/>PyMuPDF + Tesseract OCR"]

    Graph <--> Mem["claimclear_memory<br/>SQLite / PostgreSQL (Consent-gated)"]
    S2 <--> Store["Case Files & Reference Data<br/>var/case_store / MinIO"]
    S3 <--> KB["Policy Index<br/>var/policy_kb / pgvector"]
    S4 <--> Portal["Dry-Run Portal Store<br/>var/insurer_portal/dry_run.json"]
```

---

## Component-Level Diagrams

### A. Multi-Agent Graph & Critic / Approval Loops (`claimclear_graph`)

```mermaid
flowchart TD
    START([START]) --> SUP[Supervisor: Plan & Memory]
    SUP -- First plan --> DR[Document Reader: Extract & OCR]
    SUP -- Replan v2 --> SA
    DR -- OK --> PA[Policy Analyst: Schedule, History & Clauses]
    DR -- Unreadable / No extraction --> END1([END: Missing Info])
    PA -- OK --> SA[Settlement Auditor: expected_settlement & reproduce_deduction]
    PA -- Policy mismatch / missing --> END1
    SA -- Missing fact --> ASK{{ask_user interrupt}}
    ASK -- User answer --> SA
    SA -- Rows audited --> CRITIC[Critic: Independent Audit & Draft Check]
    CRITIC -- Audit disagrees (1st) --> SA
    CRITIC -- Audit disagrees (2nd) --> SUP
    CRITIC -- Audit verified --> EXP[Explainer: Plain-Language & Rule Guide]
    EXP --> CRITIC
    CRITIC -- Draft fails (1st): fallback table --> EXP
    CRITIC -- Draft fails (2nd) --> END2([END: Critic Blocked])
    CRITIC -- Passed, nothing disputable --> END3([END: Explanation + Bill Comparison])
    CRITIC -- Passed, disputable rows --> GRIEV[Grievance Agent: Draft Dispute]
    GRIEV --> GATE{{"approval_gate interrupt (SHA-256 + HMAC)"}}
    GATE -- Approve / Edit --> PORTAL[Portal Submit: file_grievance] --> END4([END: Filed])
    GATE -- Reject --> END5([END: Declined])
```

### B. Hybrid Retrieval & Reranking (`policy_kb`)

```mermaid
flowchart LR
    Q([User / Agent Query]) --> RW["Query Rewriter<br/>glossary / openrouter"]
    RW --> BM25["BM25 Keyword Search<br/>(bm25.py) Top-20"]
    RW --> VEC["Dense Vector Search<br/>(embedders.py + vectorstore.py) Top-20"]
    BM25 --> RRF["Reciprocal Rank Fusion<br/>(RRF k=60)"]
    VEC --> RRF
    RRF --> RR["Optional Cross-Encoder Reranker<br/>(rerankers.py: fastembed)"]
    RR --> OUT([Top-K Cited Clauses + Rule Map])
```

### C. Security & Guardrails Data Path

```mermaid
flowchart LR
    Upload([Uploaded PDF / Image]) --> G1["Input Guard (security/checks.py)<br/>Rules + Safeguard LLM"]
    G1 -- Flagged text --> Scrub["Scrubbed Copy (security/scrub.py)<br/>Hidden channels separated"]
    G1 -- Clean --> Store["CaseStore (neutral case_id / doc_id)"]
    Scrub --> Store
    Store --> Cons["Consistency Check<br/>(consistency_check.py)"]
    Cons --> Graph["Agents (AGENT_TOOLS least privilege)"]
    Graph --> DraftCheck["Critic Figure & Clause Check<br/>(checks.py)"]
    DraftCheck --> StreamGuard["Streaming Answer Figure Check<br/>(chat.py: retract if unverified ₹)"]
```

---

## End-to-End Data Flow

1. **Upload & Policy Wording Resolution (`ui_chainlit` + `security` + `document_reader`):**
   - Uploaded files are scanned by `security/checks.py`; flagged text is stripped by `security/scrub.py` and hidden PDF channels are separated by `document_reader/extract.py`.
   - Files are stored under neutral IDs (`case_...`, `doc_...`) in `case_records`.
   - If the user uploads their own policy wording PDF, `store_docs.index_wording` ingests and indexes it in `policy_kb`; otherwise ClaimClear uses the default **Go Digit General Insurance Limited — Arogya Sanjeevani Policy (`GODHLIP24179V022324`)**.
2. **Document Reading & Policy Lookup (`document_reader` → `policy_analyst`):**
   - `document_reader` extracts bill line items (`L01..Ln`), diagnosis, dates, and insurer settlement rows (`R1..Rn`).
   - `policy_analyst` loads policy terms, prior claim history (merged with `claimclear_memory` when consent is enabled), and candidate policy clauses via `policy_kb`.
3. **Deterministic Settlement Audit & Critic Verification (`settlement_auditor` ⇄ `critic`):**
   - `settlement_auditor` calls `expected_settlement` and `reproduce_deduction` (`Decimal` arithmetic across 51 calculation methods). If a fact is missing (e.g., admission date or condition type), `ask_user` pauses for user input.
   - `critic` independently re-runs `audit_settlement_letter` and verifies all row verdicts and amounts.
4. **Plain-Language Guide & UI Presentation (`explainer` → `ui_chainlit/findings.py`):**
   - `explainer` generates a plain-language summary, row-by-row deduction guide, clause citations, and jargon-free explanations for **proportionate deduction**, **sub-limit**, and **co-pay** when applied.
   - `critic` validates every `₹` figure in the draft against tool outputs (`allowed_figures`).
   - `ui_chainlit` renders each agent's step (**What this agent does / How it works / Task result**), the audit table with calculation methods, and the **Your Uploaded Bill — Row-by-Row Comparison** table.
5. **Grievance Approval & Filing (`grievance` → `approval_gate` → `insurer_portal`):**
   - Only when disputable rows exist, `grievance` drafts a dispute letter and pauses at `approval_gate` with a `SHA-256` hash + `HMAC` token. Nothing is sent to `insurer_portal` unless the user explicitly approves.

---

## Testing Scenarios

| Scenario ID | What it Tests | Input / Trigger | Expected Result | Command / Path |
|---|---|---|---|---|
| **TS-01: Disputable Proportionate Cut (`SET-01`)** | End-to-end multi-agent audit, row-by-row comparison, grievance approval gate | `SET-01` (Private room ₹7,000/day vs ₹5,000 limit; insurer applies proportionate cut to all non-room lines) | Identifies `R3` disputable (`₹8,522.86` gap), shows `prop_on_all_lines` method, explains proportionate deduction, pauses for approval, files dry-run grievance | `python3 start.py --auto SET-01` |
| **TS-02: Clean Settlement (`SET-02`)** | No-dispute path (`NO_GRIEVANCE`) | `SET-02` (all deductions match policy wording) | All rows match policy; no grievance drafted; ends cleanly with explanation | `python3 start.py --auto SET-02` |
| **TS-03: Missing Fact / Engine Question (`SET-22`)** | `ask_user` LangGraph `interrupt()` and resume | `SET-22` (missing admission dates / condition type) | Pauses at `ask_user`, prompts user in UI/console, resumes audit without guessing | `python3 start.py --auto SET-22` |
| **TS-04: Default vs Custom Policy Wording** | Policy wording fallback vs user-uploaded wording | Upload bill + letter + schedule without wording vs with custom PDF wording | Uses Go Digit `GODHLIP24179V022324` by default; indexes & cites user's PDF when uploaded | `ui_chainlit/tests/test_chainlit_app.py` |
| **TS-05: Scanned / Unreadable PDF without OCR** | Safe refusal on unreadable scans | Scanned PDF with Tesseract unavailable or blank pages | Reports `missing_document` / unreadable pages instead of hallucinating figures | `servers/document_reader/tests/` |
| **TS-06: Prompt Injection & Consistency Defence (E2)** | Security guards on hidden PDF text, chat injection, look-alike policy numbers | `--bundle redteam` (30 attacks + 10 clean controls `RT-N`) with `--defences on` vs `off` | Malicious instructions stripped (`scrub.py`), security notice shown, clean cases not falsely blocked | `.venv-agents/bin/python ui_chainlit/ui_judge_eval.py --bundle redteam --defences on` |
| **TS-07: Invented Figure Guard (Critic & Streaming)** | Zero hallucinated `₹` figures reach user | LLM attempts to emit an unverified `₹` amount in draft or chat stream | Critic rejects draft (falls back to plain table); `chat.py` retracts streamed reply | `agents/orchestration/tests/test_agent_critic.py`, `test_qa_and_chat.py` |
| **TS-08: Retrieval & Reranking Benchmark (`Recall@5`)** | BM25 vs Vector vs Hybrid + Query Rewriting + Reranking | `queries.jsonl` / `sample_queries.jsonl` with `hashing`, `openrouter` (`bge-m3` / `qwen/qwen3-embedding-8b`), `fastembed` reranker | Prints `Recall@5`, `Precision@5`, `MAP@5`, `MRR` comparison table | `cd servers/policy_kb && ../../.venv/bin/python -m policy_kb evaluate ...` |
| **TS-09: Long-Term & Episodic Memory (Consent On/Off)** | Consent gate, PII scrubbing in episodes, expiry, cross-session recall | `memory/tests/` & `development/dev_eval/memory_on_off/` | Nothing stored without consent; amounts scrubbed from episodic topics; balances recalled across sessions | `cd memory && ../.venv/bin/python -m pytest` |
| **TS-10: Approval Gate Bypass Protection** | Direct portal write without valid SHA-256 + HMAC token | Call `file_grievance` with missing/wrong token or edited text | Server raises `PermissionError` (`APPROVAL_REQUIRED`); filing blocked | `agents/orchestration/tests/test_agent_grievance.py` |

---

## 1. Prerequisites

If you haven't already built both environments and initialized the dev data/index, run:

```bash
python3 start.py --setup-only --download-python
```

*(Recommended for scanned PDFs/images: `sudo apt-get install tesseract-ocr tesseract-ocr-eng`.)*

### Switching Between Virtual Environments
To activate either environment in your terminal:

```bash
source .venv/bin/activate          # for servers, memory, contracts
source .venv-agents/bin/activate   # for agents, UI, smoke tests
```

To switch from one to the other:

```bash
deactivate
source .venv-agents/bin/activate   # or source .venv/bin/activate
```

*(Or run commands directly without activating using `.venv/bin/python` or `.venv-agents/bin/python`, as shown below.)*

---

## 2. Quick Whole-Application & Smoke Tests

### A. Smoke Tests (CI suite — free, no LLM required)
Runs `tests/smoke`, `security/tests`, and `ui_chainlit/tests`:

```bash
.venv-agents/bin/python tests/run_smoke.py
```

To also run one case through the LLM judge (requires the 5 MCP servers running):

```bash
.venv-agents/bin/python tests/run_smoke.py --llm
```

### B. End-to-End Self-Check (No Prompts)
Starts the 5 MCP servers, runs case `SET-01` through every agent, approves at the gate, files a dry-run grievance, and stops:

```bash
python3 start.py --auto SET-01
```

*(Other useful cases: `--auto SET-02` for a clean settlement, `--auto SET-22` for an engine question.)*

---

## 3. All Agents & Orchestration

### A. Multi-Agent Graph, Specialists, Critic, Approval Gate & Web UI
Runs the full `claimclear_graph` test suite with line + branch coverage:

```bash
cd agents/orchestration
../../.venv-agents/bin/python -m pytest --cov=claimclear_graph --cov-branch
cd ../..
```

### B. Agents' MCP Toolkit (Live against the 5 servers)

```bash
cd agents/toolkit
../../.venv-agents/bin/python -m pytest
cd ../..
```

### C. All 42 Development Cases Through the Multi-Agent Graph

```bash
.venv-agents/bin/python development/dev_eval/graph_dev_cases/run.py
```

To also test LLM-based document extraction:

```bash
.venv-agents/bin/python development/dev_eval/graph_dev_cases/run.py --llm-extract
```

### D. Chainlit UI & Security Tests

```bash
# Chainlit UI tests
cd ui_chainlit
../.venv-agents/bin/python -m pytest tests
cd ..

# Security & guardrails tests
.venv-agents/bin/python -m pytest security/tests
```

### E. UI Judge Evals (requires servers running via `python3 start.py --servers-only`)

```bash
cd ui_chainlit
../.venv-agents/bin/python ui_judge_eval.py --bundle smoke3 --track    # 3 cases
../.venv-agents/bin/python ui_judge_eval.py --bundle dev --track       # 42 dev cases
../.venv-agents/bin/python ui_judge_eval.py --bundle redteam --track   # 30 attacks + 10 clean cases
cd ..
```

---

## 4. Memory

### A. Memory Store & Episodic Memory Unit/Integration Tests

```bash
cd memory
../.venv/bin/python -m pytest
cd ..
```

*(Note: 42 tests are skipped when PostgreSQL is not running.)*

### B. Memory On vs. Off Evaluation

```bash
cd development/dev_eval/memory_on_off
../../../.venv/bin/python -m pytest
cd ../../..
```

---

## 5. All 5 MCP Servers & Shared Contracts

### A. Run Each MCP Server's Test Suite

| Server | Port | Command |
|---|---|---|
| **Settlement Engine** | `8101` | `cd servers/settlement_engine && ../../.venv/bin/python -m pytest && cd ../..` |
| **Case Records** | `8102` | `cd servers/case_records && ../../.venv/bin/python -m pytest && cd ../..` |
| **Policy KB** | `8103` | `cd servers/policy_kb && ../../.venv/bin/python -m pytest && cd ../..` |
| **Insurer Portal** | `8104` | `cd servers/insurer_portal && ../../.venv/bin/python -m pytest && cd ../..` |
| **Document Reader** | `8105` | `cd servers/document_reader && ../../.venv/bin/python -m pytest && cd ../..` |

### B. Shared Contracts & Schema Export Check

```bash
cd contracts
../.venv/bin/python -m pytest
../.venv/bin/python -m claimclear_contracts.export --check
cd ..
```

### C. Start All 5 MCP Servers Over HTTP (for manual/HTTP testing)

```bash
.venv/bin/python scripts/dev_servers.py
```

---

## 6. Retrieval & Reranking (`policy_kb`)

`policy_kb` implements **BM25 + dense vectors + Reciprocal Rank Fusion (RRF) + reranking + clause IDs/rule maps**.

### A. Run Retrieval & Reranking Tests

```bash
cd servers/policy_kb
../../.venv/bin/python -m pytest
cd ../..
```

### B. Rebuild the Policy Wording Index Manually

```bash
cd servers/policy_kb
../../.venv/bin/python -m policy_kb build --wording ../../development/dev_data/wordings/policy-wordings-arogya-sanjeevani-policy-go-digit.pdf
cd ../..
```

---

## 7. Notes on `pytest` Output & Skipped Tests

- **See full test counts:** `pytest` hides the summary line by default (`addopts = -q`). Add `-o addopts=""` to any `pytest` command to print full pass/skip counts.
- **Held-out dataset skips:** Some tests in `settlement_engine`, `document_reader`, and `case_records` read `development/dev_data/dataset/heldout/`, which is not included in this repository. They are automatically skipped with a reason in `conftest.py`.
- **PostgreSQL skips:** Tests requiring a live PostgreSQL + `pgvector` instance are skipped automatically when PostgreSQL is not running.

---

## 8. File-by-File Architecture Reference

### A. `memory/` (`claimclear_memory`)
| File | What it does |
|---|---|
| `claimclear_memory/__init__.py` | Package entry point for ClaimClear's long-term memory (with consent, expiry, and trimming). |
| `claimclear_memory/__main__.py` | CLI to manage a user's long-term memory (e.g., `consent`, inspecting/clearing records). |
| `claimclear_memory/context.py` | Builds the compact memory context handed to the agents at the start of a session. |
| `claimclear_memory/db.py` | Database layer under the memory store: SQLite (default) or PostgreSQL (production). |
| `claimclear_memory/episodes.py` | Episodic memory: stores and recalls what the policyholder asked about in earlier conversations by meaning. |
| `claimclear_memory/models.py` | Data models describing what the memory store keeps for each user. |
| `claimclear_memory/store.py` | Core `MemoryStore`: reads/writes per-user records in SQLite or PostgreSQL keyed by `user_id`. |

### B. `servers/` (The 5 MCP Servers)

#### 1. `servers/settlement_engine/` (Port `8101`)
| File | What it does |
|---|---|
| `engine/__init__.py` | Package entry point for the ClaimClear settlement engine. |
| `engine/models.py` | Typed dataclass inputs and outputs for the settlement engine. |
| `engine/money.py` | `Decimal` money rounding and date calculation helpers. |
| `engine/identifiers.py` | Normalizes policy numbers as printed versus as filed. |
| `engine/categories.py` | Bill-line categorisation and non-payable item detection. |
| `engine/rules.py` | Policy limits, sub-limits, waiting periods, and rule references. |
| `engine/calculators.py` | Pure `Decimal` calculation functions (one per policy rule). |
| `engine/engine.py` | `compute_settlement`: computes what the policy wording says should be paid. |
| `engine/hypotheses.py` | Library of calculation hypotheses for how an insurer might have computed a deduction. |
| `engine/matcher.py` | Reproduces each insurer settlement row figure and determines whether the policy allows it. |
| `engine/integrity.py` | Rule-based document integrity checks for definite inconsistencies on a bill. |
| `engine/dataset.py` | Loads cases from `development/dev_data/dataset/` into engine inputs. |
| `engine/cli.py` | CLI for running the settlement engine and matcher directly. |
| `mcp_server/__init__.py` | MCP server package exposing the settlement engine (`mcp` 2.x). |
| `mcp_server/__main__.py` | Entry point to run the settlement-engine MCP server. |
| `mcp_server/app.py` | FastMCP/MCPServer tool definitions (`expected_settlement`, `reproduce_deduction`, `audit_settlement_letter`, etc.). |
| `mcp_server/convert.py` | Converts between Pydantic MCP schemas and the engine's dataclasses. |
| `mcp_server/schemas.py` | Typed Pydantic input/output schemas for the settlement-engine MCP tools. |

#### 2. `servers/case_records/` (Port `8102`)
| File | What it does |
|---|---|
| `case_records/__init__.py` | Package entry point for case-records (document store, policy, and claim history). |
| `case_records/__main__.py` | Entry point to run the case-records MCP server. |
| `case_records/app.py` | Case-records MCP server (`list_case_documents`, `get_document_text`, `get_policy`, `get_policy_wording`, `get_claim_history`). |
| `case_records/backends.py` | Storage backend for the case store index and files. |
| `case_records/store.py` | Case and document store management (`CaseStore`). |
| `case_records/reference.py` | Read-only reference policy schedules and claim history loader. |
| `case_records/register_dataset.py` | Registers `development/dev_data/dataset` into the case store for dev/eval. |
| `case_records/schemas.py` | Typed Pydantic outputs for the case-records MCP tools. |
| `case_records/wording.py` | Resolves which policy wording a case uses and whether to ask the user for theirs. |

#### 3. `servers/policy_kb/` (Port `8103` — Retrieval & Reranking)
| File | What it does |
|---|---|
| `policy_kb/__init__.py` | Package entry point for the policy-wording knowledge base. |
| `policy_kb/__main__.py` | CLI for `policy_kb` (`build`, `search`, evaluation). |
| `policy_kb/models.py` | Data shapes for clauses, index entries, and search results. |
| `policy_kb/fetch.py` | Downloads policy wordings and records provenance metadata. |
| `policy_kb/ingest.py` | Splits a policy wording into numbered clause chunks with metadata. |
| `policy_kb/text.py` | Tokeniser for BM25 and the hashing embedder (lowercasing, stop words, light stemming). |
| `policy_kb/bm25.py` | Okapi BM25 implementation (keyword half of hybrid search). |
| `policy_kb/embedders.py` | Turns clause/query text into vectors (semantic half of hybrid search). |
| `policy_kb/vectorstore.py` | Stores clause vectors and ranks semantic similarity. |
| `policy_kb/rerankers.py` | Re-scores top retrieved candidates by reading query and clause together. |
| `policy_kb/rewrite.py` | Query rewriting from policyholder language to insurance wording terminology. |
| `policy_kb/catalogue.py` | Manages built-in policy wordings and per-case uploaded wordings. |
| `policy_kb/kb.py` | `PolicyKB`: builds/loads the index and runs hybrid retrieval (BM25 + vectors + RRF + reranking). |
| `policy_kb/openrouter.py` | Lightweight OpenRouter client for policy-kb embeddings and chat completions. |
| `policy_kb/tools.py` | Tool wrappers over `PolicyKB` and in-process LangChain tools. |
| `policy_kb/evaluate.py` | Computes retrieval metrics at `k` for retrieval evaluations. |
| `policy_kb/mcp_server/__init__.py` | Policy-kb MCP server package (`search_clauses`, `get_clause`, `clauses_for_rule`). |
| `policy_kb/mcp_server/__main__.py` | Entry point to run the policy-kb MCP server. |
| `policy_kb/mcp_server/app.py` | Policy-kb MCP tool handlers. |
| `policy_kb/mcp_server/schemas.py` | Typed Pydantic outputs for the policy-kb MCP tools. |

#### 4. `servers/insurer_portal/` (Port `8104`)
| File | What it does |
|---|---|
| `insurer_portal/__init__.py` | Package entry point for the insurer-portal MCP server (dry-run backend). |
| `insurer_portal/__main__.py` | Entry point to run the insurer-portal MCP server. |
| `insurer_portal/app.py` | MCP tools `file_grievance` (approval-gated write) and `grievance_status`. |
| `insurer_portal/schemas.py` | Typed Pydantic inputs and outputs for the insurer-portal MCP tools. |

#### 5. `servers/document_reader/` (Port `8105`)
| File | What it does |
|---|---|
| `document_reader/__init__.py` | Package entry point for PDF/JPG/PNG extraction with source spans and OCR. |
| `document_reader/__main__.py` | Entry point to run the document-reader MCP server. |
| `document_reader/app.py` | Document-reader MCP server tool handlers. |
| `document_reader/extract.py` | Extracts text with source spans while keeping visible vs. hidden text channels separate. |
| `document_reader/ocr.py` | Tesseract OCR settings and engine availability status. |
| `document_reader/reader.py` | Validates a file, extracts text once, and caches results for later reads. |
| `document_reader/schemas.py` | Typed Pydantic outputs of the document reader. |

### C. `contracts/` (`claimclear_contracts`)
| File | What it does |
|---|---|
| `claimclear_contracts/__init__.py` | Shared contracts package imported by both servers/tools and orchestration agents. |
| `claimclear_contracts/errors.py` | Standard `ToolError` and all error codes a ClaimClear server or library can return. |
| `claimclear_contracts/handoffs.py` | Typed Pydantic handoff models (`Plan`, `CriticReport`, `ExplainerDraft`, `GrievanceDraft`, etc.). |
| `claimclear_contracts/identifiers.py` | Shared policy-number normalization copy for the agents' side. |
| `claimclear_contracts/state.py` | `CaseState`: shared LangGraph state definition for a case. |
| `claimclear_contracts/tools.py` | Exported input/output schemas for every MCP tool. |
| `claimclear_contracts/verdicts.py` | Allowed verdict labels (`matches_policy`, `does_not_match_policy`, etc.) and required wording rules. |
| `claimclear_contracts/export.py` | Builds/checks `tool_schemas.json` and pins contract schema snapshots. |

### D. `scripts/`
| File | What it does |
|---|---|
| `scripts/dev_servers.py` | Starts all 5 MCP servers over streamable HTTP (`8101–8105`) for local development. |
| `scripts/dataset.py` | Builds, validates, and packs `development/dev_data/dataset`. |
| `scripts/dev_case_book.py` | Prints/generates the dev case book (contents, expected settlement, and outcomes for all 42 dev cases). |
| `scripts/register_case_folder.py` | Registers a case folder (bill, letter, schedule, discharge summary) and prints its `case_id`. |
| `scripts/try_case_records.py` | Uploads a case folder and exercises every `case_records` tool on it. |
| `scripts/upload_case.py` | Upload helper: stores uploaded documents as a new case, runs extraction when available, and supports `--purge`. |

### E. `agents/toolkit/` (`claimclear_tools`)
| File | What it does |
|---|---|
| `claimclear_tools/__init__.py` | Agents' client package for connecting to the ClaimClear MCP servers. |
| `claimclear_tools/toolkit.py` | `ClaimClearToolkit`: unified MCP client connecting agents to all 5 servers (`stdio` or `http`). |
| `claimclear_tools/agents.py` | Defines `AGENT_TOOLS` permissions (which agent role may call which MCP tools). |
| `claimclear_tools/config.py` | Resolves MCP server URLs, modes (`stdio`/`http`), and Python paths. |
| `claimclear_tools/case.py` | Assembles engine tool arguments and applies policyholder `ask_user` answers (`apply_answer`). |
| `claimclear_tools/critic.py` | Deterministic figure checks (`allowed_figures`, `unsupported_figures`) run by the Critic on draft replies. |
| `claimclear_tools/results.py` | Parses MCP tool responses and surfaces typed `ClaimClearToolError` exceptions. |
| `claimclear_tools/signals.py` | Turns tool outputs into graph routing signals (`ASK_USER`, `REPLAN`, `AUDIT_ROWS`, `disputable_rows`). |
| `claimclear_tools/stubs.py` | Fallback stubs for `policy-kb` tools used only when the `policy-kb` server is disconnected. |
| `examples/show_agent_tools.py` | Prints the exact MCP tools granted to each agent from the live servers. |
| `examples/verify_settlement_demo.py` | End-to-end reference script verifying one settlement through the MCP servers without an LLM. |

---

## 9. Model, Retrieval, OCR & RAGAS Benchmark Comparison

> Benchmarks conducted on Go Digit `GODHLIP24179V022324` (127 clauses) and `development/dev_eval/retrieval/queries_godigit_DRAFT.jsonl` (35 queries, `hybrid + rewrite:glossary`, `k=5`), considering OpenRouter key guardrails and budget limits.

### A. Embedding Models & Retrieval Comparison

| Embedder | Status | Dims | Recall@5 | Precision@5 | MAP@5 | Hit@5 | MRR | Latency | Cost | Best For |
|---|---|---|---|---|---|---|---|---|---|---|
| **`hashing-1024`** *(offline default)* | Tested live | 1024 | 0.752 | 0.177 | 0.554 | 0.800 | 0.582 | `60.2 ms/q` | \$0 | CI / zero-dependency baseline |
| **`qwen/qwen3-embedding-8b`** *(OpenRouter)* | Tested live | 4096 | **0.933** | **0.223** | 0.749 | **0.971** | 0.776 | `~3.90 s` single (`204 ms/q` local rank) | ~18k build + 719 eval tokens | High-dimensional API alternative |
| **`openai/text-embedding-3-small`** *(OpenRouter)* | Tested live | 1536 | **0.933** | **0.223** | 0.746 | **0.971** | 0.764 | `~1.19 s` single (`76 ms/q` local rank) | ~18k build + 663 eval tokens | **BEST (OpenRouter API)** — fastest API latency & smallest API index |
| **`fastembed:BAAI/bge-small-en-v1.5`** *(local ONNX)* | Recorded (`results_reranker_2026-11-20.md`) | 384 | **0.933** | **0.223** | **0.787** | **0.971** | **0.814** | `16.3 ms/q` CPU | \$0 (after ~70 MB download) | **BEST OVERALL (Local / Offline)** — highest MRR & MAP@5, \$0 cost |
| **`baai/bge-m3`** *(OpenRouter)* | Blocked on current OpenRouter key (`HTTP 404` guardrail); `2026-11-09` baseline | 1024 | **0.933** | — | — | **0.971** | 0.789 | API | ~20k build tokens | Unavailable under current OpenRouter guardrail |

> **Best Embedding & Retrieval Choice:**
> - **Best overall (if local `fastembed` is allowed):** **`fastembed:BAAI/bge-small-en-v1.5`** — ties top Recall@5 (`0.933`), achieves the **highest MRR (`0.814`) and MAP@5 (`0.787`)**, runs in **`16.3 ms/q`** on CPU, and incurs **\$0 API cost** while keeping policy wording on-premise.
> - **Best OpenRouter API choice (given key guardrails & \$5 budget):** **`openai/text-embedding-3-small`** — achieves the exact same Recall@5 (`0.933`) as `qwen/qwen3-embedding-8b` and `baai/bge-m3`, is **~3× faster per query** (`1.19 s` vs `3.90 s`), uses **~2.7× fewer dimensions** (`1536` vs `4096`), and avoids the `baai/bge-m3` HTTP 404 guardrail block.

### B. OCR Comparison

| Engine | Tested / Status | Latency | Notes on ClaimClear Bills | Cost | Best For |
|---|---|---|---|---|---|
| **Tesseract** *(current in `document_reader`)* | Tested live (`syn-dev-007/bill.png`, `syn-dev-021/bill.jpg`) | `4.63 s` (noisy PNG, 112 words / 136 spans)<br>`2.74 s` (clean JPG, 104 words / 105 spans) | Fast and accurate on clean scans; noisy/skewed scans produce character noise (`bill.png`) | \$0 | **BEST PRIMARY ENGINE** — lightweight, zero Python dependencies |
| **PaddleOCR** | Comparison candidate (not installed in `.venv`; ~500 MB–1 GB) | ~1–3 s/page CPU | Strongest detection + recognition on skewed hospital tables and noisy phone photos | \$0 | **BEST FALLBACK FOR NOISY SCANS** |
| **docTR** | Comparison candidate (not installed in `.venv`; ~800 MB–1.5 GB) | ~2–5 s/page CPU | Strong layout detection, heavier PyTorch/TF footprint | \$0 | Heavyweight layout-only alternative |

> **Best OCR Choice:** **Tesseract + PaddleOCR fallback** — keep **Tesseract** as the default primary OCR (already installed, zero Python dependency bloat, `$0` cost), and use **PaddleOCR** only as a fallback when Tesseract reports low confidence or unreadable noisy scans (such as `syn-dev-007/bill.png`).

### C. RAGAS Evaluation (`n=8` queries, generator & judge: `openai/gpt-4.1-mini`)

| Embedder | Faithfulness | Answer Relevancy | Context Precision | Context Recall | Hallucination Rate | Avg Response Time | Total Tokens | Verdict |
|---|---|---|---|---|---|---|---|---|
| **`hashing-1024`** *(current)* | **0.975** | 0.975 | 0.573 | 0.812 | **0.013** | **2,767.7 ms** | 22,550 | Baseline (misses semantic paraphrases: lowest Context Recall) |
| **`qwen/qwen3-embedding-8b`** | 0.950 | **0.988** | 0.656 | **0.938** | 0.050 | 5,045.2 ms | 34,699 | Strong Context Recall, but slowest & highest token/hallucination rate |
| **`openai/text-embedding-3-small`** | **0.975** | **0.988** | **0.677** | **0.938** | 0.025 | 4,143.3 ms | 27,694 | **BEST OVERALL (RAGAS)** — highest Context Precision + Recall + Faithfulness |

> **Best RAGAS Winner:** **`openai/text-embedding-3-small`** is the clear winner on OpenRouter — it achieves the **highest Context Precision (`0.677`)**, **highest Context Recall (`0.938`)**, **highest Answer Relevancy (`0.988`)**, and **highest Faithfulness (`0.975`)** with **half the hallucination rate** (`0.025` vs `0.050`), **~18% lower E2E latency**, and **~20% fewer total tokens** than `qwen/qwen3-embedding-8b`.

### D. Generator LLM Comparison for RAGAS (`openai/gpt-6-luna` vs `openai/gpt-4.1-mini`)

Head-to-head over the exact same `openai/text-embedding-3-small` index (`n=8` queries, fixed judge `openai/gpt-4.1-mini`):

| Generator LLM | Faithfulness | Answer Relevancy | Context Precision | Context Recall | Hallucination Rate | Avg Response Time | Generator Tokens | OpenRouter Pricing | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| **`openai/gpt-4.1-mini`** *(current default)* | 0.988 | **1.000** | 0.677 | 0.938 | **0.000** | **5,285.3 ms** | 13,548 (`13,006 + 542`) | Standard mini tier | Strong baseline |
| **`openai/gpt-6-luna`** | **1.000** | **1.000** | 0.677 | 0.938 | **0.000** | 5,379.9 ms | 13,575 (`12,998 + 577`) | **\$0.10 / 1M in · \$0.50 / 1M out** | **BEST (RAGAS + Cost)** — perfect 1.000 Faithfulness & ~4× cheaper |

> **Best Generator LLM Choice:** **`openai/gpt-6-luna`** wins on RAGAS — it hits **1.000 Faithfulness** (vs `0.988`), ties **1.000 Answer Relevancy** and **0.000 Hallucination Rate** at virtually the same latency (`~5.38 s` vs `~5.29 s`), and costs only **\$0.10 / 1M input · \$0.50 / 1M output tokens** on OpenRouter (making it much friendlier on a \$5 API key budget).

**Running RAGAS in ClaimClear** (`development/dev_eval/retrieval/ragas_eval.py`):

```bash
# Out-of-the-box lightweight OpenRouter RAGAS runner (no extra packages needed):
.venv/bin/python development/dev_eval/retrieval/ragas_eval.py --limit 8

# Optional official `ragas` backend (install into a separate/eval environment):
pip install -r requirements-eval.txt
python development/dev_eval/retrieval/ragas_eval.py --backend ragas --limit 8
```

### E. Reranker Comparison (`FastEmbedReranker` / `Xenova/ms-marco-MiniLM-L-6-v2` vs No Reranker)

In `servers/policy_kb/policy_kb/rerankers.py`, `FastEmbedReranker` defaults to `Xenova/ms-marco-MiniLM-L-6-v2`. Evaluated on 35 Go Digit `GODHLIP24179V022324` queries (`hybrid + glossary`, `k=5`, CPU; `results_reranker_2026-11-20.md`):

| First-Stage Embedder | Reranker | Recall@5 | Precision@5 | MAP@5 | Hit@5 | MRR | Latency (CPU) | Verdict |
|---|---|---|---|---|---|---|---|---|
| **`hashing-1024`** *(offline)* | **No reranker (`none`)** | 0.752 | 0.177 | 0.554 | 0.800 | 0.582 | **13.5 ms/q** | Baseline offline |
| **`hashing-1024`** *(offline)* | **`FastEmbedReranker` (`Xenova/ms-marco-MiniLM-L-6-v2`)** | **0.890** | **0.211** | **0.715** | **0.943** | **0.760** | 2,825 ms/q | **Best only when restricted to `hashing-1024`** |
| **`bge-small-en-v1.5`** *(semantic)* | **No reranker (`none`)** | **0.933** | **0.223** | **0.787** | **0.971** | **0.814** | **16.3 ms/q** | **BEST OVERALL** — highest accuracy & ~175× faster |
| **`bge-small-en-v1.5`** *(semantic)* | **`FastEmbedReranker` (`Xenova/ms-marco-MiniLM-L-6-v2`)** | 0.862 | 0.200 | 0.706 | 0.914 | 0.755 | 2,848 ms/q | Hurts semantic retrieval (undoes glossary rewrite) |

> **Best Reranker Choice:** Keep **No reranker (`CLAIMCLEAR_POLICY_KB_RERANKER=none`)** paired with a semantic embedder (`bge-small-en-v1.5` or `openai/text-embedding-3-small`) — it achieves higher Recall@5 (`0.933` vs `0.862`), higher MRR (`0.814` vs `0.755`), and is ~175× faster (`16.3 ms/q` vs `2,848 ms/q`). Enable `FastEmbedReranker` (`Xenova/ms-marco-MiniLM-L-6-v2`) only in fully offline `hashing-1024` deployments that can tolerate `~2.8 s/q` CPU latency.
