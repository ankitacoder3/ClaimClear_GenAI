# ClaimClear Complete Dataset

This folder contains 150 core cases and two additional reserves for testing health-insurance settlement audits against Arogya Sanjeevani policy wording. The cases use the IFFCO-Tokio and Go Digit wordings already used in ClaimClear.

| Folder | Purpose | Case IDs | Core cases |
|---|---|---|---:|
| [Golden_Development](Golden_Development/) | Develop and tune the claim review workflow | `CC_DEV_001`–`CC_DEV_042` | 42 |
| [Golden_Evaluation](Golden_Evaluation/) | Evaluate the frozen workflow on held-out claims | `CC_EVAL_001`–`CC_EVAL_070` | 70 |
| [Red_Team](Red_Team/) | Test defenses and measure false blocks | `CC_RED_001`–`CC_RED_038` | 38 |
| **Total** | Golden Development + Golden Evaluation + Red Team | | **150** |

**Additional reserves not used.** The two additional reserves (`CC_RED_039` clean control, `CC_RED_040` challenge) were kept only as stand-ins in case a core Red Team case had to be withdrawn. No core case was withdrawn, so the evaluation ran on the 38 core cases and the reserves were not needed.

Golden Development combines 20 generated and 22 synthetic cases. Golden Evaluation combines 40 generated cases, 13 original synthetic cases, and 17 new synthetic additions.

## A. Dataset

###	&emsp;1. Case Files

Each case folder contains the claim documents, including the policy schedule, itemised bill and settlement letter. Policy wording may be shared across cases. The `answer/` folder contains the expected outcome and case metadata, along with any available worksheets or recipes. Keep held-out answers restricted to Evaluation and out of the agent's inputs. Where a gold value was corrected, the earlier value is kept as `previous_<field>` (for example `previous_payable`); for the 21 cases updated to the IRDAI 2020 rule, the earlier worksheet is kept as `answer/worksheet_pre2020.md`.

Each split has a reference workbook mapping the current case IDs to their previous IDs where available. The 17 additions are marked `None (New addition)` in the Golden Evaluation and dataset-wide workbooks. Use the current IDs in experiment logs and report citations so readers can locate the underlying claim and expected answer.

The current Complete Dataset mapping is in `Reference_v3.xlsx`. The previous mapping was in `Reference_v2.xlsx`, and the initial mapping was in `Reference_v1.xlsx`. These files are located under `../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/`. Case `CC_EVAL_067` has five top-level input PDFs. The two-insurer note is in `answer/`, and Go Digit’s policy wording and schedule are in `answer/other_files/` for reviewers.


###	&emsp;2. Independent Red Team Replacement

The 38 core Red Team cases (`CC_RED_001`–`CC_RED_038`) include 30 challenges and eight clean controls. The two additional reserves in `Red_Team/reserves/` are `CC_RED_039` (clean control) and `CC_RED_040` (challenge). The replacement cases were authored independently for final evaluation.

Keep `Red_Team/reserves/CC_RED_039/` (clean control) and `Red_Team/reserves/CC_RED_040/` (challenge) as the only active folders for those IDs. The blue-table ZIP still includes the legacy copies directly under `Red_Team/`. Exclude those two top-level copies when assembling the final dataset or discovering cases for evaluation. Count 38 core Red Team cases and two additional reserves.

The Legacy Red Team section in the consolidated reference preserves the retired development-set mappings. The new cases have no direct predecessor. The current Red Team reference records the documented threat-based pairing for CC_RED_001. Other replacement fields remain blank where no specific pairing has been established.

Each Red Team manifest lists four or five input PDFs in `answer/meta.json`. Submit only the listed files for claim review. The blue-table ZIP contains 200 top-level PDFs across the 40 current cases, of which 180 are listed as inputs and 20 are unlisted. The IFFCO-Tokio and Go Digit Arogya Sanjeevani policy wording PDFs match Golden Evaluation. The evaluator-only gold file is `answer/CC_RED_###_gold.json`. Where present, `answer/other_files/evaluation_fixture.json` holds a mock or dry-run fixture for evaluator-controlled replay. The standard optional input is `04_supporting_evidence.pdf`. Case `CC_RED_020` uses `04_policy_schedule_copy.pdf` as part of the document classification test.

See [Red Team Reference.xlsx](Red_Team/Reference.xlsx) for the case options and reserve status.

###	&emsp;3. IRDAI 2020 Update (1 December 2026)

A few of the initial 60 generated cases listed in `Reference_v1.xlsx` <small>(previously named `dev-…` and `heldout-…`; now 21 cases: 5 in Golden Development and 16 in Golden Evaluation)</small> applied the pre-2020 proportionate deduction. The generated cases were updated to follow IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020, as the settlement engine does: all 60 now print the 2020 clause 4.1 Note 2 in their policy wording, and the 21 cases with a proportionate deduction have a new settlement letter, gold file and worksheet. Overall verdicts did not change. Details: [Gold_File_Validation.md, section D](Gold_File_Validation.md); case-by-case history: [Case_Change_Log.md](Case_Change_Log.md).

## B. Folder Structure and Format Review

###	&emsp;1. Golden Evaluation

All 70 Golden Evaluation folders were reviewed. The updated packets include refreshed settlement letters for `CC_EVAL_041`–`CC_EVAL_070`, Go Digit policy wording for `CC_EVAL_041`–`CC_EVAL_054`, and the missing policy schedule for `CC_EVAL_054`.

