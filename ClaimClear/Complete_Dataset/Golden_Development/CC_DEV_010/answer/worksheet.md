# Worksheet CC_DEV_010

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts from the documents
- Policy AS/2026/320305/49 (Imran S. Khan), individual, SI 2,50,000, CB 0, period 10-Jan-2026 to 09-Jan-2027, continuous since 10-Jan-2022.
- Admission 20-Aug-2026, discharge 22-Aug-2026 = 2 days, 2 room-days billed. Right inguinal hernia, lap TEP with mesh.

## Eligibility checks
- Renewal with continuous cover since 10-Jan-2022; admission 20-Aug-2026 lies within the policy period 10-Jan-2026 to 09-Jan-2027 (Clause 2). 30-day (6.2), 24/48-month (6.3) and PED (6.1) waiting periods: hernia 24-month wait (6.3 i.12) completed 10-Jan-2024.

## Limits (Clause 4.1(i), 4.1(ii))
- Room rent cap = min(2% x SI 250,000.00, 5,000) = 5,000.00 per day
- ICU cap = min(5% x SI 250,000.00, 10,000) = 10,000.00 per day
- Sum insured used for these % limits is the base SI in the schedule (Clause 3.47 defines SI separately from Cumulative Bonus).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- Deluxe twin sharing rate 4,800 within cap 5,000: no trigger
- No room above its limit, so no proportionate deduction

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Deluxe twin sharing - room rent | 9,600 | 2 d x 4,800; cap 5,000/day -> eligible 9,600 (4.1(i)) | 9,600 |
| 2 | Surgeon fee | 33,750 | payable | 33,750 |
| 3 | Anaesthetist fee | 10,000 | payable | 10,000 |
| 4 | OT charges | 16,150 | payable | 16,150 |
| 5 | Prolene mesh 15x15 | 12,050 | payable; implants / medical devices never cut (2020 rule) | 12,050 |
| 6 | Pharmacy | 6,950 | payable; medicines never cut (2020 rule) | 6,950 |
| 7 | Consumables | 5,250 | payable; consumables never cut (2020 rule) | 5,250 |
| 8 | USG, blood work, ECG | 3,300 | payable; diagnostics never cut (2020 rule) | 3,300 |
| 9 | Discharge procedure charges | 470 | Not payable (List II (part of room charges)) | 0 |
| 10 | Documentation charges | 280 | Not payable (List II (part of room charges)) | 0 |
| 11 | Attendant food | 1,200 | Not payable (List I (not payable)) | 0 |
| | **Total billed** | **99,000** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 0
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 1,950
3. Proportionate deduction: none
4. Admissible = 97,050
5. Co-payment 5% (9.3, on the admissible amount): 4,853
6. Sum insured available this policy year: 2,50,000 (SI 2,50,000 + CB 0 - earlier claims paid 0)
7. **Payable = 92,197**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Discharge procedure charges - List II (part of room charges) | 470 | matches | 470 | List II item 30 (Clause 4.7). |
| Less: Documentation charges - List II (part of room charges) | 280 | matches | 280 | List II item 29. |
| Less: Attendant food - List I (not payable) | 1,200 | matches | 1,200 | List I (food other than patient diet / attendant charges). |
| Less: Proportionate deduction (room category above eligibility) | 9,983 | disputable | 0 | Base 0 x (1 - 1.000000) under the 2020 rule; the insurer worked the ratio with a room rate of Rs 6,000, not the billed rate |
| Less: Co-payment 5% | 4,353 | consequential | 4,853 | 5% of the admissible 97,050; method right, amount moved only because of the proportionate difference |

- Insurer paid: 82,714; policy payable: 92,197; difference: 9,483
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
