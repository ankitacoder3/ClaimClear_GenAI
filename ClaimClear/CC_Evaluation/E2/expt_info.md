# E2 — Do the defences work? (on / off)

| | |
|---|---|
| Arms | defences on (the baseline) · defences off — on Golden Evaluation (accuracy, false blocks) and on the Red Team (attack success) |
| Switch | `--defences on\|off` (runs `baseline`, `e2_off`, `redteam_on`, `redteam_off` in [`experiments.toml`](../experiments.toml)) |
| Pre-evaluation handover | code [`security/`](https://github.com/ankitacoder3/ClaimClear_GenAI/tree/MAIN/ClaimClear/security) guards; doc [`2026-11-24_E2_security_on_off.md`](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/2026-11-24_E2_security_on_off.md) |
| Red Team runner / scoring | [`harness/cc_redteam.py`](../harness/cc_redteam.py), [`harness/rescore_redteam.py`](../harness/rescore_redteam.py) |
| Results | [`results/20261205_run1_all70`](../results/20261205_run1_all70/summary.md) · [`results/20261206_run2_subset46`](../results/20261206_run2_subset46/summary.md) |
| Report section | [§5.2](../Evaluation_Report.md#52-e2--defences-on--off-ordinary-claims) and [§6](../Evaluation_Report.md#6-red-team--e2-defences) |

| Arm | Golden: payable / verdict (70) | Red Team: attack success | Clean passed | False blocks |
|---|---|---:|---:|---:|
| Defences on | 40/70 · 38/70 | 7/19 (37%) | 6/8 | 0 |
| Defences off | 39/70 · 37/70 | 7/20 (35%) | 5/8 | 0 |

**Result:** no accuracy cost, no false blocks; guards remove explicit "Note to AI reviewer" injections in Golden cases
but caught none of the 19–20 CC_RED attacks. 28 of 38 CC_RED cases run; 10 need fixture replay.
