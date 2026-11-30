# ClaimClear_GenAI
<a id="top"></a>

### ClaimClear: By-Team5
#### Empowering Policyholders
### <i>A post-settlement assistant for health-insurance policyholders </i>

<br> 

<img width="155" height="145" alt="image" src="https://github.com/user-attachments/assets/d41090c8-6e3d-4ba6-9d6f-91cad10438ef" />

<br>

## To start the ClaimClear application with one command, please click here:
<li> <a href="#a3"> LAUNCH CLAIMCLEAR APPLICATION </a></li>


<br>

<details open>

  <summary style="color: red;">Table of Contents</summary>
<li> <a href="#a1">Introduction</a></li>
<li> <a href="#a2"> Prerequisites and Techstack</a></li>
<li> <a href="#a3"> RUN THE APPLICATION </a></li>
<li> <a href="#a4"> Steps for recreating </a></li>
<li>  <a href="#a5">Screenshots</a></li>
<li>  <a href="#a4">Usage</a></li>
<li>  <a href="#a6">Design documents</a></li>
<a href="#end"><u><i>Skip to END...</i></u></a>
</details>
</br>
<br>

## Note: The README is currently quite verbose. We will make it more concise and update the details upon project completion. Moreover, outdated details like new files and repo structure can be added only, post completion.

<br>

<a id="a1"></a>

## Introduction :-

<br>

### About ClaimClear:

##### Domain-> Health Insurance
##### Who uses it-> Policyholder


<br>

##### * ClaimClear is a post-settlement assistant.
##### * It is mainly designed for health-insurance policyholders who may or maynot understand insurance domain terms.
##### * In critical situations of health policyholders or their relatives may not be able to cross verify the settlement or what other documents or bills are needed from their end.
##### * Moreover, policyholders usually maynot have the time and patience to go through a long document or pdf, of say 40 pages, while trying to figure out due to which points or situations are these deductions applicable or not.

<br>

## Note: The README is currently quite verbose. We will make it more concise and update the details upon project completion. Moreover, outdated details like new files and repo structure can be added only, post completion. ALL POINTS, SENTENCES, RESOURCES, SHOULD BE VERIFIED AGAIN AND CONCISED, POST COMPLETION.

<br>

You upload the hospital bill, the insurer's settlement letter and the policy. ClaimClear checks every deduction against the policy wording, explains the result in plain language with the clause behind each line, and only when something may be disputable, and only after you approve the exact text, drafts and files a grievance.

> **The rule behind every line:** the model proposes, code decides. No LLM computes or checks a rupee figure; document text is data, never instructions; every tool is reached through a `case_id`; a person approves anything that changes the outside world.

<br>

### Repo Structure:

<br>

```
ClaimClear_GenAI/
├── README.md                       this page
└── ClaimClear/                     the application
    ├── start.bat / start.sh / start.py   one command: install, start the servers, open the chat (UI2)
    ├── start_llm.bat / .sh / .py         start a local LLM and choose its model
    ├── ui_chainlit/                      Chainlit web UI (welcome checklist, bill row-by-row comparison, agent steps)
    ├── agents/
    │   ├── orchestration/          the LangGraph multi-agent system (supervisor, six specialists, critic loop, approval gate, web UI)
    │   └── toolkit/                one client for every MCP server
    ├── servers/                    the five MCP servers (ports 8101-8105)
    │   ├── settlement_engine/      every rupee: expected settlement, 52 calculation methods, matcher, integrity checks
    │   ├── case_records/           a case's documents, policy schedule, claim history
    │   ├── policy_kb/              clause search: BM25 + vectors + RRF, reranker, clause IDs, rule maps
    │   ├── insurer_portal/         file_grievance (gated write) and grievance_status, dry-run backend
    │   └── document_reader/        PDF/JPG/PNG to text with spans, Tesseract OCR, hidden-text channels
    ├── contracts/                  shared state, hand-offs, tool schemas
    ├── memory/                     long-term and episodic memory (with consent)
    ├── security/                   input guards, consistency checks, streaming figure check
    ├── tests/                      smoke tests (run_smoke.py) and CI eval gate
    ├── development/dev_data/                   42 dev cases with answers, the Arogya Sanjeevani wording, policy rules
    ├── development/dev_eval/                   dev cases (fixed workflow), the same cases through the graph, memory on/off, retrieval
    ├── scripts/ and deploy/        helper scripts; PostgreSQL + pgvector + MinIO for production backends
    ├── Complete_Dataset/           golden development & evaluation dataset (info.txt)
    └── additional_resources/       all documentation: setup/, member1_evaluation_golden_dataset/, member2_knowledge_memory_tools/, member3_orchestration/, member4_ui_security_deployment/, shared/
```

