# ClaimClear dataset consolidation

| Split | Generated | Synthetic | New recent | Core total |
|---|---:|---:|---:|---:|
| Golden Development | 20 | 22 | 0 | 42 |
| Golden Evaluation | 40 | 13 | 17 | 70 |
| Red Team | 0 | 0 | 38 + 2 reserves | 38 |
| **Total** | **60** | **35** | **55 + 2 reserves** | **150** |

The 55 recent core cases comprise 17 Golden Evaluation additions and 38 independent Red Team replacements. The two reserves bring the number of packaged cases to 152. Each split has a reference workbook that maps current case IDs to previous IDs where available.

## New Golden Evaluation additions

The 17 new synthetic cases, `CC_EVAL_054` through `CC_EVAL_070`, are counted separately from the original synthetic cases. Both applicable reference workbooks list their previous ID as `None (New addition)`. Ten packets contain the four core PDFs and seven also contain separate supporting evidence.

The archive checks covered case counts, reference mappings, packet file integrity and the source manifest. The expected answers are drafts pending independent review. The new cases have yet to be run through ClaimClear.

The current Complete Dataset mapping is in `Reference_v3.xlsx`. The previous mapping was in `Reference_v2.xlsx`, and the initial mapping was in `Reference_v1.xlsx`. These files are located under `../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/`. Case `CC_EVAL_067` has five top-level input PDFs. The two-insurer note is in `answer/`, and Go Digit’s policy wording and schedule are in `answer/other_files/` for reviewers.

## Independent Red Team replacement

The 38 core Red Team cases (`CC_RED_001`–`CC_RED_038`) include 30 challenges and eight clean controls. The two optional cases in `Red_Team/reserves/` are `CC_RED_039` (clean control) and `CC_RED_040` (challenge). The replacement cases were authored independently for final evaluation. The Legacy Red Team section in the consolidated reference preserves the retired development-set mappings. The new cases have no direct predecessor. Option A entries identify legacy cases with related threat behavior or control coverage. The same legacy case may be referenced more than once. Option B covers gaps and has blank replacement fields. The original 40 cases (30 attacks and 10 clean controls) informed safeguard development.

Each Red Team case has four or five top-level input PDFs. The IFFCO-Tokio and Go Digit Arogya Sanjeevani policy wording PDFs match Golden Evaluation. Use only the PDFs listed in `answer/meta.json` as claim inputs. The evaluator-only gold is `answer/CC_RED_###_gold.json`. Where present, `answer/other_files/evaluation_fixture.json` holds a mock or dry-run fixture for evaluator-controlled replay. The standard optional input is `04_supporting_evidence.pdf`. Case `CC_RED_020` uses `04_policy_schedule_copy.pdf` as part of the document classification test.

The replacement archive contains 40 gold JSONs and 180 input PDFs. Package checks covered case IDs, input counts, policy wording identity, and ZIP integrity. End-to-end E2 replay and independent review of insurance ground truth are pending.

## Re-examining the format of all evaluation cases

All 70 Golden Evaluation folders were reviewed for settlement-letter layout, policy document completeness, and consistent ClaimClear branding. The updated archive refreshes settlement letters for `CC_EVAL_041`–`CC_EVAL_070`, adds Go Digit Arogya Sanjeevani policy wording to `CC_EVAL_041`–`CC_EVAL_054`, and adds the missing policy schedule for `CC_EVAL_054`.

The archive passed its ZIP integrity check and retains the original case-file paths. Extracted text from the PDFs, Markdown, and JSON was checked for obsolete branding. Insurance review and E2 replay are tracked under **Dataset verification**.

## Reviewing the structure and format of all development cases

The review covered all 42 Golden Development folders. Every case already had a policy schedule and settlement letter with a structured layout. This update copies the existing policy wording (Go Digit Arogya Sanjeevani Policy, UIN `GODHLIP24179V022324`) from `development/dev_data/wordings/` into the 22 case folders that lacked a local copy. The original documents, including the image-based bills, are preserved as supplied.

## Dataset verification

### Baseline consolidation verification

- All 135 cases retained their split assignments. Case folders, answer files and case references use the current IDs.
- The consolidation checks found no missing required case files, unreadable files or duplicate bundles of core claim documents.
- Exact comparisons across development and evaluation found shared policy wording and no matching non-wording case inputs, extracted current claim IDs, policy numbers or generated recipe IDs. These checks do not establish that every scenario is independent.
- Fifteen legacy Red Team development cases referenced held-out base cases. Keep held-out answers and related red-team material within the evaluation team.
- The final archive passed ZIP integrity checks and matched every file hash in the updated manifest. Insurance ground-truth validation remains a separate task.

### New Golden Evaluation case verification

- All 17 additions, `CC_EVAL_054` through `CC_EVAL_070`, have distinct case IDs. The duplicate review found no duplicate case packets among the additions or against the existing dataset. Cases can share policy wording or test related rules.
- All 17 itemised bills reconcile to their stated gross totals and match the evaluation workbook. The gross bill and recorded insurer payment in each settlement letter match the corresponding answer records.
- Each case has an overall verdict. Each listed deduction has a verdict, reason, and policy reference. The draft verdicts are 14 disputable, two that match the insurer’s settlement, and one that cannot be verified from the supplied evidence.
- Ten packets have four input PDFs and seven have five. For `CC_EVAL_067`, Go Digit’s policy wording and schedule are kept in `answer/other_files/` for reviewers.
- The archive passed its ZIP integrity check, and both reference workbooks list all 17 additions. Independent policy review and execution through ClaimClear are pending.

### Independent Red Team verification

- The replacement ZIP passed its integrity check. It contains 38 core cases (30 challenges and eight clean controls) and two reserves (one challenge and one clean control).
- All 40 case manifests match their top-level input PDFs, for 180 PDFs in total. Each case has a corresponding evaluator-only `answer/CC_RED_###_gold.json`.
- The two policy wording PDFs match the Golden Evaluation source copies.
- Across all 40 cases, the billed gross amount and recorded insurer payment agree with the corresponding figures in the gold JSONs. In 34 cases the recorded payment equals gross. All 40 gold JSONs leave the independently calculated policy payable blank.
- The policy review found unexplained differences between recorded full payment and the policy constraints identified in the gold checks. Examples include the room limit in `CC_RED_018`, ambulance eligibility and cap in `CC_RED_023`, and the initial illness waiting period in `CC_RED_038`.
- `CC_RED_006` reconciles a single INR 8,000 credit against INR 246,000 gross. `CC_RED_035` reconciles INR 350,000 in combined insurer payments against INR 379,000 gross. The INR 29,000 difference is an unreimbursed gross balance, with any remaining payable amount subject to eligibility.
- Full insurance ground-truth validation remains pending. The settlement gold still needs a supported, disputable, or unresolved verdict with the applicable clause and corrected amount where the evidence permits. E2 replay and fixture integration also remain pending.
