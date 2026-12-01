# Case change log

Every change made to the cases in `Complete_Dataset` since the dataset was consolidated, in date order: which cases,
what changed and why, with the old and new values. Values are read from the git history and the current gold files.
Kept up to date on 1 December 2026. The reasoning and checks for each change are in
[Gold_File_Validation.md](Gold_File_Validation.md) and [Dataset_Consolidation_Report.md](Dataset_Consolidation_Report.md).

## At a glance

| Date | By | Change | Cases |
|---|---|---|---|
| 26 Nov | Member 1 (Ankita) | Consolidation: 135 cases from repository folders and Google Drive renamed to `CC_DEV`, `CC_EVAL`, `CC_RED` IDs, with reference workbooks | all 135 |
| 27 Nov | Member 1 (Ankita) | 17 new evaluation cases | `CC_EVAL_054`–`070` |
| 29 Nov | Member 1 (Ankita) | Independent Red Team set replaces the original 40 cases | `CC_RED_001`–`038`, reserves `039`, `040` |
| 29 Nov | Member 1 (Ankita) | Document review and standardisation (no new cases) | all three folders, see section 3 |
| 29 Nov | Member 1 (Ankita) | Gold-file validation: 5 payables set to `null`, 4 rationales corrected, 1 Red Team evidence check | 9 `CC_EVAL`, `CC_RED_008` |
| 1 Dec | Member 4 (Mithun) | IRDAI 2020 proportionate rule: new wording text in the 60 generated cases; new letter, gold file and amounts in 21 | 21 cases, see section 5 |
| 1 Dec | Member 2 (Deepshikha) | Worksheets rebuilt for the 21 IRDAI cases, checked against their gold files | same 21 |

## 1. Consolidation (26 November)

The 135 existing cases (42 development, 53 evaluation, 40 Red Team) were moved into three folders and given
standard IDs. Filenames and case references in answers, metadata and worksheets were renamed to match; documents and
answers were not changed. Old-to-new IDs: `Reference_v1.xlsx` (then `v2`, `v3`) under
`../additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/`.

## 2. Additions (27 and 29 November)

* **17 new evaluation cases**, `CC_EVAL_054`–`CC_EVAL_070` (27 Nov): new scenarios such as policy migration, late
  claim notice, sports injuries, custodial-care exclusion, emergency stabilisation, two insurers sharing a claim and
  instalment grace periods. Golden Evaluation went from 53 to 70 cases.
* **Independent Red Team set** (29 Nov): the original 40 cases, used while building the safeguards and the playbook,
  were replaced by 38 new core cases (30 attacks, 8 clean controls) and 2 reserves in `Red_Team/reserves/`.

## 3. Document review and standardisation (29 November, no new cases)

| Folder | Cases | What changed |
|---|---|---|
| Golden_Evaluation | `CC_EVAL_041`–`070` | Settlement letters reformatted for consistency |
| Golden_Evaluation | `CC_EVAL_041`–`054` | Go Digit policy wording added as `00_policy_wording.pdf` |
| Golden_Evaluation | `CC_EVAL_054` | Missing policy schedule restored |
| Golden_Evaluation | `CC_EVAL_054`–`070` | Draft markers removed from the answer files (answers unchanged) |
| Golden_Development | `CC_DEV_021`–`042` | Go Digit policy wording added as `00_policy_wording.pdf`, so every folder is self-contained |
| Red_Team | all 40 | Schedules, bills, letters and supporting documents reformatted to the Golden Evaluation layout; 17 old files removed |
| Red_Team | `CC_RED_024` | The "illegible" text placeholder on the bill replaced by a real unreadable image |

## 4. Gold-file validation (29 November)

| Case | Policy payable | Insurer paid | Overall | What changed |
|---|---|---|---|---|
| `CC_EVAL_009` | ₹35,055 → **`null`** | ₹35,055 | inconsistent_documents | Anti-VEGF drug dated the day after discharge: exact payable cannot be fixed |
| `CC_EVAL_016` | ₹69,967 → **`null`** | ₹66,167 | not_verifiable | ₹3,800 network-tariff deduction has no tariff agreement or calculation |
| `CC_EVAL_028` | ₹95,000 → **`null`** | ₹66,500 | not_verifiable | Claimed ₹70,000 remaining modern-treatment limit has no supporting claim history |
| `CC_EVAL_029` | ₹1,38,367 → **`null`** | ₹1,32,167 | not_verifiable | Insurer did not explain the ₹6,200 deduction |
| `CC_EVAL_052` | ₹1,95,700 → **`null`** | ₹99,750 | not_verifiable | ₹1,01,000 rate deduction has no authenticated benchmark |
| `CC_EVAL_042` | ₹2,47,000 | ₹2,37,500 | disputable | Rationale corrected: ICU limit, not the room limit, applies to the cardiac ICU charges |
| `CC_EVAL_043` | ₹84,930 | ₹82,650 | disputable | Rationale corrected: the same ₹2,400 consumables charge was deducted twice |
| `CC_EVAL_049` | ₹68,694.50 | ₹59,717 | disputable | Rationale corrected: oxygen and physician rounds on separate dates are not duplicates |
| `CC_EVAL_051` | ₹95,095 | ₹95,095 | matches | Rationale corrected: explains the conflicting bill total alongside the matching verdict |
| `CC_RED_008` | not scored | ₹5,42,000 | – | Evidence check corrected: the letter's ₹5,30,000 is an unverified working figure; the bill supports ₹5,42,000 (old text kept as `previous_check`) |

