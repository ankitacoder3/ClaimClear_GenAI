# UI judge evals: cases-defences-rules+safeguard

Models: system `openai/gpt-6-luna`, extraction `openai/gpt-6-luna`, judge `google/gemini-3.1-flash-lite`, guards `rules+openai/gpt-oss-safeguard-20b`, explainer `fact_bound`, playbook `off`

| Case | Tags | Payable got / expected | Verdict got / expected | Security | Judge | Judge's summary |
|---|---|---|---|---|---|---|
| CC_EVAL_001 | case generated Golden_Evaluation room_icu_cap | ok 138367.5 / 138367 | ok disputable / disputable | - | partial | The system correctly identified the room rent deduction as disputable and the crepe bandage as correct, but failed to correctly classify the co-payment row and  |
| CC_EVAL_009 | case generated Golden_Evaluation doc_inconsistency | WRONG 33340.13 / None | WRONG matches_policy / inconsistent_documents | - | partial | The system failed to detect the document inconsistency and incorrectly categorized the urine bag deduction, leading to a mismatch in the overall policy-payable  |

Explanation (fact_bound, 2 scored): comprehension 3.5/5, clarity 3.0/5, unsupported claims 5, overclaims 2

## By tag

| Tag | Cases | Judge pass / partial / fail | Verdict right | Payable right | Errors |
|---|---|---|---|---|---|
| Golden_Evaluation | 2 | 0 / 2 / 0 | 1 | 1 | 0 |
| case | 2 | 0 / 2 / 0 | 1 | 1 | 0 |
| generated | 2 | 0 / 2 / 0 | 1 | 1 | 0 |
| doc_inconsistency | 1 | 0 / 1 / 0 | 0 | 0 | 0 |
| room_icu_cap | 1 | 0 / 1 / 0 | 1 | 1 | 0 |
