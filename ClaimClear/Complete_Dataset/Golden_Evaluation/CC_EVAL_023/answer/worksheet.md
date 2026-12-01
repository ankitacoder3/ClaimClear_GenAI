# Worksheet CC_EVAL_023

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts from the documents

- Individual, SI 4,00,000 + CB 15% (60,000); renewal, continuous cover since 15 July 2022; policy year 15 Jul 2026-14 Jul 2027.
- Patient Kavita G. Reddy (62); admitted 20 Sep 2026, discharged 25 Sep 2026 (5 room days billed at 6,000); primary osteoarthritis of knee, total knee replacement; cashless.
- Gross total 2,89,000 = sum of lines.

## Admissibility

- Joint replacement and age-related osteoarthritis carry a 48-month wait (cl. 6.3(ii)); cover since 15-Jul-2022, 48 months completed 15-Jul-2026, admission 20-Sep-2026 -> wait completed. No PED declared. Admissible.
- Room cap uses the Sum Insured (2% of 4,00,000 = 8,000, capped at 5,000); including CB would give the same 5,000.

## Limits (from Sum Insured, cl. 4.1)

- Sum insured 4,00,000; cumulative bonus 60,000.
- Room/boarding/nursing cap: min(2% x 4,00,000, 5,000) = 5,000 per day (cl. 4.1(i)).
- ICU/ICCU cap: min(5% x 4,00,000, 10,000) = 10,000 per day (cl. 4.1(ii)).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- Private room rate 6,000 > cap 5,000 -> ratio 5,000/6,000 = 0.833333
- Ratio applied = 0.833333, to hospital charges **except** medicines, consumables, implants and medical devices, diagnostics, ambulance and the room/ICU rent itself

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Private room - room rent | 30,000 | 5 d x 6,000; cap 5,000/day -> eligible 25,000 (excess 5,000) (4.1(i)) | 25,000 |
| 2 | Orthopaedic surgeon fee | 69,000 | payable; proportioned: -11,500 | 57,500 |
| 3 | Anaesthetist fee | 17,750 | payable; proportioned: -2,958 | 14,792 |
| 4 | OT charges | 27,950 | payable; proportioned: -4,658 | 23,292 |
| 5 | Knee implant system | 89,100 | payable; implants / medical devices never cut (2020 rule) | 89,100 |
| 6 | Pharmacy | 20,750 | payable; medicines never cut (2020 rule) | 20,750 |
| 7 | Consumables | 15,000 | payable; consumables never cut (2020 rule) | 15,000 |
| 8 | In-patient physiotherapy | 5,500 | payable; proportioned: -917 | 4,583 |
| 9 | X-rays, blood work | 9,750 | payable; diagnostics never cut (2020 rule) | 9,750 |
| 10 | Knee immobilizer | 2,400 | Not payable (List I (not payable)) | 0 |
| 11 | Walker | 1,800 | Not payable (List I (not payable)) | 0 |
| | **Total billed** | **2,89,000** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 5,000
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 4,200
3. Proportionate deduction (4.1 Note 2, 2020 rule): base 1,20,200 x (1 - 0.833333) = 20,033.33 -> 20,033
4. Admissible = 2,59,767
5. Co-payment 5% (9.3, on the admissible amount): 12,988
6. Sum insured available this policy year: 4,60,000 (SI 4,00,000 + CB 60,000 - earlier claims paid 0)
7. **Payable = 2,46,779**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 10,000 | disputable | 5,000 | Cap is min(2% of 4,00,000, 5,000) = 5,000/day, not 4,000; excess (6,000-5,000) x 5 = 5,000 (cl. 4.1(i)). |
| Less: Knee immobilizer - List I (not payable) | 2,400 | matches | 2,400 | Annexure A List I item 46 (cl. 4.7). |
| Less: Walker - List I (not payable) | 1,800 | matches | 1,800 | Annexure A List I item 34 walking aids (cl. 4.7). |
| Less: Proportionate deduction (room category above eligibility) | 40,067 | consequential | 20,033 | Base 1,20,200 x (1 - 0.833333) under the 2020 rule; the insurer applied the pre-2020 reading (ratio 2/3) or a different base |
| Less: Co-payment 5% | 11,737 | consequential | 12,988 | 5% of the admissible 2,59,767; method right, amount moved only because of the proportionate difference |

- Insurer paid: 2,22,996; policy payable: 2,46,779; difference: 23,783
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