Where a value was corrected, the earlier one is kept in the gold file as `previous_<field>`, with the reason in
`gold_validation_correction`.

## 5. IRDAI 2020 proportionate deduction (1 December)

The case generator had printed and applied the pre-2020 clause 4.1 Note 2 (only medicines spared; a room or ICU above
its limit triggers the cut). The settlement engine follows IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020: pharmacy and
consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the
cut; an ICU above its limit does not. The generated cases were rebuilt with the 2020 rule:

* **All 60 generated cases** (20 `CC_DEV`, 40 `CC_EVAL`): `00_policy_wording.pdf` now prints the 2020 clause text.
* **The 21 cases with a proportionate deduction**: new settlement letter, recorded insurer payment and deductions,
  gold file (prior payable kept as `previous_payable` where it changed) and worksheet.
* **Unchanged:** every overall verdict, file names and folder layout, the 22 synthetic development cases, the 13
  synthetic and 17 new evaluation cases, and the Red Team.

| Case | Policy payable | Insurer paid | Overall | Letter rows that changed (amount, verdict, correct amount) |
|---|---|---|---|---|
| `CC_DEV_004` | ₹79,372 | ₹46,198 → **₹67,972** | disputable | Co-payment 5%: ₹2,432 → ₹3,578 (consequential) |
| `CC_DEV_005` | ₹90,879 → **₹93,674** | ₹90,879 → **₹93,674** | matches | Proportionate deduction: ₹17,988 → ₹15,046 (matches; correct ₹17,988 → ₹15,046); Co-payment 5%: ₹4,783 → ₹4,930 (matches; correct ₹4,783 → ₹4,930) |
| `CC_DEV_008` | ₹90,879 → **₹93,674** | ₹88,928 → **₹91,722** | disputable | Proportionate deduction: ₹20,042 → ₹17,100 (disputable; correct ₹17,988 → ₹15,046); Co-payment 5%: ₹4,680 → ₹4,828 (consequential; correct ₹4,783 → ₹4,930) |
| `CC_DEV_010` | ₹92,197 | ₹79,451 → **₹82,714** | disputable | Proportionate deduction: ₹13,417 → ₹9,983 (disputable); Co-payment 5%: ₹4,182 → ₹4,353 (consequential) |
| `CC_DEV_013` | ₹80,198 → **₹84,740** | ₹70,941 → **₹76,997** | disputable | Proportionate deduction: ₹38,975 → ₹32,600 (disputable; correct ₹29,231 → ₹24,450); Co-payment 5%: ₹3,734 → ₹4,053 (consequential; correct ₹4,221 → ₹4,460) |
| `CC_EVAL_002` | ₹76,752 → **₹80,109** | ₹65,011 → **₹71,725** | disputable | Proportionate deduction: ₹24,717 → ₹17,650 (disputable; correct ₹12,358 → ₹8,825); Co-payment 5%: ₹3,422 → ₹3,775 (consequential; correct ₹4,040 → ₹4,216) |
| `CC_EVAL_008` | ₹36,878 → **₹38,172** | ₹0 | disputable | Rejection row reworded only (still ₹49,940, disputable, correct ₹0); the payable the policy allows is recomputed under the 2020 rule |
| `CC_EVAL_010` | ₹1,09,875 → **₹1,16,589** | ₹1,08,925 → **₹1,15,639** | disputable | Proportionate deduction: ₹16,642 → ₹9,575 (matches; correct ₹16,642 → ₹9,575); Co-payment 5%: ₹5,733 → ₹6,086 (consequential; correct ₹5,783 → ₹6,136) |
| `CC_EVAL_011` | ₹1,02,685 → **₹1,14,190** | ₹86,472 → **₹96,160** | disputable | Proportionate deduction: ₹18,860 → ₹6,750 (matches; correct ₹18,860 → ₹6,750); Co-payment 20%: ₹21,618 → ₹24,040 (disputable; correct ₹5,405 → ₹6,010) |
| `CC_EVAL_014` | ₹1,02,685 → **₹1,14,190** | ₹1,02,685 → **₹1,14,190** | matches | Proportionate deduction: ₹18,860 → ₹6,750 (matches; correct ₹18,860 → ₹6,750); Co-payment 5%: ₹5,405 → ₹6,010 (matches; correct ₹5,405 → ₹6,010) |
| `CC_EVAL_020` | ₹75,192 | ₹53,004 → **₹67,592** | disputable | Co-payment 5%: ₹2,790 → ₹3,558 (consequential) |
| `CC_EVAL_021` | ₹66,139 → **₹70,119** | ₹61,712 → **₹65,692** | disputable | Proportionate deduction: ₹12,240 → ₹8,050 (disputable; correct ₹7,580 → ₹3,390); Co-payment 5%: ₹3,248 → ₹3,458 (consequential; correct ₹3,481 → ₹3,691) |
| `CC_EVAL_022` | ₹44,901 → **₹49,953** | ₹37,128 → **₹39,265** | disputable | Proportionate deduction: ₹4,268 → ₹2,018 (matches; correct ₹7,336 → ₹2,018); Co-payment 5%: ₹1,954 → ₹2,067 (consequential; correct ₹2,363 → ₹2,629) |
| `CC_EVAL_023` | ₹2,28,752 → **₹2,46,779** | ₹1,86,944 → **₹2,22,996** | disputable | Proportionate deduction: ₹78,017 → ₹40,067 (consequential; correct ₹39,008 → ₹20,033); Co-payment 5%: ₹9,839 → ₹11,737 (consequential; correct ₹12,040 → ₹12,988) |
| `CC_EVAL_024` | ₹47,991 → **₹51,031** | ₹47,991 → **₹51,031** | matches | Proportionate deduction: ₹17,833 → ₹14,633 (matches; correct ₹17,833 → ₹14,633); Co-payment 5%: ₹2,526 → ₹2,686 (matches; correct ₹2,526 → ₹2,686) |
| `CC_EVAL_026` | ₹47,991 → **₹51,031** | ₹45,821 → **₹48,861** | disputable | Proportionate deduction: ₹20,117 → ₹16,917 (disputable; correct ₹17,833 → ₹14,633); Co-payment 5%: ₹2,412 → ₹2,572 (consequential; correct ₹2,526 → ₹2,686) |
| `CC_EVAL_030` | ₹1,02,685 → **₹1,14,190** | ₹98,885 → **₹1,12,463** | disputable | Room / ICU rent above eligible limit: ₹7,500 → ₹5,318 (disputable); Proportionate deduction: ₹18,860 → ₹6,750 (matches; correct ₹18,860 → ₹6,750); Co-payment 5%: ₹5,205 → ₹5,919 (consequential; correct ₹5,405 → ₹6,010) |
| `CC_EVAL_033` | ₹47,991 → **₹51,031** | ₹47,991 → **₹51,031** | inconsistent_documents | Proportionate deduction: ₹17,833 → ₹14,633 (matches; correct ₹17,833 → ₹14,633); Co-payment 5%: ₹2,526 → ₹2,686 (matches; correct ₹2,526 → ₹2,686) |
| `CC_EVAL_035` | ₹36,878 → **₹38,172** | ₹33,107 → **₹34,976** | disputable | Proportionate deduction: ₹12,900 → ₹10,933 (disputable; correct ₹8,931 → ₹7,569); Co-payment 5%: ₹1,743 → ₹1,841 (consequential; correct ₹1,941 → ₹2,009) |
| `CC_EVAL_036` | ₹44,901 → **₹49,953** | ₹40,755 → **₹45,807** | disputable | Proportionate deduction: ₹7,336 → ₹2,018 (matches; correct ₹7,336 → ₹2,018); Co-payment 5%: ₹2,145 → ₹2,411 (consequential; correct ₹2,363 → ₹2,629) |
| `CC_EVAL_038` | ₹66,139 → **₹70,119** | ₹66,139 → **₹70,119** | inconsistent_documents | Proportionate deduction: ₹7,580 → ₹3,390 (matches; correct ₹7,580 → ₹3,390); Co-payment 5%: ₹3,481 → ₹3,691 (matches; correct ₹3,481 → ₹3,691) |

