# Worksheet CC_DEV_004

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts from the documents
- Policy AS/2026/293036/69, individual, SI 2,00,000 + CB 10,000, period 10/08/2026-09/08/2027, continuous since 10/08/2024.
- Admission 22/09/2026, discharge 27/09/2026 = 5 days = ICU 2 + semi-private 3 (consistent). Dengue with thrombocytopenia.
- Other bills (05): 19/09 fever panel 1,800; 17/10 follow-up blood count 650; 11/12 multivitamin 480; total 2,930. Claimed 81,800 + 2,930 = 84,730.

## Eligibility checks
- Renewal with continuous cover since 10/08/2024; admission 22/09/2026 lies within the policy period 10/08/2026-09/08/2027 (Clause 2). 30-day (6.2), 24/48-month (6.3) and PED (6.1) waiting periods: none apply (dengue is not a listed condition; cover > 12 months).

## Limits (Clause 4.1(i), 4.1(ii))
- Room rent cap = min(2% x SI 200,000.00, 5,000) = 4,000.00 per day
- ICU cap = min(5% x SI 200,000.00, 10,000) = 10,000.00 per day
- Sum insured used for these % limits is the base SI in the schedule (Clause 3.47 defines SI separately from Cumulative Bonus).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- Medical ICU rate 10,000 within cap 10,000: no trigger
- Semi-private rate 3,500 within cap 4,000: no trigger
- No room above its limit, so no proportionate deduction

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Medical ICU - ICU rent | 20,000 | 2 d x 10,000; cap 10,000/day -> eligible 20,000 (4.1(ii)) | 20,000 |
| 2 | Semi-private - room rent | 10,500 | 3 d x 3,500; cap 4,000/day -> eligible 10,500 (4.1(i)) | 10,500 |
| 3 | Physician visits | 7,500 | payable | 7,500 |
| 4 | Serial platelet counts, NS1, LFT | 15,950 | payable; diagnostics never cut (2020 rule) | 15,950 |
| 5 | Pharmacy | 12,400 | payable; medicines never cut (2020 rule) | 12,400 |
| 6 | Consumables | 4,650 | payable; consumables never cut (2020 rule) | 4,650 |
| 7 | Platelet transfusion (SDP) | 10,100 | payable | 10,100 |
| 8 | Attendant food and mineral water | 700 | Not payable (List I (not payable)) | 0 |
| 9 | Fever panel (NS1, CBC) (2026-09-19, pre-hospitalisation bill) | 1,800 | payable; diagnostics never cut (2020 rule) | 1,800 |
| 10 | Follow-up blood count (2026-10-17, post-hospitalisation bill) | 650 | payable; diagnostics never cut (2020 rule) | 650 |
| 11 | Multivitamin tonic (2026-12-11, post-hospitalisation bill) | 480 | Not payable (outside post-hospitalisation period (75 days)) | 0 |
| | **Total billed** | **84,730** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 0
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 1,180
3. Proportionate deduction: none
4. Admissible = 83,550
5. Co-payment 5% (9.3, on the admissible amount): 4,178
6. Sum insured available this policy year: 2,10,000 (SI 2,00,000 + CB 10,000 - earlier claims paid 0)
7. **Payable = 79,372**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 12,000 | disputable | 0 | ICU 10,000/day = ICU cap 10,000 (Clause 4.1(ii)); semi-private 3,500 < room cap 4,000 (4.1(i)); no excess. |
| Less: Attendant food and mineral water - List I (not payable) | 700 | matches | 700 | Annexure A List I items 9, 12 (Clause 4.7). |
| Less: Multivitamin tonic - outside post-hospitalisation period (75 days) | 480 | matches | 480 | 11/12/2026 is 75 days after discharge; Clause 4.5 allows 60 days. |
| Less: Co-payment 5% | 3,578 | consequential | 4,178 | 5% of the admissible 83,550; method right, amount moved only because of the proportionate difference |

- Insurer paid: 67,972; policy payable: 79,372; difference: 11,400
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
