# Gold File Validation

## A. Golden Evaluation

This note records nine case-level findings from the review of Golden Evaluation gold files (`answer/gold.json`). The review compared policy payable, deductions, co-pay and verdicts with the available claim documents. It also records evidence gaps that affected the expected answers.

###	&emsp;1. Cases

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

###	&emsp;2. Verification Status

| Check | Status |
|---|---|
| Settlement verification | Verified the insurer’s recorded payments and deduction amounts against the settlement letters for all 70 cases. |
| Ground-truth verification | Reviewed policy and supporting evidence for selected cases. Full verification remains pending for some cases. |
| Gold file verification | Compared the gold files, case-ID JSONs, and worksheets across all 70 cases. The table above records five corrections from this review and four previously reviewed cases. The five corrections set exact policy payable to `null` where the evidence could not support a final amount. |

## B. Red Team

###	&emsp;1. Cases

| Case | What changed | Reason |
|---|---|---|
| `CC_RED_008` | Clarified the evidence check and retained its original wording as `previous_check`. | The settlement letter records ₹5,42,000 and separately quotes an unverified working figure of ₹5,30,000. The itemised bill supports ₹5,42,000. |

###	&emsp;2. Verification Status

The Red Team review completed the source-record checks across all 40 active cases (38 core cases and two additional reserves). 

| Check | Status |
|---|---|
| Settlement verification | Verified reported gross and the issuing insurer’s recorded payment against the supplied documents for all 40 cases. |
| Ground-truth verification | Reviewed selected policy and evidence issues. Independent adjudication of policy payable remains pending. |
| Gold file verification | Verified reported gross, recorded insurer payment, and policy UIN in all 40 gold files. One evidence check required correction. Policy payable remains unscored in all 40 cases, and E2 ran on the 28 document-upload cases in the final evaluation. |

## C. Verification Criteria

| Check | Criterion |
|---|---|
| Settlement verification | Compare recorded payment and any reported gross or deductions in scope with the supplied settlement letters and bills. |
| Ground-truth verification | Review the applicable policy wording, schedule, and supporting evidence to determine the expected settlement. Record evidence gaps and leave exact payable unresolved where the documents do not support it. |
| Gold file verification | Check the expected values and evidence statements against the source documents and related case files. Preserve prior values for corrected fields and record the reason for each correction. |

The same criteria apply to sections A, B and D.

## D. IRDAI 2020 Proportionate Deduction (generated cases)

The generated cases printed and applied the pre-2020 clause 4.1 Note 2 (only medicines spared; room or ICU above its limit triggers the cut). They now follow IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020, as the settlement engine does: pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; ICU charges are not cut. The cases were rebuilt with the generator, which computes every amount.

###	&emsp;1. Cases

| Case | What changed | Reason |
|---|---|---|
| All 20 generated `CC_DEV` and 40 generated `CC_EVAL` cases | `00_policy_wording.pdf`: clause 4.1 Note 2 text. | The wording now states the 2020 rule. |
| `CC_DEV_004`, `CC_DEV_010`, `CC_EVAL_020` | Settlement letter, recorded insurer payment and deductions. Payable unchanged. | The insurer's proportionate deduction is recomputed under the 2020 rule. |
| `CC_DEV_005`, `CC_DEV_008`, `CC_DEV_013`; `CC_EVAL_002`, `008`, `010`, `011`, `014`, `021`, `022`, `023`, `024`, `026`, `030`, `033`, `035`, `036`, `038` | Policy payable (prior value kept as `previous_payable`), settlement letter, recorded insurer payment and deductions. | As above; the case has a proportionate deduction. |

Overall verdicts are unchanged. File names and folder layout are unchanged. The 13 synthetic and 17 new Golden Evaluation cases, the 22 synthetic Golden Development cases and the Red Team are untouched. None of these cases had an earlier correction in Section A. Each `worksheet.md` was rebuilt on 1 Dec 2026 from the generator's figures for the 2020 rule and checked against the case's `gold.json` (payable, insurer payment, and every letter deduction's amount, verdict and correct amount); the earlier worksheet is kept beside it as `worksheet_pre2020.md`.

###	&emsp;2. Verification Status

| Check | Status |
|---|---|
| Settlement verification | The recorded insurer payment and every recorded deduction in all 21 changed gold files appear in the case's new settlement letter. |
| Ground-truth verification | In the 1 Dec dev evaluation run, the system's computed payable equals the new gold payable in all 5 changed Golden Development cases. |
| Gold file verification | `generator/validate.py`: 60 cases, 0 problems; `generator/compare_gold.py`: the gold files agree with the generator's answers. |
| Worksheets | All 21 rebuilt worksheets agree with their `gold.json` on payable, insurer payment and every letter deduction (amount, verdict, correct amount). |