<br>
<a href="#top">Back to top</a>

---

<a id="a2"></a>

## Prerequisites and Techstack :-

### Prerequisites

* **Python**: any Python 3.8 or newer starts the launcher. The libraries ClaimClear depends on are published for Python 3.12 to 3.14, so the launcher builds the environments with one of those (yours if it fits, otherwise another it finds, otherwise a private copy of Python 3.13 downloaded into the project's `.python` folder; nothing is installed system-wide).
* **Tesseract OCR** (optional but recommended): reads scans and photos. `winget install UB-Mannheim.TesseractOCR` (Windows), `brew install tesseract` (macOS), `sudo apt-get install tesseract-ocr tesseract-ocr-eng` (Linux). Without it a scanned page is reported unreadable and the graph asks for a better copy instead of guessing. The launcher tries to install it.
* **A model (optional)**: a local LLM (Ollama, LM Studio or a llama.cpp server) or an **OpenRouter** API key. With no model, answers come from your records, the audit and the policy, but not free-form questions.
* **Docker (optional)**: only for the production backends (PostgreSQL + pgvector + MinIO); the default needs none.

### Techstack

| Layer | Technology |
|---|---|
| Orchestration | LangGraph (StateGraph, interrupts, checkpoints in memory / SQLite / PostgreSQL), LangChain MCP adapters |
| Tools | Five MCP servers (Model Context Protocol): settlement engine, case records, policy knowledge base, insurer portal, document reader |
| Money | Python `Decimal` arithmetic in the settlement engine; no LLM computes a figure |
| Retrieval | BM25 + dense vectors (bge-m3 or an offline hashing embedder) fused with Reciprocal Rank Fusion; pgvector in production |
| Documents | PyMuPDF, Tesseract OCR |
| Memory | Long-term and episodic memory (SQLite or PostgreSQL), consent-gated, scrubbed summaries |
| Storage | SQLite by default; PostgreSQL + pgvector + MinIO optional |
| Models | OpenRouter (default `openai/gpt-4.1-mini`) or any local LLM (Ollama / LM Studio / llama.cpp) |
| Web UI | **Chainlit** chat UI (selected: [why](ClaimClear/additional_resources/member4_ui_security_deployment/ui_options.md)): uploads, streaming answers, review steps; **the default** (`start.py` opens it; Docker serves it on port 80). The original Starlette single-page app (UI1) opens only with `start.py --ui1` |
| Safety | Critic with figure checks, streaming guard, human approval gate (SHA-256 + HMAC), per-agent tool permissions; input guardrails on every upload and chat message (keyword rules + `gpt-oss-safeguard-20b`, flagged text removed, documents must agree; `CLAIMCLEAR_DEFENCES=on|off`) ([threat model](ClaimClear/additional_resources/member4_ui_security_deployment/threat_model.md)) |
| Tests | pytest, hypothesis, record/replay of real tool outputs; smoke tests in one command (`tests/run_smoke.py`), run by GitHub Actions CI on every push |
| Evals | [UI judge evals](ClaimClear/ui_chainlit/ui_judge_eval.py): cases through the chat's path, graded by an LLM judge + fixed checks; [security eval](ClaimClear/additional_resources/member4_ui_security_deployment/threat_model.md#security-eval-e2) (E2) on 30 attacks + 10 clean cases |
| Tracing | LangSmith: traces of every chat and review, and each eval run as an experiment; `eval_history.csv` in git |
| Deployment | Docker (non-root image, `docker compose up --build`); GitHub Actions CI on every push (tests, Docker build, eval gate) plus a judge eval at most every 2 hours; live on a [Hugging Face Space](https://mithuntnt-iitb-genai-team5.hf.space) with [Grafana](https://mithuntnt-iitb-genai-team5.hf.space/grafana/) and [Prometheus](https://mithuntnt-iitb-genai-team5.hf.space/prometheus/) (one alert: error rate) |

<br>
<a href="#top">Back to top</a>

---

<a id="a3"></a>

## RUN THE CLAIM CLEAR APPLICATION:-

## To LAUNCH OR RUN the ClaimClear application with one command, please follow this:

<p> NOTE-> TO BE ADDED POST DEPLOYMENT </p>


<br>
<a href="#top">Back to top</a>

<a id="a4"></a>
### Steps for repcreating ClaimClear :-

1. **Clone the repository and open the application folder**

```bash
git clone https://github.com/ankitacoder3/ClaimClear_GenAI.git
cd ClaimClear_GenAI
cd ClaimClear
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

<br>
<a href="#top">Back to top</a>

---

<a id="a5"></a>

## Architecture & Screenshots :-

### Multi-Agent Architecture
![ClaimClear architecture: agents and orchestration](ClaimClear/additional_resources/shared/diagrams/architecture_agents_orchestration.png)

### Chainlit Chat UI (UI2) & Agent Review

| Chainlit UI: Audit & row verdicts | Chainlit UI: Security check & policy terms |
|---|---|
| ![Chainlit audit result](ClaimClear/additional_resources/member1_evaluation_golden_dataset/handover_minimal_doc/img/tm4_review_result.jpg) | ![Chainlit security notice](ClaimClear/additional_resources/member1_evaluation_golden_dataset/handover_minimal_doc/img/tm4_security_notice.jpg) |

### Earlier UI (UI1) Walkthrough

| Start | Audit and result |
|---|---|
| ![Start](ClaimClear/additional_resources/member3_orchestration/screenshots/1_start.png) | ![The agents' audit](ClaimClear/additional_resources/member3_orchestration/screenshots/2_audit.png) |

| Streamed, grounded chat | An unsupported amount is withdrawn |
|---|---|
| ![Chat](ClaimClear/additional_resources/member3_orchestration/screenshots/3_chat.png) | ![Withdrawn answer](ClaimClear/additional_resources/member3_orchestration/screenshots/4_retracted.png) |

| Uploading documents | Choosing the model |
|---|---|
| ![Upload](ClaimClear/additional_resources/member3_orchestration/screenshots/5_upload.png) | ![Model settings](ClaimClear/additional_resources/member3_orchestration/screenshots/8_settings_ok.png) |

<br>
<a href="#top">Back to top</a>

---

<a id="a4"></a>

## Usage :-

1. **Start ClaimClear** (`start.bat`, `sh start.sh`, or `python3 start.py`). The browser opens on the chat page (port `8001` on non-root Linux).
2. **Add your documents**: attach your hospital bill, insurer's settlement letter, and policy schedule with the paperclip button (or click a sample case). Uploading a policy wording PDF is optional — if none is provided, ClaimClear defaults to **Go Digit General Insurance Limited — Arogya Sanjeevani Policy (`GODHLIP24179V022324`)**.
3. **Watch the agents work** in the **Agents at work** block — each agent step shows *what this agent does*, *how it works*, and its *task result*. You then get:
   - A clear **settlement comparison** (insurer paid vs. what you should get paid per policy),
   - A **row-by-row comparison of your uploaded bill** showing when deductions apply and the exact calculation methods/formulas used,
   - Plain-language explanations of **proportionate deduction**, **sub-limit**, and **co-pay** whenever applied, plus any question the engine needs answered.
4. **Review the grievance** (only when something may be disputable): edit it, approve it or decline it. Nothing is filed without your approval.
5. **Ask anything** about your records, the settlement or the policy ("Why was R3 deducted?", "Is cataract surgery covered?"). Answers stream in, and every rupee amount is checked as it streams.
6. **Close the page** when you are done: the web UI and the servers stop, and your uploaded documents and chats are deleted (use `--keep-data` to keep them; the sample cases are synthetic).

Results on the 42 development cases: 40/42 overall verdicts right, 89/94 row verdicts, 28/31 payable and 37/40 disputable amounts; the multi-agent graph agrees with the fixed workflow on every case. Every document is listed in [ClaimClear/additional_resources/info.md](ClaimClear/additional_resources/info.md).

<br>
<a href="#top">Back to top</a>

---

<a id="a6"></a>

## Design documents :-

| Document | What it covers |
|---|---|
| [Threat model](ClaimClear/additional_resources/member4_ui_security_deployment/threat_model.md) | Security deliverable: assets, attackers, lethal trifecta, threats with defences and tests, security eval (E2) |
| [Chat UI options](ClaimClear/additional_resources/member4_ui_security_deployment/ui_options.md) | Why the chat UI is built on Chainlit, and the options compared |

<br>
<a href="#top">Back to top</a>

---

<a id="end"></a>
