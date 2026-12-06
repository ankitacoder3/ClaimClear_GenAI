# E1 — Does the agent team justify its cost? (C0 / C1 / C2)

| | |
|---|---|
| Arms | C0 fixed workflow · C1 single agent · C2 multi-agent team (the baseline) |
| Switch | `--config c0\|c1\|c2` ([`experiments.toml`](../experiments.toml) runs `e1_c0`, `e1_c1`, `baseline`) |
| Pre-evaluation handover | code [`e1_harness.py`](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_code/E1/e1_harness.py) · doc [`E1_architecture_C0_C1_C2.md`](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E1_architecture_C0_C1_C2.md) |
| Results | [`results/20261205_run1_all70`](../results/20261205_run1_all70/summary.md) · [`results/20261206_run2_subset46`](../results/20261206_run2_subset46/summary.md) |
| Report section | [Evaluation_Report.md §5.1](../Evaluation_Report.md#51-e1--architecture-c0--c1--c2) |

| Arm | Considered | Payable right | Verdict right | Cost / case |
|---|---:|---:|---:|---:|
| C2 (baseline) | 70 | 40/70 | 38/70 | ≈ $0.0046 |
| C0 | 46 (repeat) | 23/46 (C2: 23/46) | 19/46 (C2: 19/46) | ≈ $0.0034 |
| C1 | 46 (repeat) | 25/46 (C2: 23/46) | 23/46 (C2: 19/46) | ≈ $0.013 |

**Result:** C0 gets the same cases right as C2 for ≈ 25% less; the team adds no accuracy here (the engine computes
the figures in both). **What the extra cost buys:** on the same 46 cases C2 offered a grievance letter in 12 cases
(C0: 0) and shows the user a review plan (supervisor plan, 7 steps); C0 does neither. The team is more
expensive, but it turns the audit into an assistant at the same accuracy. **C1 (single agent)** got 4 more verdicts
right of the same 46 (23 vs 19; 8 fixed, 4 lost against C0), more than the ±1–2 run-to-run noise, at ≈ 2.8× C2's cost
and ≈ 25% slower, with no grievance letters.
