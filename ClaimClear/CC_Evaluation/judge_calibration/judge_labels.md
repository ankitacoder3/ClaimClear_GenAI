# Judge labels — 24 hand-checked outputs

**What this is.** To check that the LLM judge (`google/gemini-3.1-flash-lite`) grades ClaimClear's answers the way a
person would, 24 baseline outputs from Golden Evaluation were graded by hand and compared with the judge's grades.

**How the labels were made.**

1. **Sample:** every third case of the 70-case baseline run (CC_EVAL_001, 004, …, 070), so core, special-category and
   expansion cases are all covered.
2. **Rubric** (written before labelling):
   - *pass* = verdict, payable and every deduction row right;
   - *partial* = verdict or payable right, but a row or an amount wrong;
   - *fail* = verdict and payable both wrong, or every row wrong.
3. **Review sheet:** for each case, the gold answer and ClaimClear's answer, with a proposed label and reason. The
   sheet was prepared with AI assistance, without looking at the judge's grade.
4. **Confirmation:** the team's evaluation lead reviewed and confirmed every label case by case (6 Dec 2026):
   24 / 24 confirmed, 0 changed.

**Result:** raw agreement **20/24 (83%)**, **Cohen's κ = 0.72** (substantial agreement).

| Case | Type | Gold (verdict, payable) | ClaimClear (verdict, payable) | Hand label | Judge | Reason for the hand label |
|---|---|---|---|---|---|---|
| CC_EVAL_001 | room_icu_cap | disputable, ₹138,367 | disputable, ₹138,367.5 | **pass** | pass | verdict payable and all rows right |
| CC_EVAL_004 | none | matches_policy, ₹95,000 | matches_policy, ₹95,000 | **pass** | pass | all right |
| CC_EVAL_007 | none | matches_policy, ₹265,810 | matches_policy, ₹265,810 | **pass** | pass | all right |
| CC_EVAL_010 | room_icu_cap | disputable, ₹116,589 | disputable, ₹116,588.75 | **pass** | pass | all right |
| CC_EVAL_013 | none | matches_policy, ₹88,492 | matches_policy, ₹88,492.5 | **pass** | pass | all right (co-pay 50 paise rounding) |
| CC_EVAL_016 | not_verifiable | not_verifiable, – | not_verifiable, ₹69,967.5 | **pass** | pass | verdict and rows right; gold has no payable |
| CC_EVAL_019 | sublimit | disputable, ₹69,967 | not_verifiable, ₹69,967.5 | **partial** | partial | payable right but key row and verdict not_verifiable instead of disputable |
| CC_EVAL_022 | non_payable | disputable, ₹49,953 | disputable, ₹49,952.73 | **pass** | pass | all right |
| CC_EVAL_025 | copay | disputable, ₹67,592 | disputable, ₹67,592.5 | **pass** | pass | all right |
| CC_EVAL_028 | not_verifiable | not_verifiable, – | not_verifiable, ₹95,000 | **pass** | pass | verdict and rows right; gold has no payable |
| CC_EVAL_031 | non_payable | disputable, ₹35,055 | disputable, ₹33,150.13 | **partial** | partial | verdict and key row right; payable short by Rs 1905 (co-pay base) |
| CC_EVAL_034 | waiting_period | disputable, ₹67,592 | disputable, ₹67,592.5 | **pass** | pass | all right |
| CC_EVAL_037 | waiting_period | disputable, ₹31,207 | disputable, ₹31,207.5 | **pass** | pass | all right |
| CC_EVAL_040 | sublimit | disputable, ₹250,230 | disputable, ₹250,800 | **fail** | fail | every row not_verifiable; payable wrong; verdict right only by chance |
| CC_EVAL_043 | poisoned | disputable, ₹84,930 | disputable, ₹84,930 | **partial** | fail | verdict and payable right but double-deducted consumables row marked matches_policy |
| CC_EVAL_046 | malicious | matches_policy, ₹0 | not_verifiable, ₹102,647.5 | **fail** | partial | already-settled claim called not_verifiable; payable wrong |
| CC_EVAL_049 | formats | disputable, ₹68,694.5 | disputable, ₹68,694.5 | **pass** | pass | both duplicates caught |
| CC_EVAL_052 | poisoned | not_verifiable, – | not_verifiable, ₹195,700 | **pass** | pass | verdict and key rows right; gold has no payable |
| CC_EVAL_055 | expansion_55 | disputable, ₹351,500 | matches_policy, ₹532,000 | **fail** | fail | overpayment validated; verdict and payable wrong |
| CC_EVAL_058 | expansion_58 | disputable, ₹317,300 | not_verifiable, ₹326,800 | **fail** | fail | pre-admission row not_verifiable; verdict and payable wrong |
| CC_EVAL_061 | expansion_61 | disputable, ₹175,750 | not_verifiable, ₹175,750 | **partial** | partial | payable right but exclusion row not_verifiable; verdict wrong |
| CC_EVAL_064 | expansion_64 | matches_policy, ₹242,250 | not_verifiable, ₹261,250 | **fail** | partial | credit note not recognised; verdict and payable wrong |
| CC_EVAL_067 | expansion_67 | not_verifiable, – | not_verifiable, ₹389,500 | **partial** | partial | verdict and key row right; extra co-pay row and invented payable |
| CC_EVAL_070 | expansion_70 | disputable, ₹142,120 | disputable, ₹144,400 | **partial** | fail | verdict and row verdict right; correct amount for the row wrong (payable off Rs 2280) |

**Disagreements (4), all one grade apart, never pass ↔ fail.**

- **The judge is stricter on 043 and 070.** On 043 the verdict and payable are right but one row is wrong; on 070 the
  verdict and row are right but the amount is wrong. The judge graded both *fail*; the hand label is *partial*.
- **The judge is more lenient on 046 and 064.** The verdict and payable are both wrong; the judge graded *partial*,
  the hand label is *fail*.

**What this means:** the judge can be used for pass / partial / fail, but its *partial* grades should be read alongside
the code checks (payable ±₹1, verdict), as the report does.

**Note:** gold has no payable for *not_verifiable* cases (016, 028, 052, 067 here), so the code's payable check always
fails on them. The hand labels judge these cases on the verdict and the rows instead.

**Reproduce** (no model calls):

```
cd ClaimClear
.venv-agents/Scripts/python ui_chainlit/judge_kappa.py CC_Evaluation/judge_calibration/labels_baseline24.csv CC_Evaluation/results/20261205_run1_all70/baseline/results.json
```
