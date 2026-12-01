# Worksheet CC_DEV_008

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts from the documents
- Policy AS/2026/661794/75, individual, SI 3,00,000, CB 0, period 01/06/2026-31/05/2027, continuous since 01/06/2022.
- Admission 14/09/2026, discharge 18/09/2026 = 4 days = ICU 1 + room 3 (consistent). Lap cholecystectomy for cholelithiasis.
- Room 3 x 6,500; ICU 1 x 12,000. Bill total 119,710; other bill 04/09 USG 1,800; claimed 121,510.

## Eligibility checks
- Renewal with continuous cover since 01/06/2022; admission 14/09/2026 lies within the policy period 01/06/2026-31/05/2027 (Clause 2). 30-day (6.2), 24/48-month (6.3) and PED (6.1) waiting periods: gall bladder calculi 24-month wait (6.3 i.18) completed (>4 years).

## Limits (Clause 4.1(i), 4.1(ii))
- Room rent cap = min(2% x SI 300,000.00, 5,000) = 5,000.00 per day
- ICU cap = min(5% x SI 300,000.00, 10,000) = 10,000.00 per day
- Sum insured used for these % limits is the base SI in the schedule (Clause 3.47 defines SI separately from Cumulative Bonus).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- ICU rate 12,000 > cap 10,000: the excess is not paid, but an ICU above its limit does **not** trigger the proportionate deduction (2020 rule)
- Single private AC rate 6,500 > cap 5,000 -> ratio 5,000/6,500 = 0.769231
- Ratio applied = 0.769231, to hospital charges **except** medicines, consumables, implants and medical devices, diagnostics, ambulance and the room/ICU rent itself

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Surgical ICU - ICU rent | 12,000 | 1 d x 12,000; cap 10,000/day -> eligible 10,000 (excess 2,000) (4.1(ii)) | 10,000 |
| 2 | Single private AC - room rent | 19,500 | 3 d x 6,500; cap 5,000/day -> eligible 15,000 (excess 4,500) (4.1(i)) | 15,000 |
| 3 | Surgeon charges - Lap. cholecystectomy | 36,800 | payable; proportioned: -8,492 | 28,308 |
| 4 | Anaesthesia charges | 10,650 | payable; proportioned: -2,458 | 8,192 |
| 5 | Operation theatre rent | 13,850 | payable; proportioned: -3,196 | 10,654 |
| 6 | Physician visit charges | 3,900 | payable; proportioned: -900 | 3,000 |
| 7 | Laboratory & radiology | 6,300 | payable; diagnostics never cut (2020 rule) | 6,300 |
| 8 | Drugs & IV fluids | 8,900 | payable; medicines never cut (2020 rule) | 8,900 |
| 9 | Surgical consumables | 6,450 | payable; consumables never cut (2020 rule) | 6,450 |
| 10 | Gloves and masks | 750 | Not payable (List I (not payable)) | 0 |
| 11 | Mineral water | 160 | Not payable (List I (not payable)) | 0 |
| 12 | Admission kit | 450 | Not payable (List II (part of room charges)) | 0 |
| 13 | Ultrasound abdomen (2026-09-04, pre-hospitalisation bill) | 1,800 | payable; diagnostics never cut (2020 rule) | 1,800 |
| | **Total billed** | **1,21,510** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 6,500
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 1,360
3. Proportionate deduction (4.1 Note 2, 2020 rule): base 65,200 x (1 - 0.769231) = 15,046.15 -> 15,046
4. Admissible = 98,604
5. Co-payment 5% (9.3, on the admissible amount): 4,930
6. Sum insured available this policy year: 3,00,000 (SI 3,00,000 + CB 0 - earlier claims paid 0)
7. **Payable = 93,674**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 6,500 | matches | 6,500 | Room 3 x 1,500 + ICU 2,000 (Clause 4.1(i)/(ii)). |
| Less: Gloves and masks - List I (not payable) | 750 | matches | 750 | List I items 56, 60. |
| Less: Mineral water - List I (not payable) | 160 | matches | 160 | List I item 12. |
| Less: Admission kit - List II (part of room charges) | 450 | matches | 450 | List II item 27. |
| Less: Proportionate deduction (room category above eligibility) | 17,100 | disputable | 15,046 | Base 65,200 x (1 - 0.769231) under the 2020 rule; the insurer also cut medicines, which the rule never cuts |
| Less: Co-payment 5% | 4,828 | consequential | 4,930 | 5% of the admissible 98,604; method right, amount moved only because of the proportionate difference |

- Insurer paid: 91,722; policy payable: 93,674; difference: 1,952
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
