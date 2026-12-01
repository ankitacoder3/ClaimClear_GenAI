# Worksheet CC_EVAL_010

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts
- Individual NEW policy, period 20-Jul-2026 to 19-Jul-2027, first inception 20-Jul-2026; SI Rs 3,00,000, CB 0; insured Naveen B. Sharma, 34 M, no PED.
- Admitted 05-Aug-2026, discharged 09-Aug-2026 (4 room days, single room Rs 6,000/day); closed fracture shaft of right tibia after a road traffic accident; ORIF with plate; reimbursement.

## Eligibility
- Admission is 16 days after first inception, inside the 30-day period, but Cl. 6.2(i) excepts claims arising from an accident; a road traffic accident fits Cl. 3.1. Admissible.
- Road ambulance payable up to Rs 2,000 per hospitalisation (Cl. 4.1.1(v)); the specific cover prevails over the generic "AMBULANCE" entry in List I item 67.

## Limits
- Sum insured Rs 3,00,000 + cumulative bonus Rs 0 = Rs 3,00,000 for the policy year (Cl. 2, 3.47).
- Room rent cap = min(2% x SI, Rs 5,000) = Rs 5,000 per day (Cl. 4.1(i)).
- ICU/ICCU cap = min(5% x SI, Rs 10,000) = Rs 10,000 per day (Cl. 4.1(ii)).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- Single room rate 6,000 > cap 5,000 -> ratio 5,000/6,000 = 0.833333
- Ratio applied = 0.833333, to hospital charges **except** medicines, consumables, implants and medical devices, diagnostics, ambulance and the room/ICU rent itself

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Single room - room rent | 24,000 | 4 d x 6,000; cap 5,000/day -> eligible 20,000 (excess 4,000) (4.1(i)) | 20,000 |
| 2 | Orthopaedic surgeon fee | 29,450 | payable; proportioned: -4,908 | 24,542 |
| 3 | Anaesthetist fee | 9,450 | payable; proportioned: -1,575 | 7,875 |
| 4 | OT charges | 18,550 | payable; proportioned: -3,092 | 15,458 |
| 5 | LCP plate and screws | 27,300 | payable; implants / medical devices never cut (2020 rule) | 27,300 |
| 6 | X-rays, CT, blood work | 7,350 | payable; diagnostics never cut (2020 rule) | 7,350 |
| 7 | Pharmacy | 10,450 | payable; medicines never cut (2020 rule) | 10,450 |
| 8 | Consumables | 7,750 | payable; consumables never cut (2020 rule) | 7,750 |
| 9 | Road ambulance | 3,500 | ambulance above limit 2,000: -1,500; payable; ambulance never cut (2020 rule) | 2,000 |
| 10 | Crepe bandage | 450 | Not payable (List I (not payable)) | 0 |
| 11 | Splint | 1,200 | Not payable (List I (not payable)) | 0 |
| | **Total billed** | **1,39,450** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 4,000
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 1,650
3. Proportionate deduction (4.1 Note 2, 2020 rule): base 57,450 x (1 - 0.833333) = 9,575 -> 9,575
4. Ambulance above limit (4.1.1(v)): 1,500
5. Admissible = 1,22,725
6. Co-payment 5% (9.3, on the admissible amount): 6,136
7. Sum insured available this policy year: 3,00,000 (SI 3,00,000 + CB 0 - earlier claims paid 0)
8. **Payable = 1,16,589**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 5,000 | disputable | 4,000 | Room Rs 6,000 vs cap Rs 5,000 x 4 days = Rs 4,000 (Cl. 4.1(i)) |
| Less: Crepe bandage - List I (not payable) | 450 | matches | 450 | Annexure A List I item 16 (Cl. 4.7) |
| Less: Splint - List I (not payable) | 1,200 | matches | 1,200 | Annexure A List I item 43 (Cl. 4.7) |
| Less: Proportionate deduction (room category above eligibility) | 9,575 | matches | 9,575 | Base 57,450 x (1 - 0.833333) under the 2020 rule |
| Less: Ambulance charges above limit | 1,500 | matches | 1,500 | Road ambulance Rs 3,500 capped at Rs 2,000 (Cl. 4.1.1(v)) |
| Less: Co-payment 5% | 6,086 | consequential | 6,136 | 5% of the admissible 1,22,725; method right, amount moved only because of the proportionate difference |

- Insurer paid: 1,15,639; policy payable: 1,16,589; difference: 950
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
