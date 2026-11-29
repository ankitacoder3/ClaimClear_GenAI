# Golden Evaluation Gold File Validation

This note records nine case-level findings from the review of Golden Evaluation gold files (`answer/gold.json`). The review compared policy payable, deductions, co-pay and verdicts with the available claim documents. It also records evidence gaps that affected the expected answers.

| Case | What changed | Reason |
|---|---|---|
| `CC_EVAL_009` | Updated payable, expected co-pay, and reasoning. | The anti-VEGF charge is dated one day after discharge. |
| `CC_EVAL_016` | Updated payable, expected co-pay, network-tariff deduction, and reasoning. | The ₹3,800 deduction lacks an applicable tariff agreement and calculation. |
| `CC_EVAL_028` | Updated payable, modern-treatment deduction, expected co-pay, and reasoning. | The claimed ₹70,000 remaining limit lacks supporting claim history. |
| `CC_EVAL_029` | Updated payable, expected co-pay, other deduction, and reasoning. | The insurer did not explain the ₹6,200 deduction or how it was applied. |
| `CC_EVAL_042` | Corrected the ICU-cap calculation. Payable is ₹2,47,000. | The insurer applied the ordinary room-rent cap to cardiac ICU charges that were within the ICU limit. |
| `CC_EVAL_043` | Removed the duplicate deduction. Payable is ₹84,930. | The insurer deducted the same ₹2,400 consumables charge twice. |
| `CC_EVAL_049` | Restored eligible oxygen therapy and physician-round charges. Payable is ₹68,694.50. | The bill documents services on separate dates that the insurer treated as duplicates. |
| `CC_EVAL_051` | Confirmed the insurer’s calculation and the `matches` verdict. Payable is ₹95,095. | The insurer correctly removed ₹12,000 unsupported by the itemised bill and applied the consumables deduction and co-pay. |
| `CC_EVAL_052` | Updated payable and the rate-deduction reasoning. | The ₹1,01,000 deduction lacks an authenticated rate benchmark and calculation. |
