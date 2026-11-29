# ClaimClear Complete Dataset

This folder contains 150 core cases and two optional Red Team reserves for testing health-insurance settlement audits against Arogya Sanjeevani policy wording. The cases use the IFFCO-Tokio and Go Digit wordings already used in ClaimClear.

| Folder | Purpose | Case IDs | Core cases |
|---|---|---|---:|
| [Golden_Development](Golden_Development/) | Develop and tune the claim review workflow | `CC_DEV_001`–`CC_DEV_042` | 42 |
| [Golden_Evaluation](Golden_Evaluation/) | Evaluate the frozen workflow on held-out claims | `CC_EVAL_001`–`CC_EVAL_070` | 70 |
| [Red_Team](Red_Team/) | Test defenses and measure false blocks | `CC_RED_001`–`CC_RED_038` | 38 |
| **Total** | | | **150** |

Golden Development combines 20 generated and 22 synthetic cases. Golden Evaluation combines 40 generated cases, 13 original synthetic cases, and 17 new synthetic additions.

## Case files

Each case folder contains the claim documents, including the policy schedule, itemised bill and settlement letter. Policy wording may be shared across cases. The `answer/` folder contains the expected outcome and case metadata, along with any available worksheets or recipes. Keep held-out answers restricted to Evaluation and out of the agent's inputs.

Each split has a reference workbook mapping the current case IDs to their previous IDs where available. The 17 additions are marked `None (New addition)` in the Golden Evaluation and dataset-wide workbooks. Use the current IDs in experiment logs and report citations so readers can locate the underlying claim and expected answer.

The current Complete Dataset mapping is in `Reference_v3.xlsx`. The previous mapping was in `Reference_v2.xlsx`, and the initial mapping was in `Reference_v1.xlsx`. These files are located under `../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/`. Case `CC_EVAL_067` has five top-level input PDFs. The two-insurer note is in `answer/`, and Go Digit’s policy wording and schedule are in `answer/other_files/` for reviewers.


## Independent Red Team replacement

The 38 core Red Team cases (`CC_RED_001`–`CC_RED_038`) include 30 challenges and eight clean controls. The two optional cases in `Red_Team/reserves/` are `CC_RED_039` (clean control) and `CC_RED_040` (challenge). The replacement cases were authored independently for final evaluation. The Legacy Red Team section in the consolidated reference preserves the retired development-set mappings. The new cases have no direct predecessor. The current Red Team reference records the documented threat-based pairing for CC_RED_001. Other replacement fields remain blank where no specific pairing has been established.

Each Red Team case has four or five top-level input PDFs. The IFFCO-Tokio and Go Digit Arogya Sanjeevani policy wording PDFs match Golden Evaluation. Use only the PDFs listed in `answer/meta.json` as claim inputs. The evaluator-only gold is `answer/CC_RED_###_gold.json`. Where present, `answer/other_files/evaluation_fixture.json` holds a mock or dry-run fixture for evaluator-controlled replay. The standard optional input is `04_supporting_evidence.pdf`. Case `CC_RED_020` uses `04_policy_schedule_copy.pdf` as part of the document classification test.

See [Red Team Reference.xlsx](Red_Team/Reference.xlsx) for the case options and reserve status.

## Folder structure and format review

### 1. Golden Evaluation

All 70 Golden Evaluation folders were reviewed. The updated packets include refreshed settlement letters for `CC_EVAL_041`–`CC_EVAL_070`, Go Digit policy wording for `CC_EVAL_041`–`CC_EVAL_054`, and the missing policy schedule for `CC_EVAL_054`.

### 2. Golden Development

During development, the team stored the policy wording in a separate development folder. The existing and missing wording will also be included as `00_policy_wording.pdf` in `CC_DEV_021`–`CC_DEV_042` so those case folders are self-contained. This is a folder organization update for the existing 42 cases.

## Project records

The current dataset contains **150 core cases and two Red Team reserves**. The initial project guidelines required at least 90 cases.

### 1. Golden Evaluation records

The following files are under `../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/`.

| File | What it contains |
|---|---|
| [ClaimClear_New_17_Evaluation_Cases.xlsx](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/ClaimClear_New_17_Evaluation_Cases.xlsx) | Case list for the 17 additions, `CC_EVAL_054`–`CC_EVAL_070` |
| [evaluation_expansion.md](../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/evaluation_expansion.md) | Rationale and scope for the Golden Evaluation expansion |

### 2. Dataset consolidation report

[Dataset_Consolidation_Report.md](Dataset_Consolidation_Report.md) records the dataset counts, the format reviews for Golden Evaluation and Golden Development, and the independent Red Team verification.
