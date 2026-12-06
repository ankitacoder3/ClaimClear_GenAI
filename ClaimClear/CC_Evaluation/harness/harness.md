# Evaluation harness: all experiments with one command

| File | What it does |
|---|---|
| [`../experiments.toml`](../experiments.toml) | every experiment arm as configuration: runner, switches, models, cost per case |
| [`run_all.py`](run_all.py) | runs the arms one after another, with a budget guard, and writes `summary.md` |
| [`cc_redteam.py`](cc_redteam.py) | runs `Complete_Dataset/Red_Team` (CC_RED_001–038) through the UI harness |
| [`rescore_redteam.py`](rescore_redteam.py) | re-scores a red-team run without the shared policy-wording metadata flag |
| [`summarise.py`](summarise.py) | run-to-run spread between a 70-case run and its 46-case repeat |
| [`eval_metrics.py`](eval_metrics.py) | results as Prometheus metrics for the Grafana dashboard (see `../monitoring`) |
| [`../subset46.txt`](../subset46.txt) | the stratified 46-case subset used for repeats |

```
cd ClaimClear
.venv-agents/Scripts/python CC_Evaluation/harness/run_all.py --dry-run           # plan + cost estimate, no calls
.venv-agents/Scripts/python CC_Evaluation/harness/run_all.py                     # all 70 Golden Evaluation cases + red team
.venv-agents/Scripts/python CC_Evaluation/harness/run_all.py --cases subset46    # the 46-case repeat
.venv-agents/Scripts/python CC_Evaluation/harness/run_all.py --include-optional  # also E1 C1 and E4 Signature 1
```

## What runs

| Run | Experiment arms it stands for |
|---|---|
| `baseline` | E1 C2 · E2 defences on · E3 playbook off · E4 Signature 1 on · E4 Signature 2 on (fact-bound) |
| `e1_c0` | E1 C0 fixed workflow |
| `e1_c1` (optional) | E1 C1 single agent (≈ $0.013 per case) |
| `e2_off` | E2 defences off |
| `e3_on` | E3 playbook on |
| `e4_sig2_off` | E4 Signature 2 off (free-form explanation) |
| `e4_sig1` (optional) | E4 Signature 1 on / off (needs the local held-out split) |
| `redteam_on`, `redteam_off` | E2 on the Red Team (the 28 document-upload cases; the 10 fixture-replay cases are listed as not run) |

The baseline is the reference arm of all four experiments, so it runs once.

## Rules

- **Models:** they come from `[models]` (system and extraction `openai/gpt-6-luna`, judge `google/gemini-3.1-flash-lite`), are the same in every run, and are recorded in each run's `models.json`.
- **One run at a time:** each run gets its own folder, so no two runs write the same results.
- **Budget guard:** no new run starts once the OpenRouter key's spend reaches `budget`. The key is read from `.env` and is never printed or saved.
- **Results:** `CC_Evaluation/results/<stamp>/<run>/` holds `results.json`, `report.md`, `models.json` and `run.log`, and `CC_Evaluation/results/<stamp>/summary.md` holds the summary.
- **Estimated cost and time:** all 70 cases ≈ $1.70 and ≈ 1.5 h without the optional runs; with E1 C1, ≈ $0.90 more.
