# ClaimClear Golden Evaluation Expansion

The Evaluation Lead compared the proposed scenarios with the case descriptions and metadata for the 53 existing Golden Evaluation cases and selected 17 additions to broaden the clinical settings, supporting evidence, and settlement decisions tested. The planned set will contain 70 cases. The expansion gives the team a broader basis for assessing the same tuned ClaimClear workflow.

The development set grew from 20 planned cases to 42 as the team built and refined the system. Those figures provide project context. The evaluation expansion is based on what the additional cases test.

## Why add these cases?

A system can handle a familiar claim correctly and still struggle when the same policy question appears in a different clinical setting. The diagnosis, terminology, bill structure, and supporting documents may all change even when the underlying reasoning is familiar. For example, the baseline already tests modern-treatment sublimits. An immunotherapy bill asks the system to identify which charges belong to the qualifying treatment. A transplant bill asks it to distinguish recipient treatment from separately billed donor screening before assessing the charges. Both test policy limits, but the evidence needed to apply those limits differs.

Other additions test decisions with limited coverage in the baseline, such as whether an operative record supports the package used to settle a recreational badminton injury, or whether the documented circumstances of an ACL tear during a dance rehearsal support the cited activity exclusion. A few deliberately comparable cases provide a consistency check. If two claims have the same evidence gap, the workflow should recognize that gap even when the diagnoses and billing language differ.

## What was kept in mind while designing the cases

| Consideration | How it is reflected in the selected cases |
|---|---|
| Clinical and claim variety | The cases span oncology, hematology, tuberculosis, orthopedic injuries, stroke, and other clinical settings within health-insurance claims. |
| Transfer across use cases | Familiar tasks such as applying limits, interpreting exclusions, and reconciling deductions appear with different treatments, bills, and supporting records. |
| Decisions with limited coverage | The cases include policy migration, installment timing, emergency stabilization at an excluded provider, coordination between two insurers, delayed claim notification, and the transition from active inpatient treatment to custodial care. |
| Evidence quality | Some packets contain enough evidence for a firm conclusion. Others deliberately omit a tariff or similar record to test whether ClaimClear can explain what remains unverifiable. |
| Variation in bill values | Synthetic gross bills range from ₹1 lakh to ₹8 lakh. In higher-value claims, the workflow must distinguish the billed amount, scheduled sum insured, eligible charges, applicable adjustments, and the amount already paid. |
| Consistent policy scope | The cases use the existing Go Digit and IFFCO-Tokio Arogya Sanjeevani wordings. Each packet identifies the applicable wording and schedule so the expected decision can be traced to the claim facts and policy terms. |

## How the additions strengthen the evaluation

The expanded set is designed for the same ClaimClear workflow. Using familiar decision types in different clinical settings tests whether the workflow can recognize the relevant policy question when the terminology, documents, and billing structure change. When a decision differs between cases, the added examples make it possible to examine whether the difference came from the governing clause, the facts of the claim, the available evidence, or the calculation.

This broader coverage helps distinguish a workflow that handles familiar examples from one that applies policy rules consistently across different health-insurance claims. It also gives the team more specific evidence about where the workflow needs improvement, such as matching charges to the correct treatment, recognizing an exclusion, or identifying a missing document before calculating an amount.

## How the case packets were prepared

The 17 synthetic cases (`CC_EVAL_054` through `CC_EVAL_070`) use the existing `Golden_Evaluation/` case-folder structure. Each packet contains the policy wording, policy schedule, itemised bill, and settlement letter. The expected results and calculation worksheet are stored in the case’s `answer/` folder.

Ten cases use the four core PDFs. Seven include separate supporting documents because their findings depend on evidence beyond those files. The dual-insurer case also includes the primary insurer’s policy wording and schedule.

- **CC_EVAL_056** — Emergency records and notice acknowledgment establish the reason for delay and the timeline.
- **CC_EVAL_060** — Discharge and nursing facility records identify when active treatment ended and custodial care began.
- **CC_EVAL_062** — Operative records and the tariff distinguish surgical from nonsurgical treatment.
- **CC_EVAL_063** — The migration endorsement establishes credited continuity.
- **CC_EVAL_066** — The provider notice and stabilization record establish the excluded-provider exception dates.
- **CC_EVAL_067** — The primary insurer’s records establish prior payment and exhausted available cover.
- **CC_EVAL_069** — The premium receipt and installment record establish the grace-period dates.

The case IDs and gross bill amounts were checked against the updated Excel workbook, and the settlement arithmetic was reconciled. Keep the `answer/` folders out of ClaimClear’s evaluation inputs. The expected answers are drafts pending independent review. The case packets have yet to be run through ClaimClear.

## Draft answer verdicts

Each of the 17 cases has an overall verdict. Each deduction listed in the answer has its own verdict, policy reference, and explanation.

| Overall verdict | Cases | What it means |
|---|---:|---|
| `disputable` | 14 | The available evidence supports challenging the insurer's decision or calculation. The final payout can still be open, as in the late-notice football case. |
| `matches` | 2 | The draft answer agrees with the insurer's settlement. These are `CC_EVAL_057` and `CC_EVAL_064`. |
| `not_verifiable` | 1 | Some facts can be confirmed, but a missing record prevents verification of the disputed outcome or amount. This applies to `CC_EVAL_067`. |

## Conclusion

The 17 additions broaden the claim decisions tested by the same ClaimClear workflow. The planned 70-case set can show where reasoning developed on familiar claims carries over to different clinical situations and where changes in the evidence or billing structure expose gaps.
