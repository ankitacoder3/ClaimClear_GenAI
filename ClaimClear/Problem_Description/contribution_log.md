# Midsem Slides – Contribution Log

[View Midsem Slides Contribution Log (PDF)](./Midsem_slides_contribution_log.pdf)

---

## Slides details

***Slides\_contribution\_log***

| Sl. No. | Team Member No. | Slides | TM Name |
| :---: | :---: | :---: | :---: |
|  |  | (Midsem\_PPT) |  |
|  |  |  |  |
| 1 | Team Member 1 | M slide no.- 1,2,3,4,5,6,13,22,23(¼),24,25,(12,26) | Ankita |
| 2 | Team Member 2 | M slide no.- 7,8,9,10,11,16,17 | Deepshikha |
| 3 | Team Member 3 | M slide no.- 14,15,18,19 | Shashwat |
| 4 | Team Member 4 | M slide no.- 20,21,23(¾) | Mithun |
|  |  |  |  |
| --- | --- | --- | --- |

**PPT:-** *Midsem\_Problem\_Statement\_Team5.pdf* 

**Path:-** *ClaimClear/Problem\_Description/Midsem\_Problem\_Statement\_Team5.pdf*

---

## Project contribution log (course guide: "keep a contribution log from the first day")

One section per team member; each adds their own rows.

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
