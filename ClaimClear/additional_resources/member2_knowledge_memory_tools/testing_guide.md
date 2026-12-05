# ClaimClear — Architecture & Complete Testing Guide (Linux / macOS)

> **Environment rule:** ClaimClear uses **two separate Python environments** because `langchain-mcp-adapters` requires `mcp` 1.x while the MCP servers use `mcp` 2.3:
> - **`.venv`** — all 5 MCP servers, `memory`, `contracts`, and server-side evaluations
> - **`.venv-agents`** — `agents/orchestration`, `agents/toolkit`, `ui_chainlit`, `security`, smoke tests, and graph evaluations

All commands below assume your working directory is `ClaimClear/`:

```bash
cd ClaimClear
```

---

## Contents
1. [System Architecture Diagram](#system-architecture-diagram)
2. [Component-Level Diagrams](#component-level-diagrams)
3. [End-to-End Data Flow](#end-to-end-data-flow)
4. [Testing Scenarios](#testing-scenarios)
5. [Prerequisites & Switching Environments](#1-prerequisites)
6. [Quick Whole-Application & Smoke Tests](#2-quick-whole-application--smoke-tests)
7. [All Agents & Orchestration](#3-all-agents--orchestration)
8. [Memory](#4-memory)
9. [All 5 MCP Servers & Shared Contracts](#5-all-5-mcp-servers--shared-contracts)
10. [Retrieval & Reranking (`policy_kb`)](#6-retrieval--reranking-policy_kb)
11. [Notes on `pytest` Output & Skipped Tests](#7-notes-on-pytest-output--skipped-tests)
12. [File-by-File Architecture Reference](#8-file-by-file-architecture-reference)
13. [Model, Retrieval, OCR & RAGAS Benchmark Comparison (All 35 Queries)](#9-model-retrieval-ocr--ragas-benchmark-comparison-all-35-queries)
14. [Complete Dataset & Test Suite Coverage](#10-complete-dataset--test-suite-coverage)
15. [Document Reader: With LLM vs. Without LLM (MCP Server)](#11-document-reader-with-llm-vs-without-llm-mcp-server)
16. [Production Hosting (Docker / HF Spaces) vs. Local Environment](#12-production-hosting-docker--hf-spaces-vs-local-environment)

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

## 9. Model, Retrieval, OCR & RAGAS Benchmark Comparison (All 35 Queries)

> **Scope & Budget:** All retrieval, reranker, and RAGAS benchmarks below were re-run live across **all 35 queries** in `ClaimClear/development/dev_eval/retrieval/queries_godigit_DRAFT.jsonl` over Go Digit `GODHLIP24179V022324` (`127` clauses, `125` with text; `hybrid + rewrite:glossary`, `k=5`). Remaining OpenRouter credit after all runs: **\$3.20 / \$5.00**.

### When & Which Model Is Used in ClaimClear

| Stage | Default Model (Code) | Local / Optional Alternatives |
|---|---|---|
| **Document Extraction (`llm_extractor`)** | `openai/gpt-4.1-mini` (via OpenRouter, or `CLAIMCLEAR_EXTRACTION_MODEL`) | Local LLM (`qwen2.5:7b` / `llama3.1:8b` via Ollama) or no-LLM stand-in |
| **Document Classification (`identify.py`)** | Same as Chat LLM (`openai/gpt-4.1-mini`) | Local LLM |
| **Input Guardrails (`security/`)** | `rules` + `openai/gpt-oss-safeguard-20b` (OpenRouter) | `rules` only when offline |
| **Policy Retrieval Embedder (`policy_kb`)** | `hashing-1024` (offline default in `start.py`) | `fastembed:BAAI/bge-small-en-v1.5` (local ONNX), `openai/text-embedding-3-small`, `qwen/qwen3-embedding-8b` |
| **Policy Query Rewriter (`policy_kb`)** | `GlossaryRewriter` (deterministic, no LLM) | `openrouter`, `glossary+openrouter` |
| **Policy Reranker (`policy_kb`)** | `NoReranker` (`none`, off by default) | `fastembed:Xenova/ms-marco-MiniLM-L-6-v2` |
| **Chat / Explainer / Q&A (`chat.py`)** | `openai/gpt-4.1-mini` (OpenRouter) | `openai/gpt-6-luna` or local Ollama / LM Studio / llama.cpp |
| **OCR (`document_reader`)** | **Tesseract OCR** (no LLM) + PyMuPDF | PaddleOCR / docTR (optional fallback candidates) |

### A. Embedding Models & Retrieval Comparison (`n=35` queries, `k=5`)

| Embedder | Status (Live Run) | Dims | Recall@5 | Precision@5 | MAP@5 | Hit@5 | MRR | Latency | Cost | Best For |
|---|---|---|---|---|---|---|---|---|---|---|
| **`hashing-1024`** *(offline default)* | Tested live (`n=35`) | 1024 | 0.752 | 0.177 | 0.554 | 0.800 | 0.582 | `41.0 ms/q` (6-mode avg) | \$0 | Zero-dependency CI baseline |
| **`fastembed:BAAI/bge-small-en-v1.5`** *(local ONNX)* | Tested live (`n=35`) | 384 | **0.933** | **0.223** | **0.787** | **0.971** | **0.814** | `144.9 ms/q` (6-mode avg; `16.3 ms/q` hybrid) | \$0 (~67 MB download) | **BEST OVERALL (Local / Offline)** — highest MRR & MAP@5, \$0 cost |
| **`openai/text-embedding-3-small`** *(OpenRouter)* | Tested live (`n=35`) | 1536 | **0.933** | **0.223** | 0.746 | **0.971** | 0.764 | `~1.19 s` single (`76 ms/q` local rank) | ~18k build + 663 eval tokens | **BEST (OpenRouter API)** — fastest API latency & smallest API index |
| **`qwen/qwen3-embedding-8b`** *(OpenRouter)* | Tested live (`n=35`) | 4096 | **0.933** | **0.223** | 0.749 | **0.971** | 0.776 | `~3.90 s` single (`204 ms/q` local rank) | ~18k build + 719 eval tokens | High-dimensional API alternative |
| **`baai/bge-m3`** *(OpenRouter)* | Blocked on current OpenRouter key (`HTTP 404` guardrail); `2026-11-09` baseline | 1024 | **0.933** | — | — | **0.971** | 0.789 | API | ~20k build tokens | Unavailable under current OpenRouter guardrail |

> **Best Embedding & Retrieval Choice:** **`fastembed:BAAI/bge-small-en-v1.5`** is the best overall (`0.933` Recall@5, highest **`0.814` MRR** and **`0.787` MAP@5**, \$0 API cost). For OpenRouter API usage under key guardrails, **`openai/text-embedding-3-small`** is best (same `0.933` Recall@5, ~3× faster than `qwen/qwen3-embedding-8b`).

### B. OCR Comparison (All 4 Image Bills Across `dev` & `Complete_Dataset`)

| Engine | Live Test Coverage | Measured Latency & Output | Notes on ClaimClear Bills | Cost | Best For |
|---|---|---|---|---|---|
| **Tesseract** *(current in `document_reader`)* | Tested live on **all 4 image bills** (`syn-dev-007/bill.png`, `syn-dev-021/bill.jpg`, `CC_DEV_027/02_itemised_bill.png`, `CC_DEV_041/02_itemised_bill.jpg`) | PNG (`112` words / `136` spans): `13.2–15.8 s`<br>JPG (`104` words / `105` spans): `6.9–9.9 s` | Clean on typed phone photos (`bill.jpg`), noisy characters on skewed/low-contrast PNG (`bill.png`: `Patient mame O05 PORQWARKe`) | \$0 | **BEST PRIMARY ENGINE** — lightweight, zero Python dependencies |
| **PaddleOCR** | Comparison candidate (not installed in `.venv`; ~500 MB–1 GB) | ~1–3 s/page CPU | Strongest detection + recognition on skewed hospital tables and noisy phone photos | \$0 | **BEST FALLBACK FOR NOISY SCANS** |
| **docTR** | Comparison candidate (not installed in `.venv`; ~800 MB–1.5 GB) | ~2–5 s/page CPU | Strong layout detection, heavier PyTorch/TF footprint | \$0 | Heavyweight layout-only alternative |

### C. RAGAS Evaluation Across All 4 Embedders (`n=35` queries, generator & judge: `openai/gpt-4.1-mini`)

| Embedder | Queries (`n`) | Faithfulness | Answer Relevancy | Context Precision | Context Recall | Hallucination Rate | Avg E2E Time | Total Tokens (Gen + Judge) | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| **`hashing-1024`** *(offline default)* | 35 | 0.991 | 0.983 | 0.543 | 0.752 | 0.006 | `2,896.5 ms` | 76,039 (`36,838 + 39,201`) | Baseline (lowest Context Precision & Recall) |
| **`fastembed:BAAI/bge-small-en-v1.5`** *(local ONNX)* | 35 | **0.999** | **0.997** | **0.764** | **0.933** | **0.001** | **2,382.6 ms** | 97,542 (`47,601 + 49,941`) | **BEST OVERALL (RAGAS)** — #1 on all 5 metrics & fastest E2E |
| **`openai/text-embedding-3-small`** *(OpenRouter)* | 35 | 0.994 | 0.991 | 0.724 | **0.933** | 0.006 | `2,604.5 ms` | 98,059 (`47,854 + 50,205`) | **BEST OPENROUTER API** — faster & fewer tokens than Qwen3 |
| **`qwen/qwen3-embedding-8b`** *(OpenRouter)* | 35 | 0.996 | 0.989 | 0.740 | **0.933** | 0.004 | `2,787.7 ms` | 112,739 (`55,202 + 57,537`) | Strong precision, highest token usage & slowest API |

### D. Generator LLM Comparison for RAGAS (`n=35` queries, `openai/text-embedding-3-small`, fixed judge: `openai/gpt-4.1-mini`)

| Generator LLM | Queries (`n`) | Faithfulness | Answer Relevancy | Context Precision | Context Recall | Hallucination Rate | Avg E2E Time | Generator Tokens | OpenRouter Pricing | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| **`openai/gpt-4.1-mini`** *(current default)* | 35 | 0.993 | **0.991** | 0.724 | 0.933 | 0.007 | **2,431.5 ms** | 47,951 | Standard mini tier | **BEST FOR SPEED & EXTRACTION** (`37/42` dev cases extracted cleanly) |
| **`openai/gpt-6-luna`** | 35 | **0.999** | **0.991** | 0.724 | 0.933 | **0.001** | 3,964.4 ms | 48,528 | **\$0.10 / 1M in · \$0.50 / 1M out** | **BEST FOR RAGAS FAITHFULNESS & COST** (~4× cheaper, `0.001` hallucination) |

**Running RAGAS in ClaimClear** (`ClaimClear/development/dev_eval/retrieval/ragas_eval.py`):

```bash
.venv/bin/python development/dev_eval/retrieval/ragas_eval.py --limit 35
# Or with official `ragas` package after `pip install -r requirements-eval.txt`:
python development/dev_eval/retrieval/ragas_eval.py --backend ragas --limit 35
```

### E. Reranker Comparison (`FastEmbedReranker` / `Xenova/ms-marco-MiniLM-L-6-v2` vs No Reranker, `n=35` queries)

| First-Stage Embedder | Reranker | Recall@5 | Precision@5 | MAP@5 | Hit@5 | MRR | 6-Mode Avg Latency (CPU) | Verdict |
|---|---|---|---|---|---|---|---|---|
| **`hashing-1024`** *(offline)* | **No reranker (`none`)** | 0.752 | 0.177 | 0.554 | 0.800 | 0.582 | **41.0 ms/q** | Offline baseline |
| **`hashing-1024`** *(offline)* | **`FastEmbedReranker` (`Xenova/ms-marco-MiniLM-L-6-v2`)** | **0.890** | **0.211** | **0.715** | **0.943** | **0.760** | `10,671.3 ms/q` | Helps only on weak `hashing-1024` |
| **`fastembed:BAAI/bge-small-en-v1.5`** *(semantic)* | **No reranker (`none`)** | **0.933** | **0.223** | **0.787** | **0.971** | **0.814** | **144.9 ms/q** (`16.3 ms/q` hybrid) | **BEST OVERALL** — higher accuracy & ~90× faster |
| **`fastembed:BAAI/bge-small-en-v1.5`** *(semantic)* | **`FastEmbedReranker` (`Xenova/ms-marco-MiniLM-L-6-v2`)** | 0.862 | 0.200 | 0.706 | 0.914 | 0.755 | `13,116.8 ms/q` | Hurts semantic retrieval (undoes glossary rewrite) |

---

## 10. Complete Dataset & Test Suite Coverage

### A. Dataset Inventory & Cases Run

| Dataset Split | Location | Cases / Files on Disk | What Ran Live | Result |
|---|---|---|---|---|
| **Development (`dev`)** | `ClaimClear/development/dev_data/dataset/dev/cases/` | **42 cases** (`20 gen-dev-*` + `22 syn-dev-*`) | `dev_eval/dev_cases/run.py` (C0) + `dev_eval/graph_dev_cases/run.py` | **42/42** completed (`711` MCP calls); **41/42** overall verdicts, **90/93** rows, **31/31** payable, **40/40** disputable |
| **Held-Out (`heldout`)** | `ClaimClear/development/dev_data/dataset/heldout/` | **0 cases** *(not included in repo)* | Auto-skipped by `conftest.py` | `6` settlement + `11` doc-reader + `31` case-records tests skipped |
| **Complete Dataset (`Golden_Development`)** | `ClaimClear/Complete_Dataset/Golden_Development/` | **42 cases** (`183` PDFs, `2` images) | File/PDF integrity + live Tesseract OCR on both images | Both images extracted (`687` & `616` chars) |
| **Complete Dataset (`Golden_Evaluation`)** | `ClaimClear/Complete_Dataset/Golden_Evaluation/` | **70 cases** (`304` PDFs, `0` images) | Dataset structure & PDF count verified | Ready for `ui_judge_eval.py` (skipped full LLM run to preserve \$3.20 API budget) |
| **RedTeam (`redteam`)** | `ClaimClear/additional_resources/generate_data/data/redteam/` | **40 cases** (`30` attacks + `10` clean controls `RT-N`, `181` PDFs) | Offline `RulesGuard` + `document_reader` hidden-text scan across all 40 cases | `4/30` attacks flagged by keyword rules (`1/30` hidden text), `0/10` clean false positives |
| **Retrieval Eval Queries** | `ClaimClear/development/dev_eval/retrieval/queries_godigit_DRAFT.jsonl` | **35 queries** | Full live retrieval, reranker & RAGAS runs across all 4 embedders + 2 LLMs | All **35 queries** scored |

### B. Full `pytest` Suite Results (Verified Live)

| Suite | Passed | Skipped | Failed | Notes |
|---|---|---|---|---|
| **`settlement_engine`** | **357** | 6 | 0 | Held-out split skipped |
| **`case_records`** | **31** | 35 | 0 | Held-out + PostgreSQL skipped |
| **`policy_kb`** | **113** | 4 | 0 | PostgreSQL + LangChain skipped |
| **`insurer_portal`** | **13** | 0 | 0 | — |
| **`document_reader`** | **69** | 11 | 0 | Held-out split skipped |
| **`memory`** | **72** | 42 | 0 | PostgreSQL skipped |
| **`contracts`** | **22** | 0 | 0 | — |
| **`agents/toolkit`** | **50** | 0 | 0 | Live against all 5 MCP servers |
| **`agents/orchestration`** | **579** | 1 | 1 | `test_set32_live_question_answered` failed (`KeyError: 'answers'` because `SET-32` no longer triggers `ask_user`) |
| **`tests/run_smoke.py`** | **90** (`11+45+34`) | 2 | 0 | Smoke + security + Chainlit UI quick tests |

---

## 11. Document Reader: With LLM vs. Without LLM (MCP Server)

ClaimClear splits **reading raw files** from **structured schema extraction**:

1. **Without LLM — `document-reader` MCP Server (`8105`, `servers/document_reader/`):**
   - **How it works:** Uses **PyMuPDF** for digital PDFs and **Tesseract OCR** for images/scans, returning bounding-box spans (`span_id`), visible `text`, and separated `hidden_text` (6 hidden-text rules: invisible render, zero opacity, `<2 pt`, white-on-white, covered, off-page), plus PDF metadata/annotations/forms, cached by file `SHA-256`.
   - **Used by:** `case-records` (`get_document_text`) and `ui_chainlit` security pipeline.
   - **Role:** Produces raw verifiable text & spans; **does not map lines into `ClaimIn` / `LetterIn` JSON**.
2. **With LLM — `llm_extractor` (`claimclear_graph/extraction.py`):**
   - **How it works:** Takes **only `visible_text`** (never `hidden_text`) and calls `llm.with_structured_output(ClaimIn / LetterIn)` using `openai/gpt-4.1-mini` (or local LLM), then runs deterministic `normalise()` to clean currency symbols (`₹`, commas) and Indian `DD/MM/YYYY` dates before passing to `settlement_engine` for strict Pydantic validation.
   - **Without `llm_extractor`:** Used in `dev_eval/dev_cases` and `graph_dev_cases` via pre-extracted dataset stand-ins (`claim` and `letter` loaded into initial state).

| Dimension | Document Reader MCP Only (No LLM) | Document Reader MCP + `llm_extractor` (With LLM) |
|---|---|---|
| **Output** | Page text, bounding-box spans, `hidden_text` channel | Structured `ClaimIn` (bill lines, dates) + `LetterIn` (deduction rows) |
| **Speed & Cost** | Fast (`~0.1 s` digital PDF; `7–15 s` OCR), **\$0** | Adds 2 LLM calls (`~2–5 s`, up to `4,000` tokens/call) |
| **Reliability** | Deterministic; refuses unreadable scans (`ocr_status="unavailable"`) | `gpt-4.1-mini`: **37/42** dev cases extracted cleanly (`gpt-6-luna`: 15 schema refusals); engine rejects invalid numbers |
| **Security** | Enforces 25 MB / 50-page limits & separates `hidden_text` | Only receives `visible_text`; prompt treats document text strictly as data |

---

## 12. Production Hosting (Docker / HF Spaces) vs. Local Environment

| Component | Production Hosting (Docker / HF Spaces) | Local Environment (`python3 start.py`) |
|---|---|---|
| **Runtime & Isolation** | `python:3.13-slim` container, non-root user `claimclear` (UID 1000), `start.py --no-browser --no-local-llm` | Host OS Python (`3.12–3.13` via `.venv` + `.venv-agents`, or `--download-python`) |
| **Chat LLM** | **OpenRouter** (`openai/gpt-4.1-mini` default; `CLAIMCLEAR_AUTO_LOCAL=0`) | **Local LLM auto-detected first** (Ollama `:11434`, LM Studio `:1234`, llama.cpp `:8080` via `start_llm.py`), else OpenRouter, else no-LLM mode |
| **Document Extraction LLM** | **OpenRouter** (`openai/gpt-4.1-mini` or `CLAIMCLEAR_EXTRACTION_MODEL`) | Same as Chat LLM (Local LLM or OpenRouter) |
| **Input Guardrails** | `CLAIMCLEAR_GUARDS=rules,safeguard` (`rules` + `openai/gpt-oss-safeguard-20b` on OpenRouter) + PDF scrub + consistency check | Same (`rules,safeguard` when `OPENROUTER_API_KEY` is set; `rules` only if offline) |
| **Embedder (`policy_kb`)** | **`hashing-1024`** (built at Docker image build time via `start.py --setup-only`, no API key needed at build) | **`hashing-1024`** by default; optionally `fastembed:BAAI/bge-small-en-v1.5`, `openrouter:openai/text-embedding-3-small`, or `qwen/qwen3-embedding-8b` |
| **Reranker (`policy_kb`)** | **`none`** (`NoReranker` — off by default) | **`none`** by default (optional `fastembed:Xenova/ms-marco-MiniLM-L-6-v2`) |
| **Query Rewriter (`policy_kb`)** | **`glossary`** (`GlossaryRewriter` — deterministic, no LLM) | **`glossary`** by default (optional `glossary+openrouter`) |
| **OCR (`document_reader`)** | **Tesseract OCR** (`tesseract-ocr` + `tesseract-ocr-eng` installed in image) + **PyMuPDF** | **Tesseract OCR** (installed on host) + **PyMuPDF** |
| **Web UI & Reverse Proxy** | **Chainlit** (`:8001` internal) behind **nginx** (`:8000` container → `:80` host) | **Chainlit** directly on `:8001` (non-root Linux) or `:80` |
| **Monitoring & Tracing** | **Prometheus `2.53.1`** (`/prometheus/`) + **Grafana `11.1.0`** (`/grafana/`) + `prometheus_client` + **LangSmith** | **LangSmith** (if `LANGSMITH_API_KEY` is set); Prometheus/Grafana off (`CLAIMCLEAR_MONITORING` unset) |
| **Storage & Checkpoints** | Docker volume `claimclear-var:/app/var` (SQLite + JSON stores + `DryRunPortal`); optionally **PostgreSQL + pgvector + MinIO** (`deploy/storage.compose.yml`) | Local `ClaimClear/var/` (SQLite + JSON stores + `DryRunPortal`, auto-purged on exit unless `--keep-data`); `MemorySaver()` in `ui_chainlit/app.py` |
