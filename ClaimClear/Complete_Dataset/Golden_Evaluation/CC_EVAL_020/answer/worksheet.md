# Worksheet CC_EVAL_020

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts
- Individual renewal, period 1 May 2026 to 30 April 2027, continuous cover since 1 May 2020; SI Rs 3,00,000, CB 0; insured Priya D. Kulkarni, 66 F, no PED.
- Admitted 11 Oct 2026, discharged 15 Oct 2026 (2 ICU days + 2 room days); atrial fibrillation with fast ventricular rate; cashless.

## Eligibility
- Illness well after initial 30 days; not a specific-waiting condition; no PED declared. Admissible.

## Limits
- Sum insured Rs 3,00,000 + cumulative bonus Rs 0 = Rs 3,00,000 for the policy year (Cl. 2, 3.47).
- Room rent cap = min(2% x SI, Rs 5,000) = Rs 5,000 per day (Cl. 4.1(i)).
- ICU/ICCU cap = min(5% x SI, Rs 10,000) = Rs 10,000 per day (Cl. 4.1(ii)).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- Cardiac ICU rate 9,000 within cap 10,000: no trigger
- Single room rate 4,000 within cap 5,000: no trigger
- No room above its limit, so no proportionate deduction

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Cardiac ICU - ICU rent | 18,000 | 2 d x 9,000; cap 10,000/day -> eligible 18,000 (4.1(ii)) | 18,000 |
| 2 | Single room - room rent | 8,000 | 2 d x 4,000; cap 5,000/day -> eligible 8,000 (4.1(i)) | 8,000 |
| 3 | Cardiologist visits | 10,550 | payable | 10,550 |
| 4 | Echo, ECG, thyroid, troponin | 16,500 | payable; diagnostics never cut (2020 rule) | 16,500 |
| 5 | Pharmacy | 18,600 | payable; medicines never cut (2020 rule) | 18,600 |
| 6 | Consumables | 7,500 | payable; consumables never cut (2020 rule) | 7,500 |
| 7 | Gloves and masks | 870 | Not payable (List I (not payable)) | 0 |
| | **Total billed** | **80,020** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 0
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 870
3. Proportionate deduction: none
4. Admissible = 79,150
5. Co-payment 5% (9.3, on the admissible amount): 3,958
6. Sum insured available this policy year: 3,00,000 (SI 3,00,000 + CB 0 - earlier claims paid 0)
7. **Payable = 75,192**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 8,000 | disputable | 0 | ICU Rs 9,000/day is under the Rs 10,000 cap and room Rs 4,000/day under the Rs 5,000 cap (Cl. 4.1(i),(ii)) |
| Less: Gloves and masks - List I (not payable) | 870 | matches | 870 | Gloves List I item 56, mask List I item 60 (Cl. 4.7) |
| Less: Co-payment 5% | 3,558 | consequential | 3,958 | 5% of the admissible 79,150; method right, amount moved only because of the proportionate difference |

- Insurer paid: 67,592; policy payable: 75,192; difference: 7,600
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
