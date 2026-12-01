# Worksheet CC_EVAL_030

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts from the documents

- Family floater, SI 3,00,000, CB 0; renewal, cover since 1 April 2022.
- Patient Meera G. Patil (44); 8-11 Sep 2026; leiomyoma with menorrhagia; total laparoscopic hysterectomy; HDU 1 day at 12,500, private room 2 days at 5,500; reimbursement; total 1,31,700 = lines.

## Admissibility

- Hysterectomy and benign tumours are 24-month items (cl. 6.3(i) items 6, 7); cover since April 2022 -> completed. Admissible.
- HDU treated as ICU/ICCU-level care (cl. 3.25 definition: constant supervision, continuous monitoring); ICU cap min(15,000, 10,000) = 10,000; room cap 5,000.
- Both over caps: ICU ratio 10,000/12,500 = 0.8, room ratio 5,000/5,500 = 0.909; lower ratio 0.8 applied (DECISIONS 2).

## Limits (from Sum Insured, cl. 4.1)

- Sum insured 3,00,000; cumulative bonus 0.
- Room/boarding/nursing cap: min(2% x 3,00,000, 5,000) = 5,000 per day (cl. 4.1(i)).
- ICU/ICCU cap: min(5% x 3,00,000, 10,000) = 10,000 per day (cl. 4.1(ii)).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- ICU rate 12,500 > cap 10,000: the excess is not paid, but an ICU above its limit does **not** trigger the proportionate deduction (2020 rule)
- Private room rate 5,500 > cap 5,000 -> ratio 5,000/5,500 = 0.909091
- Ratio applied = 0.909091, to hospital charges **except** medicines, consumables, implants and medical devices, diagnostics, ambulance and the room/ICU rent itself

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | High dependency unit - ICU rent | 12,500 | 1 d x 12,500; cap 10,000/day -> eligible 10,000 (excess 2,500) (4.1(ii)) | 10,000 |
| 2 | Private room - room rent | 11,000 | 2 d x 5,500; cap 5,000/day -> eligible 10,000 (excess 1,000) (4.1(i)) | 10,000 |
| 3 | Gynaecologist surgeon fee | 44,400 | payable; proportioned: -4,036 | 40,364 |
| 4 | Anaesthetist fee | 11,000 | payable; proportioned: -1,000 | 10,000 |
| 5 | OT charges | 18,850 | payable; proportioned: -1,714 | 17,136 |
| 6 | Pelvic USG, blood work, histopathology | 11,150 | payable; diagnostics never cut (2020 rule) | 11,150 |
| 7 | Pharmacy | 12,650 | payable; medicines never cut (2020 rule) | 12,650 |
| 8 | Consumables | 8,900 | payable; consumables never cut (2020 rule) | 8,900 |
| 9 | Gauze and cotton | 900 | Not payable (List III (part of procedure charges)) | 0 |
| 10 | Sanitary pads | 350 | Not payable (List I (not payable)) | 0 |
| | **Total billed** | **1,31,700** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 3,500
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 1,250
3. Proportionate deduction (4.1 Note 2, 2020 rule): base 74,250 x (1 - 0.909091) = 6,750 -> 6,750
4. Admissible = 1,20,200
5. Co-payment 5% (9.3, on the admissible amount): 6,010
6. Sum insured available this policy year: 3,00,000 (SI 3,00,000 + CB 0 - earlier claims paid 0)
7. **Payable = 1,14,190**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 5,318 | disputable | 3,500 | As worked above |
| Less: Gauze and cotton - List III (part of procedure charges) | 900 | matches | 900 | Annexure A List III items 8, 18. |
| Less: Sanitary pads - List I (not payable) | 350 | matches | 350 | Annexure A List I item 13. |
| Less: Proportionate deduction (room category above eligibility) | 6,750 | matches | 6,750 | Base 74,250 x (1 - 0.909091) under the 2020 rule |
| Less: Co-payment 5% | 5,919 | consequential | 6,010 | 5% of the admissible 1,20,200; method right, amount moved only because of the proportionate difference |

- Insurer paid: 1,12,463; policy payable: 1,14,190; difference: 1,727
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
