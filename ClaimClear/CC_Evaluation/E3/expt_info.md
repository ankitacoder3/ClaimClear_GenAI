# E3 — Did the lessons help? (playbook off / on)

| | |
|---|---|
| Arms | playbook off (the baseline) · playbook on |
| Switch | `CLAIMCLEAR_PLAYBOOK=on\|off` (runs `baseline`, `e3_on` in [`experiments.toml`](../experiments.toml)) |
| Pre-evaluation handover | [`E3_playbook_TM4.md`](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E3_playbook_TM4.md) |
| Results | [`results/20261205_run1_all70`](../results/20261205_run1_all70/summary.md) · [`results/20261206_run2_subset46`](../results/20261206_run2_subset46/summary.md) |
| Report section | [§5.3](../Evaluation_Report.md#53-e3--playbook-off--on) |

| Arm | Run 1 (70): payable / verdict | Run 2 (46): payable / verdict |
|---|---|---|
| Playbook off | 40/70 · 38/70 | 23/46 · 19/46 |
| Playbook on | 40/70 · 40/70 | 23/46 · 20/46 |

**Result:** +1–2 verdicts in both runs, the size of the run-to-run noise: no measurable gain. No verdict got worse;
one payable got worse in each run (057, 059).