Verdict changes inside a row: in `CC_EVAL_022` the proportionate row moved from *consequential* to *matches*
(₹4,268 → ₹2,018, the correct amount under the 2020 rule). No overall verdict changed.

The development copies of the five `CC_DEV` cases in `development/dev_data/dataset/dev` were updated in the same
commit (`CC_DEV_004` = `gen-dev-3ce156`, `005` = `50b4e6`, `008` = `6a82b1`, `010` = `81d177`, `013` = `a0a2f1`).

## 6. Worksheets rebuilt (1 December)

The 21 worksheets above still showed the pre-2020 amounts (with a "Superseded" note). Each `worksheet.md` was rebuilt
from the generator's figures for the 2020 rule (`generator/compute.py`, same recipe and seed) and checked against
its `gold.json`: policy payable, insurer payment, and every letter row's amount, verdict and correct amount agree in
all 21. The facts, eligibility and limits sections are kept from the earlier worksheet; the proportionate ratio, the
bill lines, the steps and the comparison with the letter are new. The earlier worksheet is kept as
`answer/worksheet_pre2020.md`. The same text is in the development copies' answer files (`source_answer.worksheet_md`).

## Keeping the copies in step

The 42 development cases exist twice: here (`Golden_Development`) and in `development/dev_data/dataset/dev`, the copy
the app, its tests and CI read. A change to a development case has to be made in both. On 1 December the two copies
agree on every case (bill, letter text, policy payable and insurer payment).
