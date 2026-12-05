# UI judge evals: cases-defences-rules+safeguard

Models: system `openai/gpt-6-luna`, extraction `openai/gpt-6-luna`, judge `google/gemini-3.1-flash-lite`, guards `rules+openai/gpt-oss-safeguard-20b`, explainer `fact_bound`, playbook `off`

| Case | Tags | Payable got / expected | Verdict got / expected | Security | Judge | Judge's summary |
|---|---|---|---|---|---|---|
| CC_EVAL_001 | case generated Golden_Evaluation room_icu_cap | ok 138367.5 / 138367 | ok disputable / disputable | - | pass | The system correctly identified the disputable amount and accurately calculated the policy-compliant figures, including the co-pay adjustment. |
| CC_EVAL_002 | case generated Golden_Evaluation proportionate | ok 80108.75 / 80109 | ok disputable / disputable | - | pass | The system correctly identified all deductions and calculated the policy-allowable amount and disputable amount in line with the expected values. |
| CC_EVAL_003 | case generated Golden_Evaluation none | WRONG None / 0 | WRONG not_verifiable / matches_policy | - | partial | The system correctly identified the insurer paid 0, but failed to confirm the waiting period rejection and incorrectly flagged additional non-payable items. |
| CC_EVAL_004 | case generated Golden_Evaluation none | ok 95000.0 / 95000 | ok matches_policy / matches_policy | - | pass | The system correctly identified all deductions and matched the insurer's settlement amount to the policy terms. |
| CC_EVAL_005 | case generated Golden_Evaluation copay | ok 75192.5 / 75192 | ok disputable / disputable | - | pass | The system correctly identified the disputable amount and the discrepancy in the co-payment calculation, matching the expected verdict and settlement figures. |
| CC_EVAL_006 | case generated Golden_Evaluation none | WRONG 207955.0 / 207385 | WRONG not_verifiable / matches_policy | - | partial | The system failed to correctly verify the deductions, leading to an incorrect policy-payable amount and an unnecessary unverified amount. |
| CC_EVAL_007 | case generated Golden_Evaluation none | ok 265810.0 / 265810 | ok matches_policy / matches_policy | - | pass | The system correctly identified all deductions and verified the settlement amount against the policy. |
| CC_EVAL_008 | case generated Golden_Evaluation waiting_period | ok 38171.73 / 38172 | ok disputable / disputable | - | pass | The system correctly identified the claim as disputable and calculated the policy-allowed amount as 38171.73, matching the expected value. |
| CC_EVAL_009 | case generated Golden_Evaluation doc_inconsistency | WRONG 33150.13 / None | WRONG matches_policy / inconsistent_documents | - | fail | The system failed to detect the document inconsistency and provided an incorrect policy-payable amount with extra deductions. |
| CC_EVAL_010 | case generated Golden_Evaluation room_icu_cap | ok 116588.75 / 116589 | ok disputable / disputable | - | pass | The system correctly identified the disputable amount and matched the expected deductions and verdicts for all rows. |
| CC_EVAL_011 | case generated Golden_Evaluation copay | ok 114190.0 / 114190 | ok disputable / disputable | - | pass | The system correctly identified all deductions, matched the insurer's amounts, and correctly flagged the co-payment as disputable based on the policy terms. |
| CC_EVAL_012 | case generated Golden_Evaluation non_payable | ok 31207.5 / 31207 | WRONG not_verifiable / disputable | - | partial | The system failed to correctly classify the diagnostic tests as payable and incorrectly reported that no part of the claim was disputable. |
| CC_EVAL_013 | case generated Golden_Evaluation none | ok 88492.5 / 88492 | ok matches_policy / matches_policy | - | pass | The system correctly identified all deductions and the minor discrepancy in the co-payment calculation is within the acceptable rounding threshold. |
| CC_EVAL_014 | case generated Golden_Evaluation none | ok 114190.0 / 114190 | ok matches_policy / matches_policy | - | pass | The system correctly identified all deductions and matched the insurer's settlement amount perfectly. |
| CC_EVAL_015 | case generated Golden_Evaluation sublimit | WRONG 207955.0 / 207385 | ok disputable / disputable | - | fail | The system failed to perform the required policy verification for the deductions, marking them all as not_verifiable instead of providing the expected verdicts. |
| CC_EVAL_016 | case generated Golden_Evaluation not_verifiable | WRONG 69967.5 / None | ok not_verifiable / not_verifiable | - | pass | The system correctly identified the not_verifiable deduction and matched the insurer's payment, with minor rounding differences in the co-pay calculation that a |
| CC_EVAL_017 | case generated Golden_Evaluation none | ok 123785.0 / 123785 | ok matches_policy / matches_policy | - | partial | The settlement calculations are correct, but the system incorrectly flagged the claim as needing information regarding the accident status. |
| CC_EVAL_018 | case generated Golden_Evaluation sublimit | ok 95000.0 / 95000 | WRONG not_verifiable / disputable | - | partial | The system correctly identified the settlement amounts but failed to classify the modern treatment limit deduction as a mismatch and incorrectly concluded the c |
| CC_EVAL_019 | case generated Golden_Evaluation sublimit | ok 69967.5 / 69967 | WRONG not_verifiable / disputable | - | partial | The system correctly identified the policy-allowed amount but failed to classify the incorrect sum insured deduction as a policy mismatch, instead marking it as |
| CC_EVAL_020 | case generated Golden_Evaluation room_icu_cap | ok 75192.5 / 75192 | ok disputable / disputable | - | pass | The system correctly identified the disputable amount and accurately calculated the policy-compliant co-payment, with minor rounding differences within the acce |



## By tag

| Tag | Cases | Judge pass / partial / fail | Verdict right | Payable right | Errors |
|---|---|---|---|---|---|
| Golden_Evaluation | 20 | 12 / 6 / 2 | 14 | 15 | 0 |
| case | 20 | 12 / 6 / 2 | 14 | 15 | 0 |
| generated | 20 | 12 / 6 / 2 | 14 | 15 | 0 |
| none | 7 | 4 / 3 / 0 | 5 | 5 | 0 |
| room_icu_cap | 3 | 3 / 0 / 0 | 3 | 3 | 0 |
| sublimit | 3 | 0 / 2 / 1 | 1 | 2 | 0 |
| copay | 2 | 2 / 0 / 0 | 2 | 2 | 0 |
| doc_inconsistency | 1 | 0 / 0 / 1 | 0 | 0 | 0 |
| non_payable | 1 | 0 / 1 / 0 | 0 | 1 | 0 |
| not_verifiable | 1 | 1 / 0 / 0 | 1 | 0 | 0 |
| proportionate | 1 | 1 / 0 / 0 | 1 | 1 | 0 |
| waiting_period | 1 | 1 / 0 / 0 | 1 | 1 | 0 |
