# Team 5 ClaimClear – Contribution Log

## Meeting log

Twice-weekly team meetings and check-ins (week and date of each): [Meeting_Log.md](Meeting_Log.md) ([PDF](Meeting_Log.pdf)).

---

## Project contribution log (course guide: "keep a contribution log from the first day")

One section per team member; each adds their own rows.

### Team Member 1: Ankita Sahoo (evaluation and golden dataset)

Evaluation and the golden dataset. Checklist: [TM1_Checklist.md](../additional_resources/member1_evaluation_golden_dataset/TM1_Checklist.md).

| Area | Item | Evidence |
|---|---|---|
| **Golden dataset** | Complete_Dataset: 42 development, 70 evaluation and 39 red-team cases with gold files; final split used in the evaluation: 150 cases (42 Golden Development, 70 Golden Evaluation, 38 Red Team; 2 additional reserves not used) | [Complete_Dataset](../Complete_Dataset/info.md), [dataset summary (PDF)](../Complete_Dataset/ClaimClear_Dataset.pdf), [consolidation report](../Complete_Dataset/Dataset_Consolidation_Report.md), [gold file validation](../Complete_Dataset/Gold_File_Validation.md), [change log](../Complete_Dataset/Case_Change_Log.md) |
| | Red-team plan, evaluation set expansion, reference sheets | [red-team plan](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/red_team_plan.md), [replacement rationale](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/red_team_replacement_rationale.md), [expansion](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/evaluation_expansion.md), [Reference v3](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/Reference_v3.xlsx) |
| **Evaluation** | Evaluation framework and its reasoning | [thought process](../additional_resources/member1_evaluation_golden_dataset/evaluation_docs/evaluation_thought_process.md), [guide (PDF)](../additional_resources/member1_evaluation_golden_dataset/evaluation_docs/ClaimClear_Evaluation_Guide.pdf), [cheat-sheet (PDF)](../additional_resources/member1_evaluation_golden_dataset/evaluation_docs/ClaimClear_Evaluation_Cheatsheet.pdf) |
| | Pre-evaluation handover: each member's switches and a minimal doc (E1–E4) | [PRE_EVALUATION.md](../additional_resources/member1_evaluation_golden_dataset/PRE_EVALUATION.md), [handover docs](../additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E1_architecture_C0_C1_C2.md) |
| | Final evaluation: E1–E4 on the 70 Golden Evaluation cases, a 46-case repeat, and the Red Team (E2) | [evaluation report](../CC_Evaluation/Evaluation_Report.md) ([PDF](../CC_Evaluation/Evaluation_Report.pdf)), [experiment log](../CC_Evaluation/Experiment_Log.md) ([PDF](../CC_Evaluation/Experiment_Log.pdf)), [E1](../CC_Evaluation/E1/expt_info.md) · [E2](../CC_Evaluation/E2/expt_info.md) · [E3](../CC_Evaluation/E3/expt_info.md) · [E4](../CC_Evaluation/E4/expt_info.md) |
| | One-command harness, judge calibration (Cohen's κ = 0.72, 83% agreement) and monitoring | [CC_Evaluation](../CC_Evaluation/info.md), [harness](../CC_Evaluation/harness/harness.md), [experiments.toml](../CC_Evaluation/experiments.toml), [judge calibration](../CC_Evaluation/judge_calibration/judge_calibration.md), [monitoring](../CC_Evaluation/monitoring/monitoring.md) |
| | GPT-6 Luna on all 70 evaluation cases (first run and revised run); experiment guide | [GPT-6 Luna](../CC_Evaluation/GPT-6-Luna/GPT-6-Luna.md), [experiment guide](../CC_Evaluation/Experiment_creation_guide.md) |
| **Model choice** | Base LLM shortlist and domain-specific model review | [shortlist](../additional_resources/member1_evaluation_golden_dataset/project_research/Base_LLM_Shortlist_and_Evaluation_Proposal.md), [model review](../additional_resources/member1_evaluation_golden_dataset/project_research/ClaimClear_Domain_Specific_LLM_Review_and_Model_Selection.md) |

Folders: [`ClaimClear/Complete_Dataset`](../Complete_Dataset/info.md) (the dataset) and [`ClaimClear/CC_Evaluation`](../CC_Evaluation/info.md) (E1–E4, harness, judge calibration, monitoring, results, GPT-6 Luna).

### Team Member 2: Deepshikha Yadav (knowledge, memory and tools)

**Full evidence:** [evidences.md](../additional_resources/member2_knowledge_memory_tools/evidences.md)

| Dates | Area | Contribution | Evidence |
|---|---|---|---|
| 14 Nov | Core MCP servers & contracts | Built all 5 MCP servers (`settlement-engine` Decimal math, `case-records`, `policy-kb`, `insurer-portal`, `document-reader`), `contracts/`, `claimclear_tools`, `memory/`, and `dev_data` | [servers/](../servers/), [contracts/](../contracts/), [toolkit/](../agents/toolkit/), [evidences.md](../additional_resources/member2_knowledge_memory_tools/evidences.md#11-five-mcp-servers--shared-contracts) |
| 18 Nov | Memory, extraction & integrity | Added episodic memory (`episodic.py`), `OpenRouter` key setup, LLM extraction format normaliser, document integrity checks (`40/42` dev cases) | [episodic.py](../agents/orchestration/claimclear_graph/episodic.py), [extraction.py](../agents/orchestration/claimclear_graph/extraction.py), [dev_cases.md](../development/dev_eval/dev_cases/results/dev_cases.md) |
| 20 Nov | Policy KB retrieval | Multi-invoice bill reading, Precision@K / MAP@K metrics, reranker evaluation | [policy_kb.md](../additional_resources/member2_knowledge_memory_tools/policy_kb.md), [kb.py](../servers/policy_kb/policy_kb/kb.py) |
| 23 Nov | CI & tests | Moved & wired `member2.yml` CI suites across all 5 MCP servers, memory, contracts, and toolkit | [member2.yml](../../.github/workflows/member2.yml), [1_1_mcp_servers_tests.txt](../additional_resources/member2_knowledge_memory_tools/evidence/1_1_mcp_servers_tests.txt) |
| 25 Nov | E4 Signature 1 | Built and documented Signature 1 ablation (`ON: 40/42` vs `OFF: 20–24/42`, MAE `₹253` vs `₹13k`) | [E4_signature1_ablation.md](../additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E4_signature1_ablation.md), [history.csv](../development/dev_eval/signature1_ablation/results/history.csv) |
| 29 Nov | UI comparison & RAGAS | Row-by-row bill comparison + rule guides in `findings.py`, explainer clarity, `ragas_eval.py`, architecture diagram | [findings.py](../ui_chainlit/findings.py), [ragas_eval.py](../development/dev_eval/retrieval/ragas_eval.py) |
| 30 Nov | Engine rules & case books | Cumulative bonus, modern-treatment sub-limits, conditional items, per-split case books (`41/42` dev cases) | [dev_dataset_case_book.md](../additional_resources/member2_knowledge_memory_tools/dev_dataset_case_book.md), [settlement_engine.md](../additional_resources/member2_knowledge_memory_tools/settlement_engine.md) |
| 1–2 Dec | Dataset & memory policy | IRDAI 2020 worksheets, user-facing privacy & retention policy (`memory-policy-v2`), `Complete_Dataset` loader | [memory_policy.md](../additional_resources/member2_knowledge_memory_tools/memory_policy.md), [complete_dataset.py](../scripts/complete_dataset.py) |
| 4–5 Dec | Hardening, benchmarks & CI fix | Fixed extraction IDs/negative numbers/`qty` units (`Golden_Evaluation` `16→30/70` pass, `0` crashes), pinned `opentelemetry-sdk<1.46` for CI/Docker, ran 35-query RAGAS/OCR/reranker benchmarks, updated `code_walkthrough.md` & `README.md` | [4_1_extraction_auditor_tests.txt](../additional_resources/member2_knowledge_memory_tools/evidence/4_1_extraction_auditor_tests.txt), [testing_guide.md](../additional_resources/member2_knowledge_memory_tools/testing_guide.md), [code_walkthrough.md](../additional_resources/shared/code_walkthrough.md) |

### Team Member 3: Shashwat Kashyap (orchestration)

Orchestration. Overview: [orchestration.md](../additional_resources/member3_orchestration/orchestration.md) · architecture: [architecture.md](../additional_resources/member3_orchestration/architecture.md).

| Area | Item | Evidence |
|---|---|---|
| **Orchestration** | LangGraph review graph: supervisor, six specialists, critic loop | [graph.py](../agents/orchestration/claimclear_graph/graph.py), [agents](../agents/orchestration/claimclear_graph/agents/), [router.py](../agents/orchestration/claimclear_graph/router.py) |
| | Two pauses: ask the user a question, approval before filing | [the two pauses](../additional_resources/member3_orchestration/orchestration.md#the-two-pauses), [📸 audit](../additional_resources/member3_orchestration/screenshots/2_audit.png) |
| | Checked extraction for the document reader; chat answerer | [checked_extraction.py](../agents/orchestration/claimclear_graph/checked_extraction.py), [chat.py](../agents/orchestration/claimclear_graph/chat.py), [📸 chat](../additional_resources/member3_orchestration/screenshots/3_chat.png) |
| **Tests** | A test suite per specialist agent, plus edge cases | [tests](../agents/orchestration/tests/), [testing.md](../additional_resources/member3_orchestration/testing.md) |
| **Evals** | Architecture comparison C0 / C1 / C2 (E1) | [E1 doc](../additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E1_architecture_C0_C1_C2.md), [E1 code](../additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_code/E1/e1_run.py), [brief (PDF)](../additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/Orchestration_and_Servers_Evaluation_Brief.pdf) |

### Team Member 4: Mithun Dhali (control, security and deployment)

| Dates | Area | Contribution | Evidence |
|---|---|---|---|
| 18–21 Nov | Data | Synthetic case generator: recipes → claim documents with answers; the red-team dev test cases and clean cases | [generator](../additional_resources/generate_data/generator/), [red-team cases](../additional_resources/generate_data/data/redteam/) |
| 20 Nov | UI | Chat UI on Chainlit: uploads, streaming answers, each review step, approval buttons | [app.py](../ui_chainlit/app.py), [why Chainlit](../additional_resources/member4_ui_security_deployment/ui_options.md) |
| 21–22 Nov | UI eval | Cases through the chat's real path, graded by an LLM judge + fixed checks; bundles, parallel runs, history, LangSmith; gap analysis (13 mismatches, 8 error classes) | [ui_judge_eval.py](../ui_chainlit/ui_judge_eval.py), [history](../ui_chainlit/eval_history.csv), [analysis](../additional_resources/member4_ui_security_deployment/2026-11-22_ui_eval_analysis.md) |
| 22 Nov | Threat model | One page: assets, attackers, lethal trifecta, each threat with its defence and test | [threat_model.md](../additional_resources/member4_ui_security_deployment/threat_model.md) |
| 24 Nov | Guardrails | Input guards on every upload and chat message (rules + `gpt-oss-safeguard-20b`), only flagged text removed, documents must agree, security notice; 9/9 document and 8/8 chat attacks caught, 0/10 false alarms | [security/](../security/), [guard selection](../additional_resources/member4_ui_security_deployment/2026-11-24_input_guard_selection.md) |
| 24 Nov | Security on/off (E2) | `CLAIMCLEAR_DEFENCES` switch; judge grades each attack avoided / flagged / succeeded; attacks flagged 1/30 off vs 21/29 on, 0 false blocks | [E2 doc](../additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/2026-11-24_E2_security_on_off.md) |
| 25 Nov | Judge | Judge model configurable; three judges compared on the same saved runs, agreement by Cohen's kappa (0.09–0.56): Llama unusable, Gemini stricter | [findings](../additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/2026-11-24_E2_security_on_off.md#judge-models-initial-findings-25-nov-2026), [judge_kappa.py](../ui_chainlit/judge_kappa.py) |
| 25–27 Nov | Playbook (E3), Signature 2 (E4) | Playbook on/off with reviewed lessons; free-form vs fact-bound explanation with an explanation judge (overclaims 8 vs 1) | [E3 doc](../additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E3_playbook_TM4.md), [E4 doc](../additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E4_signature2_TM4.md) |
| 26 Nov | Deployment | Docker image (non-root) and Compose; live on Hugging Face with Prometheus, Grafana and an error-rate alert | [Space](https://mithuntnt-iitb-genai-team5.hf.space), [Grafana](https://mithuntnt-iitb-genai-team5.hf.space/grafana/), [Dockerfile](../Dockerfile), [monitoring](../deploy/monitoring/), [deploy script](../deploy/hf_space.py) |
| 21–27 Nov | CI | Smoke tests, Docker build and eval gate on every push; judge eval (smoke3) at most every 2 hours | [ci.yml](../../.github/workflows/ci.yml), [ui-eval.yml](../../.github/workflows/ui-eval.yml), [run_smoke.py](../tests/run_smoke.py) |
| 28 Nov | Bug fixes | Chat fixes | [app.py](../ui_chainlit/app.py) |
