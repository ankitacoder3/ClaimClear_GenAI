# CC_Evaluation — ClaimClear evaluation

The final evaluation of ClaimClear: experiments E1–E4 on **Golden Evaluation** (CC_EVAL_001–070) and E2 on the
**Red Team** (CC_RED_001–038), with GPT-6 Luna as the system and Gemini 3.1 Flash Lite as the judge.

## The two documents

- [Evaluation_Report.md](Evaluation_Report.md) — results, judge calibration, failure analysis, conclusions
- [Experiment_Log.md](Experiment_Log.md) — every run in order, with models, cases, costs and decisions

## Run everything with one command

```
cd ClaimClear
.venv-agents/Scripts/python CC_Evaluation/harness/run_all.py --dry-run          # plan + cost estimate, no calls
.venv-agents/Scripts/python CC_Evaluation/harness/run_all.py                    # all 70 cases, every arm, red team
.venv-agents/Scripts/python CC_Evaluation/harness/run_all.py --cases subset46   # the 46-case repeat
```

Every arm is configuration in [experiments.toml](experiments.toml); details in [harness/harness.md](harness/harness.md).

## Folder map

| Folder / file | Content | TM1 checklist |
|---|---|---|
| [E1](E1/expt_info.md), [E2](E2/expt_info.md), [E3](E3/expt_info.md), [E4](E4/expt_info.md) | per experiment: arms, switch, the team handover it uses, results, conclusion | 8 (handovers integrated) |
| [experiments.toml](experiments.toml) | all arms as configuration (E1 C0/C1/C2, E2 on/off, E3 on/off, E4 Signature 1 on/off, Signature 2 on/off, red team on/off) | 8 |
| [harness/](harness/harness.md) | `run_all.py` (one command), red-team runner and re-scoring, summary | 9 (harness) |
| [judge_calibration/](judge_calibration/judge_calibration.md) | judge configuration, 24 labels, Cohen's κ = 0.72 | 5 |
| [monitoring/](monitoring/monitoring.md) | metrics exporter, Grafana dashboard, Prometheus job, alerts | 9 (Grafana) |
| [results/](results/) | the real runs: `20261205_run1_all70` (70 cases) and `20261206_run2_subset46` (repeat), each with `summary.md` | 10–11 |
| [subset46.txt](subset46.txt) | the stratified 46-case repeat subset | – |
| [GPT-6-Luna/](GPT-6-Luna/GPT-6-Luna.md) | GPT-6 Luna on all 70 Golden Evaluation cases: the first run (4 December, before the configuration was fixed) and the revised run (5 December, the baseline), each with its console log | 10 |
| [Experiment_creation_guide.md](Experiment_creation_guide.md) (+ .docx) | the handover each team member provides for E1–E4 (switches and run instructions) | – |
