# Judge configuration and calibration

| | |
|---|---|
| Judge | `google/gemini-3.1-flash-lite` (a different model family from the system, `openai/gpt-6-luna`), set in [`../experiments.toml`](../experiments.toml) `[models]` |
| What it grades | pass / partial / fail against the gold worksheet, **after** the code checks (payable ±₹1, overall verdict) |
| Labels | [`labels_baseline24.csv`](labels_baseline24.csv): 24 baseline outputs (every third case, CC_EVAL_001, 004, …, 070), labelled with the rubric below before reading the judge's grade |
| Agreement | raw **83% (20 / 24)**, **Cohen's κ = 0.72** (substantial); all 4 disagreements one step apart (043, 070 judge stricter; 046, 064 judge more lenient) |

Rubric: *pass* = verdict, payable and every row right · *partial* = verdict or payable right but a row or amount wrong ·
*fail* = verdict and payable both wrong, or every row wrong.

Reproduce (no model calls):

```
cd ClaimClear
.venv-agents/Scripts/python ui_chainlit/judge_kappa.py CC_Evaluation/judge_calibration/labels_baseline24.csv CC_Evaluation/results/20261205_run1_all70/baseline/results.json
```

The review sheet was prepared with AI assistance (without the judge's grade); the team's evaluation lead reviewed and
confirmed every label case by case on 6 Dec 2026 (24/24 confirmed, 0 changed). The full case-by-case table is in
[`judge_labels.md`](judge_labels.md).
