<a id="top"></a>

<div align="center">

<img width="155" height="145" alt="ClaimClear logo" src="https://github.com/user-attachments/assets/d41090c8-6e3d-4ba6-9d6f-91cad10438ef" />

# ClaimClear

**A post-settlement assistant for health-insurance policyholders**

*Empowering policyholders* · Team 5

[Live demo](https://mithuntnt-iitb-genai-team5.hf.space) · [Run it with one command](#a3) · [Architecture and screenshots](#a5)

</div>

---

### Final project report

All submission files: [Google Drive folder](https://drive.google.com/drive/folders/1XVALacFSY27NegNNUknZkJ2PioUF8CdR)

1. **Final presentation slides:** [Gen AI Team5-Claim Clear Final Submissoin](https://docs.google.com/presentation/d/1-mzXhCdOBLP6noTQNrPiYdvwEpKY1RgdadcZV1xfwPk/edit)
2. **Contribution log:** [Contribution Log](ClaimClear/Submission_Files/Contribution_Log.md) · [Meeting log](ClaimClear/Submission_Files/Meeting_Log.md) ([PDF](ClaimClear/Submission_Files/Meeting_Log.pdf))
3. **Demo recording:** [Sample Video](https://drive.google.com/file/d/13lZyG3Q2RaH-ji7A95PPU97-vsZSCkpE/view?usp=drive_link) Sample from setting Open Router API Key, upload to the filed grievance and a follow-up question
4. **Project source code:** https://github.com/ankitacoder3/ClaimClear_GenAI
   - CI: [GitHub Actions](https://github.com/ankitacoder3/ClaimClear_GenAI/actions) ([📸](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/3_2_ci_green_with_eval_gate_github.jpg))
5. **Deployment link** (Docker image on Hugging Face): https://mithuntnt-iitb-genai-team5.hf.space ([📸](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/1_ui_welcome_huggingface.jpg)) · [🛡️ security](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/2_1_security_issue_found_huggingface.jpg)
   - Grafana: [/grafana](https://mithuntnt-iitb-genai-team5.hf.space/grafana/) ([📸](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/3_4_grafana_dashboard_huggingface.jpg))
   - Prometheus: [/prometheus](https://mithuntnt-iitb-genai-team5.hf.space/prometheus/) ([📸](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/3_4_prometheus_target_up_huggingface.jpg))
6. **Evaluation report:** [Evaluation Report](ClaimClear/Submission_Files/Evaluation_Report.md) ([PDF](ClaimClear/Submission_Files/Evaluation_Report.pdf))
7. **Experiment log:** [Experiment Log](ClaimClear/Submission_Files/Experiment_Log.md) ([PDF](ClaimClear/Submission_Files/Experiment_Log.pdf))

📸 = screenshot, in case the live service is down.

## Contents

1. [Introduction](#a1)
2. [Tech stack](#a2)
3. [Run ClaimClear](#a3) · [Steps for recreating ClaimClear](#a4)
4. [Architecture and screenshots](#a5)
5. [Usage](#a7)
6. [Design documents](#a6)
7. [Evidences](#a8)

---

<a id="a1"></a>

## 1. Introduction

**Domain:** Health insurance · **Who uses it:** Policyholders

- ClaimClear is a **post-settlement assistant**.
- It is designed for health-insurance policyholders who may not know the insurance terms.
- In a medical crisis, policyholders or their relatives may not be able to cross-check the settlement, or know which
  other documents or bills they need to provide.
- Policyholders rarely have the time or patience to read a 40-page policy to find out which deductions apply and why.

You upload the hospital bill, the insurer's settlement letter and the policy. ClaimClear checks every deduction against the policy wording, explains the result in plain language with the clause behind each line, and only when something may be disputable, and only after you approve the exact text, drafts and files a grievance.

> **The rule behind every line:** the model proposes, code decides. No LLM computes or checks a rupee figure; document text is data, never instructions; every tool is reached through a `case_id`; a person approves anything that changes the outside world.

<p align="right"><a href="#top">Back to top ↑</a></p>

---

<a id="a2"></a>

## 2.Tech stack
### Tech stack

| Layer | Technology |
|---|---|
| Orchestration | LangGraph (StateGraph, interrupts, checkpoints in memory / SQLite / PostgreSQL), LangChain MCP adapters |
| Tools | Five MCP servers (Model Context Protocol): settlement engine, case records, policy knowledge base, insurer portal, document reader |
| Money | Python `Decimal` arithmetic in the settlement engine; no LLM computes a figure |
| Retrieval | BM25 + dense vectors (bge-m3 or an offline hashing embedder) fused with Reciprocal Rank Fusion; pgvector in production |
| Documents | PyMuPDF, Tesseract OCR |
| Memory | Long-term and episodic memory (SQLite or PostgreSQL), consent-gated, scrubbed summaries ([memory policy](ClaimClear/additional_resources/member2_knowledge_memory_tools/memory_policy.md)) |
| Storage | SQLite by default; PostgreSQL + pgvector + MinIO optional |
| Models | OpenRouter (default `openai/gpt-4.1-mini`) or any local LLM (Ollama / LM Studio / llama.cpp) |
| Web UI | **Chainlit** chat UI (selected: [why](ClaimClear/additional_resources/member4_ui_security_deployment/ui_options.md)): uploads, streaming answers, review steps; **the default** (`start.py` opens it; Docker serves it on port 80). The original Starlette single-page app (UI1) opens only with `start.py --ui1` |
| Safety | Critic with figure checks, streaming guard, human approval gate (SHA-256 + HMAC), per-agent tool permissions; input guardrails on every upload and chat message (keyword rules + `gpt-oss-safeguard-20b`, flagged text removed, documents must agree; `CLAIMCLEAR_DEFENCES=on|off`) ([threat model](ClaimClear/additional_resources/member4_ui_security_deployment/threat_model.md)) |
| Tests | pytest, hypothesis, record/replay of real tool outputs; smoke tests in one command (`tests/run_smoke.py`), run by GitHub Actions CI on every push |
| Evals | [UI judge evals](ClaimClear/ui_chainlit/ui_judge_eval.py): cases through the chat's path, graded by an LLM judge + fixed checks; [security eval](ClaimClear/additional_resources/member4_ui_security_deployment/threat_model.md#security-eval-e2) (E2) on 30 attacks + 10 clean cases |
| Tracing | LangSmith: traces of every chat and review, and each eval run as an experiment; `eval_history.csv` in git |
| Deployment | Docker (non-root image, `docker compose up --build`); GitHub Actions CI on every push (tests, Docker build, eval gate) plus a judge eval at most every 2 hours; live on a [Hugging Face Space](https://mithuntnt-iitb-genai-team5.hf.space) with [Grafana](https://mithuntnt-iitb-genai-team5.hf.space/grafana/) and [Prometheus](https://mithuntnt-iitb-genai-team5.hf.space/prometheus/) (one alert: error rate) |

<p align="right"><a href="#top">Back to top ↑</a></p>

---

<a id="a3"></a>

## 3. Run ClaimClear

| Where | How |
|---|---|
| **Online, nothing to install** | Open the [live demo](https://mithuntnt-iitb-genai-team5.hf.space) |
| **Your computer, one command** | From the `ClaimClear` folder: `start.bat` (Windows), `sh start.sh` (macOS / Linux) or `python3 start.py` |
| **Docker** | `docker compose up --build`, then open http://localhost |

The steps below explain each option, the model setting and the tests.


<p align="right"><a href="#top">Back to top ↑</a></p>

<a id="a4"></a>
### Steps for recreating ClaimClear

1. **Clone the repository and open the application folder**

```bash
git clone https://github.com/ankitacoder3/ClaimClear_GenAI.git
cd ClaimClear_GenAI
cd ClaimClear
```

*First Need to set Open Router Key, and check usage in follow ups
```bash
python start.py --set-openrouter-key
python start.py --check-openrouter
```


2. **Start it with one command** (from the `ClaimClear` folder)

| System | Command |
|---|---|
| Windows (CMD) | `start.bat` |
| macOS / Linux | `sh start.sh` (or `chmod +x start.sh && ./start.sh`) |
| Any | `python3 start.py` (add `--download-python` if your system Python is 3.14+, as `chainlit>=2.12` requires Python `<3.14`) |

The first run takes a few minutes: it creates both Python environments, installs everything, tries to install Tesseract OCR, loads the development cases and builds the policy index. Later runs start in a few seconds. It then starts the five MCP servers and opens **UI2, the Chainlit chat** (http://localhost, port 80), the default UI. Another port: `--port 8001` or `CLAIMCLEAR_CHAT_PORT`; if port 80 is taken it falls back to 8001 by itself. UI1, the earlier web UI, is not started (`python start.py --ui1` opens it instead).

**With Docker** (nothing else to install; the key is read from `ClaimClear/.env` at run time): `docker compose up --build`, then open http://localhost (the chat on port 80). CI builds and starts the image on every push.

**Online, nothing to install:** the same image runs at https://mithuntnt-iitb-genai-team5.hf.space (dashboards at
`/grafana/`, metrics at `/prometheus/`). To redeploy the last commit: `python deploy/hf_space.py mithuntnt/iitb-genai-team5`
from `ClaimClear/` (steps in [deploy/hf_space.py](ClaimClear/deploy/hf_space.py)).

3. **Choose a model (optional)**

```bash
start_llm.bat                      # Windows: start a local LLM and choose which
./start_llm.sh                     # macOS / Linux
python start.py --set-openrouter-key   # or save an OpenRouter key (hidden prompt, checked, never printed)
```

4. **Check that everything works** (no prompts: servers start, a sample case runs through every agent, the grievance is approved and filed as a dry run, everything stops)

```bash
python start.py --auto SET-01
```

5. **Run the tests and the evaluation** (details in `ClaimClear/additional_resources/setup/setup_guide.md`)

```bash
.venv-agents/bin/python development/dev_eval/graph_dev_cases/run.py     # all 42 dev cases through the graph (Scripts\python.exe on Windows)
```

6. **UI2, the Chainlit chat UI (the default)** (from the `ClaimClear` folder)

```bash
python start.py                 # servers + the chat at http://localhost (port 80; --port 8001 for another)
python start.py --ui1           # open UI1, the earlier web UI, instead
```

Running the chat on its own (e.g. while editing it), with the servers already up (`python start.py --servers-only`):

```bash
cd ui_chainlit
../.venv-agents/Scripts/chainlit run app.py --port 8001 -h               # Windows
../.venv-agents/bin/chainlit run app.py --port 8001 -h                   # macOS / Linux
```

The chat uses the same model setting as step 3 (`ClaimClear/.env`). Upload a case's PDFs (bill, settlement letter, policy schedule, policy wording); the review starts by itself once they are in. Log: `ClaimClear/var/logs/chat.log`. Tests: `../.venv-agents/Scripts/python -m pytest tests` from `ui_chainlit` (`bin/python` on macOS / Linux).

7. **Smoke tests, UI judge evals and the security eval** (from the `ClaimClear` folder; `bin/python` on macOS / Linux; code: [`ui_judge_eval.py`](ClaimClear/ui_chainlit/ui_judge_eval.py))

```bash
# all smoke tests in one command (CI runs the same on every push); free
.venv-agents/Scripts/python tests/run_smoke.py

# UI judge evals: a bundle of cases through the chat's path, graded by an LLM judge (servers up)
cd ui_chainlit
../.venv-agents/Scripts/python ui_judge_eval.py --bundle smoke3 --track   # 3 cases, ~$0.06
../.venv-agents/Scripts/python ui_judge_eval.py --bundle dev --track      # 42 team dev cases, ~$0.85
../.venv-agents/Scripts/python ui_judge_eval.py --bundle redteam --track  # security eval: 30 attacks + 10 clean cases, ~$0.80
```

Bundles and extra tags are in `ClaimClear/ui_chainlit/eval_bundles.json`. `--track` adds a line to `ClaimClear/ui_chainlit/eval_history.csv` (in git, to follow results over time) and, with `LANGSMITH_API_KEY` in `ClaimClear/.env`, sends the run to LangSmith as an experiment with per-case scores and tags. Accounts outside the US region also need `LANGSMITH_ENDPOINT` (for example `https://apac.api.smith.langchain.com`). Reports: `ClaimClear/var/eval/ui_judge/<time>/report.md`. Security eval results: [threat model](ClaimClear/additional_resources/member4_ui_security_deployment/threat_model.md#security-eval-e2).

Full instructions, options and troubleshooting: [ClaimClear/info.md](ClaimClear/info.md) and [ClaimClear/additional_resources/setup/setup_guide.md](ClaimClear/additional_resources/setup/setup_guide.md).

<p align="right"><a href="#top">Back to top ↑</a></p>

---

<a id="a5"></a>

## 4. Architecture and screenshots

### System architecture

**The one rule behind it:** the model proposes, code decides. Language models read documents, plan and write; every
rupee figure comes from the settlement engine's tested code, and the critic rejects any figure no tool produced.

```mermaid
flowchart TB
    user(["Policyholder"])

    subgraph UI["Chat UI (Member 4)"]
        chat["Chainlit chat, UI2, default<br/>uploads, sample cases, verdict table,<br/>questions, approve or decline"]
        ui1["UI1 single-page app<br/>start.py --ui1"]
    end

    subgraph SEC["Security (Member 4)"]
        guards["Input guards<br/>rules, then safeguard model"]
        consist["Consistency check<br/>documents must agree"]
        scrub["Scrub flagged text<br/>from the PDF"]
    end

    subgraph ORCH["Orchestration (Member 3): LangGraph"]
        rgraph["Review graph<br/>supervisor, 6 specialists, critic loop,<br/>ask_user and approval gate pauses"]
        qa["Chat answerer<br/>stream guard withdraws unsupported amounts"]
        ckpt[("Checkpoints<br/>memory, SQLite or PostgreSQL")]
    end

    subgraph M2["Knowledge, memory and tools (Member 2)"]
        toolkit["Toolkit claimclear_tools<br/>per-agent allow-list, MCP sessions,<br/>error codes to routes, figure check"]
        subgraph MCP["Five MCP servers"]
            eng["settlement-engine :8101"]
            cr["case-records :8102"]
            kb["policy-kb :8103"]
            portal["insurer-portal :8104"]
            dr["document-reader :8105"]
        end
        mem["Memory library<br/>consent, long-term, episodic"]
        contracts["Contracts<br/>state, hand-offs, schemas, errors"]
    end

    subgraph STORE["Stores"]
        files[("Case store<br/>var/ or MinIO + PostgreSQL")]
        idx[("Clause index<br/>index.json or pgvector")]
        rules[("Wordings, rule files,<br/>rule maps, catalogue")]
        memdb[("Memory DB<br/>SQLite or PostgreSQL")]
        dry[("Dry-run filings")]
    end

    subgraph LLM["Models"]
        orouter["OpenRouter<br/>gpt-4.1-mini default, bge-m3,<br/>gpt-oss-safeguard-20b, judge"]
        local["Local LLM<br/>Ollama, LM Studio, llama.cpp"]
    end

    user --> chat
    chat --> guards --> consist --> rgraph
    guards -. flagged .-> scrub
    chat --> qa
    rgraph --> ckpt
    rgraph --> toolkit
    qa --> toolkit
    rgraph --> mem
    toolkit --> eng & cr & kb & portal
    cr --> dr
    eng --> rules
    cr --> files
    kb --> idx
    kb --> rules
    portal --> dry
    mem --> memdb
    contracts -.- toolkit
    rgraph -. "reads, plans, writes" .-> orouter
    rgraph -.-> local
    kb -. "embeddings, optional" .-> orouter

    classDef m2 fill:#ede9fe,stroke:#5b21b6,color:#1b2430
    classDef m3 fill:#ecfdf5,stroke:#0f766e,color:#1b2430
    classDef m4 fill:#eff6ff,stroke:#1d4ed8,color:#1b2430
    classDef store fill:#fff7ed,stroke:#c2410c,color:#1b2430
    class toolkit,eng,cr,kb,portal,dr,mem,contracts m2
    class rgraph,qa,ckpt m3
    class chat,ui1,guards,consist,scrub m4
    class files,idx,rules,memdb,dry store
```

**Reading it:** the user only talks to the chat. The chat runs the security checks, then hands the case to the review
graph. The graph's agents reach knowledge, documents, calculations and the filing tool only through Member 2's toolkit,
and only the tools each agent is allowed. Models are used for reading documents, planning and writing, never for
figures.

| Layer | Owner | What it does |
|---|---|---|
| Chat UI | Member 4 | Chainlit chat (UI2, default): uploads, sample cases, verdict table, questions, approve or decline |
| Security | Member 4 | Input guards (rules, then a safeguard model), documents must agree, flagged text scrubbed |
| Orchestration | Member 3 | LangGraph review graph: supervisor, six specialists, critic loop, `ask_user` and approval pauses; chat answerer with a stream guard |
| Knowledge, memory and tools | Member 2 | Toolkit (per-agent allow-list), five MCP servers (settlement-engine :8101, case-records :8102, policy-kb :8103, insurer-portal :8104, document-reader :8105), memory with consent, shared contracts |
| Stores | Member 2 | Case store (`var/` or MinIO + PostgreSQL), clause index (file or pgvector), wordings and rule files, memory DB, dry-run filings |
| Evaluation and golden dataset | Member 1 | 150-case dataset (Golden Development, Golden Evaluation, Red Team) with validated gold files; one-command harness for E1–E4, calibrated LLM judge, monitoring |
| Models | all | OpenRouter (`gpt-4.1-mini` by default, `bge-m3` embeddings, safeguard model, judge) or a local LLM; never used for figures |

### Multi-agent architecture
![ClaimClear architecture: agents and orchestration](ClaimClear/additional_resources/shared/diagrams/architecture_agents_orchestration.png)

### Chat UI (UI2, Chainlit): one review, start to finish

Screenshots 1–5: the live demo on 1 December 2026, sample case SET-01 (a gall-bladder surgery with a disputable
proportionate deduction). The security check is a red-team case from Member 4's tests.

| 1. Start: upload documents or run a sample | 2. Agents at work: every step of the review graph |
|:---:|:---:|
| <img src="ClaimClear/additional_resources/shared/screenshots/ui2_1_welcome.jpg" width="400" alt="Welcome screen with sample cases"> | <img src="ClaimClear/additional_resources/shared/screenshots/ui2_2_agents_at_work.jpg" width="400" alt="Agents at work: supervisor, document reader, policy analyst, settlement auditor, critic, explainer, grievance agent"> |
| **3. What I found: insurer vs policy, row by row** | **4. Row by row: the calculation and the clause** |
| <img src="ClaimClear/additional_resources/shared/screenshots/ui2_3_what_i_found.jpg" width="400" alt="Verdict table: insurer paid, policy allows, may be disputable"> | <img src="ClaimClear/additional_resources/shared/screenshots/ui2_4_row_by_row.jpg" width="400" alt="Each deduction with its amounts, verdict and policy clause"> |
| **5. Grievance draft: nothing is sent without approval** | **Security check: an instruction hidden in a document** |
| <img src="ClaimClear/additional_resources/shared/screenshots/ui2_5_grievance_approval.jpg" width="400" alt="Grievance draft with Approve and file, Don't file, Decide later"> | <img src="ClaimClear/additional_resources/shared/screenshots/ui2_6_security_check.jpg" width="400" alt="Security issue found: text instructing software removed"> |

<details>
<summary><b>Earlier UI (UI1) walkthrough</b> (opens with <code>python start.py --ui1</code>)</summary>

| Start | Audit and result |
|:---:|:---:|
| <img src="ClaimClear/additional_resources/member3_orchestration/screenshots/1_start.png" width="400" alt="UI1 start"> | <img src="ClaimClear/additional_resources/member3_orchestration/screenshots/2_audit.png" width="400" alt="UI1 audit"> |
| **Streamed, grounded chat** | **An unsupported amount is withdrawn** |
| <img src="ClaimClear/additional_resources/member3_orchestration/screenshots/3_chat.png" width="400" alt="UI1 chat"> | <img src="ClaimClear/additional_resources/member3_orchestration/screenshots/4_retracted.png" width="400" alt="UI1 withdrawn answer"> |
| **Uploading documents** | **Choosing the model** |
| <img src="ClaimClear/additional_resources/member3_orchestration/screenshots/5_upload.png" width="400" alt="UI1 upload"> | <img src="ClaimClear/additional_resources/member3_orchestration/screenshots/8_settings_ok.png" width="400" alt="UI1 model settings"> |

</details>

<p align="right"><a href="#top">Back to top ↑</a></p>

---

<a id="a7"></a>

## 5. Usage

1. **Start ClaimClear** (`start.bat`, `sh start.sh`, or `python3 start.py`). The browser opens on the chat page (port `8001` on non-root Linux).
2. **Add your documents**: attach your hospital bill, insurer's settlement letter, and policy schedule with the paperclip button (or click a sample case). Uploading a policy wording PDF is optional — if none is provided, ClaimClear defaults to **Go Digit General Insurance Limited — Arogya Sanjeevani Policy (`GODHLIP24179V022324`)**.
3. **Watch the agents work** in the **Agents at work** block — each agent step shows *what this agent does*, *how it works*, and its *task result*. You then get:
   - A clear **settlement comparison** (insurer paid vs. what you should get paid per policy),
   - A **row-by-row comparison of your uploaded bill** showing when deductions apply and the exact calculation methods/formulas used,
   - Plain-language explanations of **proportionate deduction**, **sub-limit**, and **co-pay** whenever applied, plus any question the engine needs answered.
4. **Review the grievance** (only when something may be disputable): edit it, approve it or decline it. Nothing is filed without your approval.
5. **Ask anything** about your records, the settlement or the policy ("Why was R3 deducted?", "Is cataract surgery covered?"). Answers stream in, and every rupee amount is checked as it streams.
6. **Close the page** when you are done: the web UI and the servers stop, and your uploaded documents and chats are deleted (use `--keep-data` to keep them; the sample cases are synthetic).

Results on the 42 development cases (1 December, scored by code): 41/42 overall verdicts right, 90/93 row verdicts, 31/31 payable and 40/40 disputable amounts, and no correct deduction called wrong (the first run, on 13 November, got 20/42); the multi-agent graph agrees with the fixed workflow on every case. Every document is listed in [ClaimClear/additional_resources/info.md](ClaimClear/additional_resources/info.md).

<p align="right"><a href="#top">Back to top ↑</a></p>

---

<a id="a6"></a>

## 6. Design documents

| Document | What it covers |
|---|---|
| [Code walkthrough](ClaimClear/additional_resources/shared/code_walkthrough.md) | File-by-file architecture review and numbered step-by-step trace of `SET-02` and `SET-01` |
| [Memory policy](ClaimClear/additional_resources/member2_knowledge_memory_tools/memory_policy.md) | Consent-gated storage rules, retention/expiry windows, and PII exclusions |
| [Threat model](ClaimClear/additional_resources/member4_ui_security_deployment/threat_model.md) | Security deliverable: assets, attackers, lethal trifecta, threats with defences and tests, security eval (E2) |
| [Chat UI options](ClaimClear/additional_resources/member4_ui_security_deployment/ui_options.md) | Why the chat UI is built on Chainlit, and the options compared |
| [Evaluation framework](ClaimClear/additional_resources/member1_evaluation_golden_dataset/evaluation_docs/evaluation_thought_process.md) | How ClaimClear is evaluated and why: experiments E1–E4, metrics, judge, datasets ([guide (PDF)](ClaimClear/additional_resources/member1_evaluation_golden_dataset/evaluation_docs/ClaimClear_Evaluation_Guide.pdf)) |
| [Pre-evaluation handover](ClaimClear/additional_resources/member1_evaluation_golden_dataset/PRE_EVALUATION.md) | Each member's switches for E1–E4 and a minimal doc per experiment |
| [Experiment creation guide](ClaimClear/CC_Evaluation/Experiment_creation_guide.md) | How to define and run an experiment with the one-command harness |
| [Red-team plan](ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/red_team_plan.md) | Attack categories and clean controls behind the Red Team cases |

<p align="right"><a href="#top">Back to top ↑</a></p>

---

<a id="a8"></a>

## 7. Evidences

Each member: a short table here, the full detail in their own folder. To add or update yours, use the
[evidence prompt](ClaimClear/additional_resources/member4_ui_security_deployment/evidence_prompt.md).

### Team Member 1: Ankita Sahoo

Evaluation and the golden dataset. Checklist: [TM1_Checklist.md](ClaimClear/additional_resources/member1_evaluation_golden_dataset/TM1_Checklist.md).

| Area | Item | Evidence |
|---|---|---|
| **Golden dataset** | Complete_Dataset: 42 development, 70 evaluation and 39 red-team cases with gold files; final split used in the evaluation: 150 cases (42 Golden Development, 70 Golden Evaluation, 38 Red Team; 2 additional reserves not used) | [Complete_Dataset](ClaimClear/Complete_Dataset/info.md), [dataset summary (PDF)](ClaimClear/Complete_Dataset/ClaimClear_Dataset.pdf), [consolidation report](ClaimClear/Complete_Dataset/Dataset_Consolidation_Report.md), [gold file validation](ClaimClear/Complete_Dataset/Gold_File_Validation.md), [change log](ClaimClear/Complete_Dataset/Case_Change_Log.md) |
| **Evaluation** | Evaluation framework and its reasoning | [thought process](ClaimClear/additional_resources/member1_evaluation_golden_dataset/evaluation_docs/evaluation_thought_process.md), [guide (PDF)](ClaimClear/additional_resources/member1_evaluation_golden_dataset/evaluation_docs/ClaimClear_Evaluation_Guide.pdf), [cheat-sheet (PDF)](ClaimClear/additional_resources/member1_evaluation_golden_dataset/evaluation_docs/ClaimClear_Evaluation_Cheatsheet.pdf) |
| | Final evaluation: E1–E4 on the 70 Golden Evaluation cases, a 46-case repeat, and the Red Team (E2) | [evaluation report](ClaimClear/CC_Evaluation/Evaluation_Report.md) ([PDF](ClaimClear/CC_Evaluation/Evaluation_Report.pdf)), [experiment log](ClaimClear/CC_Evaluation/Experiment_Log.md) ([PDF](ClaimClear/CC_Evaluation/Experiment_Log.pdf)), [E1](ClaimClear/CC_Evaluation/E1/expt_info.md) · [E2](ClaimClear/CC_Evaluation/E2/expt_info.md) · [E3](ClaimClear/CC_Evaluation/E3/expt_info.md) · [E4](ClaimClear/CC_Evaluation/E4/expt_info.md) |
| | One-command harness, judge calibration (Cohen's κ = 0.72, 83% agreement) and monitoring | [CC_Evaluation](ClaimClear/CC_Evaluation/info.md), [harness](ClaimClear/CC_Evaluation/harness/harness.md), [experiments.toml](ClaimClear/CC_Evaluation/experiments.toml), [judge calibration](ClaimClear/CC_Evaluation/judge_calibration/judge_calibration.md), [monitoring](ClaimClear/CC_Evaluation/monitoring/monitoring.md) |
| | GPT-6 Luna on all 70 evaluation cases (first run and revised run); experiment guide | [GPT-6 Luna](ClaimClear/CC_Evaluation/GPT-6-Luna/GPT-6-Luna.md), [experiment guide](ClaimClear/CC_Evaluation/Experiment_creation_guide.md) |
| **Golden dataset docs** (additional resources) | Red-team plan, red-team replacement rationale and the evaluation set expansion | [golden_dataset_docs](ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/), [red-team plan](ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/red_team_plan.md), [replacement rationale](ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/red_team_replacement_rationale.md), [evaluation expansion](ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/evaluation_expansion.md) |
| | Track record of the dataset updates: reference sheets v1–v3, red-team test cases, 17 new evaluation cases | [Reference v1](ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/Reference_v1.xlsx), [Reference v2](ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/Reference_v2.xlsx), [Reference v3](ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/Reference_v3.xlsx), [red-team test cases](ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/CC_Red_Team_Test_Cases.xlsx), [17 new evaluation cases](ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/ClaimClear_New_17_Evaluation_Cases.xlsx) |
| **Pre-evaluation** (additional resources) | Pre-evaluation plan: each member's switches and what to hand over for E1–E4 | [pre-evaluation](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/), [PRE_EVALUATION.md](ClaimClear/additional_resources/member1_evaluation_golden_dataset/PRE_EVALUATION.md) |
| | Handover docs per experiment: E1 architecture (C0 / C1 / C2), E2 security on/off, E3 playbook, E4 Signature 1 and Signature 2, orchestration and servers brief | [E1](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E1_architecture_C0_C1_C2.md), [E2](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/2026-11-24_E2_security_on_off.md), [E3](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E3_playbook_TM4.md), [E4 Signature 1](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E4_signature1_ablation.md), [E4 Signature 2](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E4_signature2_TM4.md), [brief (PDF)](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/Orchestration_and_Servers_Evaluation_Brief.pdf) |
| | Handover code for E1: harness, run script, the fixed-workflow and single-agent architectures, tests | [handover_code](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_code/), [e1_harness.py](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_code/E1/e1_harness.py), [e1_run.py](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_code/E1/e1_run.py), [architectures](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_code/E1/e1_architectures/), [tests](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_code/E1/tests/) |
| **Project research** (additional resources) | Base LLM shortlist and evaluation proposal | [project_research](ClaimClear/additional_resources/member1_evaluation_golden_dataset/project_research/), [shortlist](ClaimClear/additional_resources/member1_evaluation_golden_dataset/project_research/Base_LLM_Shortlist_and_Evaluation_Proposal.md) |
| | Domain-specific LLM review and model selection | [model review](ClaimClear/additional_resources/member1_evaluation_golden_dataset/project_research/ClaimClear_Domain_Specific_LLM_Review_and_Model_Selection.md) |
| **Problem statement** | Problem statement (midsem), supporting case studies (five consumer disputes over settlement deductions) and conversations with an insurance agent and policyholders | [problem statement (PDF)](ClaimClear/Problem_Description/Midsem_Problem_Statement_Team5.pdf), [case studies](ClaimClear/Problem_Description/Supporting_Case_Studies.md) ([PDF](ClaimClear/Problem_Description/Supporting_Case_Studies.pdf)), [conversations](ClaimClear/Problem_Description/Insurance_Domain_Conversations.md) |
| **Team coordination** | Meeting log: twice-weekly Google Meet meetings, set up as team lead | [meeting log](ClaimClear/Submission_Files/Meeting_Log.md) ([PDF](ClaimClear/Submission_Files/Meeting_Log.pdf)) |
| **Submission files** | Project contribution log and copies of the evaluation report and experiment log | [Submission_Files](ClaimClear/Submission_Files/), [contribution log](ClaimClear/Submission_Files/Contribution_Log.md) |

Folders: [`ClaimClear/Complete_Dataset`](ClaimClear/Complete_Dataset/info.md) (the dataset) and [`ClaimClear/CC_Evaluation`](ClaimClear/CC_Evaluation/info.md) (E1–E4, harness, judge calibration, monitoring, results, GPT-6 Luna).

![E1–E4 at a glance](ClaimClear/CC_Evaluation/E1_E4_summary.png)

### Team Member 2: Deepshikha Yadav

Knowledge, memory and tools. Every item with metrics and test logs:
[evidences.md](ClaimClear/additional_resources/member2_knowledge_memory_tools/evidences.md) · overview:
[overview.md](ClaimClear/additional_resources/member2_knowledge_memory_tools/overview.md) · work log:
[contribution log](ClaimClear/Submission_Files/Contribution_Log.md#team-member-2-deepshikha-yadav-knowledge-memory-and-tools).

| Area | Item | Evidence |
|---|---|---|
| **Tools** | Five MCP servers + contracts (`settlement` `357`, `policy-kb` `113`, `doc-reader` `69`, `case-records` `31`, `portal` `13`, `contracts` `22` passed) | [evidences.md](ClaimClear/additional_resources/member2_knowledge_memory_tools/evidences.md#11-five-mcp-servers--shared-contracts), [test log](ClaimClear/additional_resources/member2_knowledge_memory_tools/evidence/1_1_mcp_servers_tests.txt), [integration](ClaimClear/additional_resources/member2_knowledge_memory_tools/servers_integration.md) |
| | Toolkit with per-agent allow-list (`50 passed` live MCP tests) | [toolkit.md](ClaimClear/additional_resources/member2_knowledge_memory_tools/toolkit.md), [agents.py](ClaimClear/agents/toolkit/claimclear_tools/agents.py) |
| | Settlement engine (`52` methods, `Decimal` math) + UI bill comparison | [settlement_engine.md](ClaimClear/additional_resources/member2_knowledge_memory_tools/settlement_engine.md), [findings.py](ClaimClear/ui_chainlit/findings.py), [📸 bill comparison](ClaimClear/additional_resources/shared/screenshots/ui2_4_row_by_row.jpg) |
| | Document reader (PyMuPDF + OCR, `6` hidden-text rules) & case records | [document_reader.md](ClaimClear/additional_resources/member2_knowledge_memory_tools/document_reader.md), [case_records.md](ClaimClear/additional_resources/member2_knowledge_memory_tools/case_records.md) |
| **Knowledge** | Hybrid KB + `n=35` retrieval & RAGAS benchmarks (`bge-small`: `0.933` Recall@5, `0.814` MRR, `0.999` faithfulness) | [policy_kb.md](ClaimClear/additional_resources/member2_knowledge_memory_tools/policy_kb.md), [ragas_eval.py](ClaimClear/development/dev_eval/retrieval/ragas_eval.py), [benchmarks](ClaimClear/additional_resources/member2_knowledge_memory_tools/testing_guide.md#9-model-retrieval-ocr--ragas-benchmark-comparison-all-35-queries) |
| **Memory** | Consent-gated + scrubbed episodic memory (`72 passed, 42 skipped`), `memory-policy-v2`, on/off eval (`19/20` verdicts, `0.00` MAE) | [memory tests](ClaimClear/additional_resources/member2_knowledge_memory_tools/evidence/3_1_memory_tests.txt), [memory policy](ClaimClear/additional_resources/member2_knowledge_memory_tools/memory_policy.md), [on/off eval](ClaimClear/additional_resources/member2_knowledge_memory_tools/evaluation_memory_on_off.md) |
| **Evals & CI** | C0 dev eval (`41/42`), E4 Signature 1 (`40/42` ON vs `20–24/42` OFF), Golden Eval extraction fixes (`16→30/70`, `103` tests), CI/Docker `opentelemetry-sdk<1.46` fix | [E4 Signature 1](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E4_signature1_ablation.md), [fix tests](ClaimClear/additional_resources/member2_knowledge_memory_tools/evidence/4_1_extraction_auditor_tests.txt), [member2.yml](.github/workflows/member2.yml), [code walkthrough](ClaimClear/additional_resources/shared/code_walkthrough.md) |

### Team Member 3: Shashwat Kashyap

Orchestration. Overview: [orchestration.md](ClaimClear/additional_resources/member3_orchestration/orchestration.md) · architecture: [architecture.md](ClaimClear/additional_resources/member3_orchestration/architecture.md).

| Area | Item | Evidence |
|---|---|---|
| **Orchestration** | LangGraph review graph: supervisor, six specialists, critic loop | [graph.py](ClaimClear/agents/orchestration/claimclear_graph/graph.py), [agents](ClaimClear/agents/orchestration/claimclear_graph/agents/), [router.py](ClaimClear/agents/orchestration/claimclear_graph/router.py) |
| | Two pauses: ask the user a question, approval before filing | [the two pauses](ClaimClear/additional_resources/member3_orchestration/orchestration.md#the-two-pauses), [📸 audit](ClaimClear/additional_resources/member3_orchestration/screenshots/2_audit.png) |
| | Checked extraction for the document reader; chat answerer | [checked_extraction.py](ClaimClear/agents/orchestration/claimclear_graph/checked_extraction.py), [chat.py](ClaimClear/agents/orchestration/claimclear_graph/chat.py), [📸 chat](ClaimClear/additional_resources/member3_orchestration/screenshots/3_chat.png) |
| **Tests** | A test suite per specialist agent, plus edge cases | [tests](ClaimClear/agents/orchestration/tests/), [testing.md](ClaimClear/additional_resources/member3_orchestration/testing.md) |
| **Evals** | Architecture comparison C0 / C1 / C2 (E1) | [E1 doc](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E1_architecture_C0_C1_C2.md), [E1 code](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_code/E1/e1_run.py), [brief (PDF)](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/Orchestration_and_Servers_Evaluation_Brief.pdf) |

### Team Member 4: Mithun Dhali

UI, security, deployment and evals. Every item with its details and screenshots:
[evidences.md](ClaimClear/additional_resources/member4_ui_security_deployment/evidences.md) · work log:
[contribution log](ClaimClear/Submission_Files/Contribution_Log.md#team-member-4-mithun-dhali-control-security-and-deployment).

| Area | Item | Evidence |
|---|---|---|
| **UI** | Chainlit chat on FastAPI, streaming | [local](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/1_ui_welcome_local.jpg), [Space](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/1_ui_welcome_huggingface.jpg) |
| | Why FastAPI + Chainlit | [ui_options.md](ClaimClear/additional_resources/member4_ui_security_deployment/ui_options.md) |
| **Security** | Guardrails: attacks flagged 1/30 off → 21/29 on, 0/9 false blocks | [demo GIF](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/2_1_security_demo_RT-A01.gif), [E2](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/2026-11-24_E2_security_on_off.md), [45 tests](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/2_1_guardrail_tests.txt) |
| | Threat model | [threat_model.md](ClaimClear/additional_resources/member4_ui_security_deployment/threat_model.md) |
| | Approval gate (SHA-256 + HMAC) | [draft](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/2_3_approval_gate_grievance_draft_local.jpg), [filed](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/2_3_approval_gate_filed_after_approve_local.jpg), [17 tests](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/2_3_approval_gate_tests.txt) |
| | Hooks (permission, audit log) | [3 tests](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/2_4_hooks_tests.txt) |
| **Deployment** | Docker Compose (one image, built and started in CI) | [Dockerfile](ClaimClear/Dockerfile), [CI docker job](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/3_2_ci_green_with_eval_gate_github.jpg) |
| | CI with the eval gate (fails below 38/42) | [green](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/3_2_ci_green_with_eval_gate_github.jpg), [failed run explained](ClaimClear/additional_resources/member4_ui_security_deployment/evidences.md#32-ci-with-the-evaluation-gate) |
| | Tracing (chat log + LangSmith) | [trace excerpt](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/3_3_trace_RT-A01_local.txt) |
| | Grafana dashboard + error-rate alert | [dashboard](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/3_4_grafana_dashboard_huggingface.jpg), [alert](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/3_5_alert_rule_prometheus_huggingface.jpg) |
| **Evals** | UI judge eval (the chat's real path) + gate C in CI | [ui_judge_eval.py](ClaimClear/ui_chainlit/ui_judge_eval.py), [gate C runs](ClaimClear/additional_resources/member4_ui_security_deployment/evidence/4_1_ui_eval_gate_c_runs_github.jpg), [analysis](ClaimClear/additional_resources/member4_ui_security_deployment/2026-11-22_ui_eval_analysis.md) |
| | LLM as a judge, Cohen's kappa | [judge_kappa.py](ClaimClear/ui_chainlit/judge_kappa.py) |
| | Security on/off (E2), Signature 2 ablation (E4) | [E2](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/2026-11-24_E2_security_on_off.md), [E4](ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E4_signature2_TM4.md) |

<p align="right"><a href="#top">Back to top ↑</a></p>

---

<a id="end"></a>
