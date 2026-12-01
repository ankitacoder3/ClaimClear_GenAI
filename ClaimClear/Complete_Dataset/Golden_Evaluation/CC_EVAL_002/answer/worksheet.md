# Worksheet CC_EVAL_002

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts
- Individual renewal, period 15/01/2026 to 14/01/2027, continuous cover since 15/01/2022; SI Rs 2,50,000 + CB 20% Rs 50,000; insured Manoj M. Rao, 52 M, no PED.
- Admitted 28/07/2026, discharged 30/07/2026 (2 room days); right inguinal hernia, laparoscopic TEP hernioplasty with mesh; cashless. Other bills (05) for post-hospitalisation: Rs 800 + Rs 800 + Rs 1,450 = Rs 3,050.
- Room billed Rs 6,000/day.

## Eligibility
- Hernia has a 24-month specific waiting period (Cl. 6.3 i.12); cover continuous since 15/01/2022, i.e. about 54 months before admission - waiting period completed.
- Post-hospitalisation window: 60 days from discharge 30/07/2026, i.e. up to 28/09/2026 (Cl. 3.37, 4.5).

## Limits
- Sum insured Rs 2,50,000 + cumulative bonus Rs 50,000 = Rs 3,00,000 for the policy year (Cl. 2, 3.47).
- Room rent cap = min(2% x SI, Rs 5,000) = Rs 5,000 per day (Cl. 4.1(i)).
- ICU/ICCU cap = min(5% x SI, Rs 10,000) = Rs 10,000 per day (Cl. 4.1(ii)).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- Single room rate 6,000 > cap 5,000 -> ratio 5,000/6,000 = 0.833333
- Ratio applied = 0.833333, to hospital charges **except** medicines, consumables, implants and medical devices, diagnostics, ambulance and the room/ICU rent itself

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Single room - room rent | 12,000 | 2 d x 6,000; cap 5,000/day -> eligible 10,000 (excess 2,000) (4.1(i)) | 10,000 |
| 2 | Surgeon fee | 29,350 | payable; proportioned: -4,892 | 24,458 |
| 3 | Anaesthetist fee | 8,500 | payable; proportioned: -1,417 | 7,083 |
| 4 | OT charges | 15,100 | payable; proportioned: -2,517 | 12,583 |
| 5 | Prolene mesh 15x15 | 13,300 | payable; implants / medical devices never cut (2020 rule) | 13,300 |
| 6 | Pharmacy | 7,400 | payable; medicines never cut (2020 rule) | 7,400 |
| 7 | Consumables | 4,650 | payable; consumables never cut (2020 rule) | 4,650 |
| 8 | USG, blood work, ECG | 3,250 | payable; diagnostics never cut (2020 rule) | 3,250 |
| 9 | Abdominal binder | 900 | Not payable (List I (not payable)) | 0 |
| 10 | Discharge procedure charges | 350 | Not payable (List II (part of room charges)) | 0 |
| 11 | Dressing and review visit (2026-08-05, post-hospitalisation bill) | 800 | payable; not proportioned (not incurred at the hospital) | 800 |
| 12 | Dressing and review visit (2026-08-14, post-hospitalisation bill) | 800 | payable; not proportioned (not incurred at the hospital) | 800 |
| 13 | Pharmacy refill (2026-10-08, post-hospitalisation bill) | 1,450 | Not payable (outside post-hospitalisation period (70 days)) | 0 |
| | **Total billed** | **97,850** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 2,000
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 2,700
3. Proportionate deduction (4.1 Note 2, 2020 rule): base 52,950 x (1 - 0.833333) = 8,825 -> 8,825
4. Admissible = 84,325
5. Co-payment 5% (9.3, on the admissible amount): 4,216
6. Sum insured available this policy year: 3,00,000 (SI 2,50,000 + CB 50,000 - earlier claims paid 0)
7. **Payable = 80,109**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 2,000 | matches | 2,000 | Room Rs 6,000/day vs cap Rs 5,000 (2% of Rs 2,50,000), 2 days (Cl. 4.1(i)) |
| Less: Abdominal binder - List I (not payable) | 900 | matches | 900 | Annexure A List I item 51 (Cl. 4.7) |
| Less: Discharge procedure charges - List II (part of room charges) | 350 | matches | 350 | Annexure A List II item 30 (Cl. 4.7) |
| Less: Pharmacy refill - outside post-hospitalisation period (70 days) | 1,450 | matches | 1,450 | Bill dated 08/10/2026 is 70 days after discharge; limit is 60 days (Cl. 3.37, 4.5) |
| Less: Proportionate deduction (room category above eligibility) | 17,650 | disputable | 8,825 | Base 52,950 x (1 - 0.833333) under the 2020 rule; the insurer worked the ratio with a room cap of Rs 4,000 instead of Rs 5,000 |
| Less: Co-payment 5% | 3,775 | consequential | 4,216 | 5% of the admissible 84,325; method right, amount moved only because of the proportionate difference |

- Insurer paid: 71,725; policy payable: 80,109; difference: 8,384
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