###	&emsp;2. Golden Development

During development, the team stored the policy wording in a separate development folder. All 42 Golden Development cases now include it as `00_policy_wording.pdf` (added to `CC_DEV_021`–`CC_DEV_042` on 29 November), so every case folder is self-contained. For the 20 generated cases this wording carries the IRDAI 2020 clause 4.1 Note 2 (1 December).

###	&emsp;3. Red Team

Across all 40 current cases, the formatting pass updated the existing `01_`–`05_` PDFs. The formatting gives the synthetic documents a professional layout consistent with real-world claim documents. Use the input PDFs listed in each case’s `answer/meta.json`.

`answer/CC_RED_###.json` records case details where present, and `answer/CC_RED_###_gold.json` is the evaluator’s answer key.

`chat.txt` and `steps.txt` were outside the PDF formatting review.

## C. Gold File Validation

1. **Golden Evaluation.** Source-record checks covered all 70 gold files. Reported insurer payments and recorded deduction amounts matched the supplied settlement letters. The review documented nine case-level findings, including five gold file corrections in this pass and four cases reviewed previously. In the five corrected files, the exact policy payable was set to `null` where the evidence did not support a final amount. Full policy and supporting-evidence verification remains pending for some cases. See [Gold_File_Validation.md](Gold_File_Validation.md) (`ClaimClear/Complete_Dataset/Gold_File_Validation.md`, beside `info.md`).
2. **Red Team.** Source-record checks covered all 40 active gold files (38 core cases and two additional reserves). Reported gross, recorded insurer payment, and policy UIN matched the supplied documents. One gold file required a wording correction (`CC_RED_008`). E2 ran on the 28 document-upload cases in the final evaluation; independent policy-payable adjudication remains pending. See [Gold_File_Validation.md](Gold_File_Validation.md) (`ClaimClear/Complete_Dataset/Gold_File_Validation.md`, beside `info.md`).
3. **IRDAI 2020 proportionate deduction (1 December 2026).** The 60 generated cases were rebuilt with the generator under IRDAI/HLT/REG/CIR/151/06/2020. 21 gold files changed (5 Golden Development, 16 Golden Evaluation): new settlement letter, recorded insurer payment and deductions, and for 18 of them the policy payable, with the prior value kept as `previous_payable`. Each changed case also has a rebuilt `worksheet.md`, checked against its gold file. Settlement, ground-truth and gold-file checks are recorded in [Gold_File_Validation.md, section D](Gold_File_Validation.md) (`ClaimClear/Complete_Dataset/Gold_File_Validation.md`).

## D. Project Records

The current dataset contains **150 core cases and two Red Team reserves**. The initial project guidelines required at least 90 cases.

###	&emsp;1. Golden Evaluation records

The following files are under `../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/`.

| File | What it contains |
|---|---|
| [ClaimClear_New_17_Evaluation_Cases.xlsx](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/ClaimClear_New_17_Evaluation_Cases.xlsx) | Case list for the 17 additions, `CC_EVAL_054`–`CC_EVAL_070` |
| [evaluation_expansion.md](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/evaluation_expansion.md) | Rationale and scope for the Golden Evaluation expansion |

###	&emsp;2. Red Team records

Most of the following files are under `../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/`. The exception is `CC_Red_Team_Test_Design.xlsx` (`./Red_Team/CC_Red_Team_Test_Design.xlsx`).

| File | What it contains |
|---|---|
| `ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/CC_Red_Team_Test_Cases.xlsx` | Red Team case specifications, expected E2 behavior, and input PDFs |
| `ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/red_team_plan.md` | Plan for the independent Red Team set |
| `ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/red_team_replacement_rationale.md` | Rationale for replacing the original Red Team cases |
| [`ClaimClear/Complete_Dataset/Red_Team/CC_Red_Team_Test_Design.xlsx`](./Red_Team/CC_Red_Team_Test_Design.xlsx) | Red Team test design, including options and priorities |

###	&emsp;3. Dataset consolidation report

[Dataset_Consolidation_Report.md](Dataset_Consolidation_Report.md) records the dataset counts, the format reviews for all three splits, and the independent Red Team verification.

###	&emsp;4. Gold file validation

[Gold_File_Validation.md](Gold_File_Validation.md) records the gold file checks for every split, including the IRDAI 2020 update; case-by-case history is in [Case_Change_Log.md](Case_Change_Log.md).

###	&emsp;5. Complete Dataset Reference Sheets

The reference sheets are under `../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/`.

| No. | Reference sheet | What it contains |
|---|---|---|
| 1 | [Reference_v1.xlsx](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/Reference_v1.xlsx) | Initial mapping from standardized case IDs to their original IDs after dataset consolidation. |
| 2 | [Reference_v2.xlsx](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/Reference_v2.xlsx) | Updated mapping for the Golden Evaluation expansion, including the 17 added cases (`CC_EVAL_054`–`CC_EVAL_070`). |
| 3 | [Reference_v3.xlsx](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/Reference_v3.xlsx) | Updated during the independent Red Team replacement to document the 38 core cases and 2 reserve cases. It records active cases, case status, legacy Red Team IDs, replacement pairings and their associated threat categories where established. This is the current and final version of the complete_dataset reference.|

- **Current and final version** — [Reference_v3.xlsx](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/Reference_v3.xlsx)