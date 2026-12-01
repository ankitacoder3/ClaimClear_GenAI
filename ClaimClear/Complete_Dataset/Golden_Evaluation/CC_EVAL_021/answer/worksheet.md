# Worksheet CC_EVAL_021

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts from the documents

- Family floater, SI 2,00,000, CB 0; renewal, continuous cover since 01-Jun-2023; policy year 01-Jun-2026 to 31-May-2027.
- Patient Imran P. Khan (son, 3); admitted 14-Aug-2026, discharged 18-Aug-2026 (4 days); community-acquired pneumonia; cashless.
- Bill grand total 82,120 = sum of line items.

## Admissibility

- Within policy period; continuous cover > 12 months so 30-day wait (cl. 6.2) not relevant; pneumonia is not a listed condition (cl. 6.3); no PED declared.
- In-patient stay of 4 days > 24 h (cl. 4.1 Note 1). Admissible.

## Limits (from Sum Insured, cl. 4.1)

- Sum insured 2,00,000; cumulative bonus 0.
- Room/boarding/nursing cap: min(2% x 2,00,000, 5,000) = 4,000 per day (cl. 4.1(i)).
- ICU/ICCU cap: min(5% x 2,00,000, 10,000) = 10,000 per day (cl. 4.1(ii)).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- Single room rate 5,000 > cap 4,000 -> ratio 4,000/5,000 = 0.800000
- Ratio applied = 0.800000, to hospital charges **except** medicines, consumables, implants and medical devices, diagnostics, ambulance and the room/ICU rent itself

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Single room - room rent | 20,000 | 4 d x 5,000; cap 4,000/day -> eligible 16,000 (excess 4,000) (4.1(i)) | 16,000 |
| 2 | Pulmonologist visits | 9,100 | payable; proportioned: -1,820 | 7,280 |
| 3 | Chest X-ray, CBC, cultures, ABG | 14,150 | payable; diagnostics never cut (2020 rule) | 14,150 |
| 4 | Antibiotics and pharmacy | 23,300 | payable; medicines never cut (2020 rule) | 23,300 |
| 5 | Consumables | 6,800 | payable; consumables never cut (2020 rule) | 6,800 |
| 6 | Oxygen charges | 7,850 | payable; proportioned: -1,570 | 6,280 |
| 7 | Urine bag | 180 | Not payable (List IV (part of cost of treatment)) | 0 |
| 8 | Attendant food | 380 | Not payable (List I (not payable)) | 0 |
| 9 | Discharge procedure charges | 360 | Not payable (List II (part of room charges)) | 0 |
| | **Total billed** | **82,120** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 4,000
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 920
3. Proportionate deduction (4.1 Note 2, 2020 rule): base 16,950 x (1 - 0.800000) = 3,390 -> 3,390
4. Admissible = 73,810
5. Co-payment 5% (9.3, on the admissible amount): 3,691
6. Sum insured available this policy year: 2,00,000 (SI 2,00,000 + CB 0 - earlier claims paid 0)
7. **Payable = 70,119**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 4,000 | matches | 4,000 | Cap 2% of 2,00,000 = 4,000/day; (5,000-4,000) x 4 days (cl. 4.1(i)). |
| Less: Urine bag - List IV (part of cost of treatment) | 180 | matches | 180 | Annexure A List IV item 18 (cl. 4.7). |
| Less: Attendant food - List I (not payable) | 380 | matches | 380 | Annexure A List I item 9 / 24 (cl. 4.7). |
| Less: Discharge procedure charges - List II (part of room charges) | 360 | matches | 360 | Annexure A List II item 30 (cl. 4.7). |
| Less: Proportionate deduction (room category above eligibility) | 8,050 | disputable | 3,390 | Base 16,950 x (1 - 0.800000) under the 2020 rule; the insurer also cut medicines, which the rule never cuts |
| Less: Co-payment 5% | 3,458 | consequential | 3,691 | 5% of the admissible 73,810; method right, amount moved only because of the proportionate difference |

- Insurer paid: 65,692; policy payable: 70,119; difference: 4,427
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
