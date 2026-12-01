# Worksheet CC_EVAL_035

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts from the documents

- Family floater, SI 3,00,000, CB 0; renewal, cover since 01/03/2024.
- Patient Farzana A. Nair (daughter, 8); 10-11/09/2026; recurrent chronic tonsillitis; tonsillectomy; reimbursement; total 49,940 = lines.

## Admissibility

- Tonsillectomy is a 24-month item (cl. 6.3(i) item 2); cover since 01/03/2024, 24 months completed 01/03/2026, before admission. Admissible.
- Tonsillectomy is a day-care procedure (Annexure C item 34), so the 24-hour rule does not bar it.

## Limits (from Sum Insured, cl. 4.1)

- Sum insured 3,00,000; cumulative bonus 0.
- Room/boarding/nursing cap: min(2% x 3,00,000, 5,000) = 5,000 per day (cl. 4.1(i)).
- ICU/ICCU cap: min(5% x 3,00,000, 10,000) = 10,000 per day (cl. 4.1(ii)).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- Single room rate 6,500 > cap 5,000 -> ratio 5,000/6,500 = 0.769231
- Ratio applied = 0.769231, to hospital charges **except** medicines, consumables, implants and medical devices, diagnostics, ambulance and the room/ICU rent itself

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Single room - room rent | 6,500 | 1 d x 6,500; cap 5,000/day -> eligible 5,000 (excess 1,500) (4.1(i)) | 5,000 |
| 2 | ENT surgeon fee | 18,050 | payable; proportioned: -4,165 | 13,885 |
| 3 | Anaesthetist fee | 6,550 | payable; proportioned: -1,512 | 5,038 |
| 4 | OT charges | 8,200 | payable; proportioned: -1,892 | 6,308 |
| 5 | Pharmacy | 4,050 | payable; medicines never cut (2020 rule) | 4,050 |
| 6 | Consumables | 3,400 | payable; consumables never cut (2020 rule) | 3,400 |
| 7 | Pre-op tests | 2,500 | payable; diagnostics never cut (2020 rule) | 2,500 |
| 8 | Gloves and masks | 690 | Not payable (List I (not payable)) | 0 |
| | **Total billed** | **49,940** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 1,500
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 690
3. Proportionate deduction (4.1 Note 2, 2020 rule): base 32,800 x (1 - 0.769231) = 7,569.23 -> 7,569
4. Admissible = 40,181
5. Co-payment 5% (9.3, on the admissible amount): 2,009
6. Sum insured available this policy year: 3,00,000 (SI 3,00,000 + CB 0 - earlier claims paid 0)
7. **Payable = 38,172**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 1,500 | matches | 1,500 | Cap 5,000/day; 6,500-5,000 for 1 day (cl. 4.1(i)). |
| Less: Gloves and masks - List I (not payable) | 690 | matches | 690 | Annexure A List I items 56, 60. |
| Less: Proportionate deduction (room category above eligibility) | 10,933 | disputable | 7,569 | Base 32,800 x (1 - 0.769231) under the 2020 rule; the insurer worked the ratio with a room rate of Rs 7,500, not the billed rate |
| Less: Co-payment 5% | 1,841 | consequential | 2,009 | 5% of the admissible 40,181; method right, amount moved only because of the proportionate difference |

- Insurer paid: 34,976; policy payable: 38,172; difference: 3,196
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
