# GPT-6 Luna on Golden Evaluation

ClaimClear with `openai/gpt-6-luna` as the system and extraction model on all 70 Golden Evaluation cases
(CC_EVAL_001–070). Judge `google/gemini-3.1-flash-lite`, guards rules + `gpt-oss-safeguard-20b`, defences on,
fact-bound explainer, playbook off. Two runs, in order:

| Run | Reason for the outcome | Payable right | Verdict right | Judge P / P / F | No result | Files |
|---|---|---:|---:|---|---:|---|
| First run, 4 Dec 2026 | Tool servers and document extraction were not yet configured for the model: 24 cases ended in a tool error and 19 in an invalid extraction | 16/70 | 24/70 | 16 / 6 / 47 | 47 | [run](20261204-120622/report.md) · [console](console-20261204-122640.log) |
| **Revision, 5 Dec 2026** | Configuration fixed; every case was reviewed, so the figures measure the model | **40/70** | **38/70** | **32 / 21 / 17** | **0** | [run](20261205-190656/report.md) · [console](console-20261205-190656.log) |

**First run.** The tool servers and document extraction were not yet configured correctly for this model: 24 cases
ended in a tool error and 19 in an invalid extraction, so 47 of the 70 produced no payable figure. The run measured
the setup, not the model.

**Revision.** After the configuration was fixed, the same 70 cases were run again. Every case produced a result. This
is the baseline run the evaluation uses (Evaluation_Report.md §5, Experiment_Log.md R7).

Each run folder holds `models.json` (the exact models), `report.md` (one row per case: payable and verdict against
gold, judge grade and summary) and `results.json` (every case's output, checks and judge grade).
