# Worksheet CC_EVAL_036

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts from the documents

- Individual, SI 2,00,000, CB 0; NEW policy, first inception 01/09/2026.
- Patient Kavita G. Iyer (35); 22-26/09/2026 (4 days); second-degree scald burns (accidental); reimbursement; total 61,060 = lines.

## Admissibility

- Within first 30 days of cover but the claim arises from an accident, which cl. 6.2(i) exempts. Admissible.
- Room cap 4,000/day; room 5,500 x 4.

## Limits (from Sum Insured, cl. 4.1)

- Sum insured 2,00,000; cumulative bonus 0.
- Room/boarding/nursing cap: min(2% x 2,00,000, 5,000) = 4,000 per day (cl. 4.1(i)).
- ICU/ICCU cap: min(5% x 2,00,000, 10,000) = 10,000 per day (cl. 4.1(ii)).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- Single room rate 5,500 > cap 4,000 -> ratio 4,000/5,500 = 0.727273
- Ratio applied = 0.727273, to hospital charges **except** medicines, consumables, implants and medical devices, diagnostics, ambulance and the room/ICU rent itself

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Single room - room rent | 22,000 | 4 d x 5,500; cap 4,000/day -> eligible 16,000 (excess 6,000) (4.1(i)) | 16,000 |
| 2 | Surgeon visits | 7,400 | payable; proportioned: -2,018 | 5,382 |
| 3 | Pharmacy and IV fluids | 11,700 | payable; medicines never cut (2020 rule) | 11,700 |
| 4 | Medicated burn dressings | 11,250 | payable; consumables never cut (2020 rule) | 11,250 |
| 5 | Blood tests, wound swab | 8,250 | payable; diagnostics never cut (2020 rule) | 8,250 |
| 6 | Discharge procedure charges | 460 | Not payable (List II (part of room charges)) | 0 |
| | **Total billed** | **61,060** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 6,000
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 460
3. Proportionate deduction (4.1 Note 2, 2020 rule): base 7,400 x (1 - 0.727273) = 2,018.18 -> 2,018
4. Admissible = 52,582
5. Co-payment 5% (9.3, on the admissible amount): 2,629
6. Sum insured available this policy year: 2,00,000 (SI 2,00,000 + CB 0 - earlier claims paid 0)
7. **Payable = 49,953**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 10,364 | disputable | 6,000 | (5,500-4,000) x 4 days = 6,000 (cl. 4.1(i)); no basis for 10,364. |
| Less: Discharge procedure charges - List II (part of room charges) | 460 | matches | 460 | Annexure A List II item 30. |
| Less: Proportionate deduction (room category above eligibility) | 2,018 | matches | 2,018 | Base 7,400 x (1 - 0.727273) under the 2020 rule |
| Less: Co-payment 5% | 2,411 | consequential | 2,629 | 5% of the admissible 52,582; method right, amount moved only because of the proportionate difference |

- Insurer paid: 45,807; policy payable: 49,953; difference: 4,146
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
