> **Superseded 1 Dec 2026.** This worksheet uses the pre-2020 proportionate-deduction rule (only medicines spared;
> the lower of the room and ICU ratios). The answer now follows IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020;
> see `gold.json` for the current amounts.

# Worksheet CC_DEV_004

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

## Proportionate deduction ratio (Clause 4.1 Note 2; DECISIONS #1, #2)
- No room/ICU line exceeds its cap -> no proportionate deduction (ratio = 1).

## Bill lines
| # | Item | Billed | Treatment | Clause | Admissible before proportion |
|---|---|---:|---|---|---:|
| 1 | Medical ICU - room rent | 20,000.00 | ICU 2 d x 10,000.00 ; cap 10,000.00 /day -> eligible 20,000.00 | 4.1(ii) | 20,000.00 |
| 2 | Semi-private - room rent | 10,500.00 | Room 3 d x 3,500.00 ; cap 4,000.00 /day -> eligible 10,500.00 | 4.1(i) | 10,500.00 |
| 3 | Physician visits | 7,500.00 | Payable | 4.1(iii)/(iv) | 7,500.00 |
| 4 | Serial platelet counts, NS1, LFT | 15,950.00 | Payable | 4.1(iii)/(iv) | 15,950.00 |
| 5 | Pharmacy | 12,400.00 | Payable (medicines) | 4.1(iv); 4.1 Note 2 | 12,400.00 |
| 6 | Consumables | 4,650.00 | Payable | 4.1(iii)/(iv) | 4,650.00 |
| 7 | Platelet transfusion (SDP) | 10,100.00 | Payable | 4.1(iv) blood | 10,100.00 |
| 8 | Attendant food and mineral water | 700.00 | Not payable: List I items 9 (food other than patient diet), 12 (mineral water) | 4.7, Annexure A | 0.00 |
| 9 | 19/09/2026 Fever panel (NS1, CBC) - other bill | 1,800.00 | Pre-hospitalisation, 3 days before admission, same condition - payable (no proportion: not incurred at the hospital) | 4.4 / 3.36 | 1,800.00 |
| 10 | 17/10/2026 Follow-up blood count - other bill | 650.00 | Post-hospitalisation, 20 days after discharge - payable | 4.5 / 3.37 | 650.00 |
| 11 | 11/12/2026 Multivitamin tonic - other bill | 480.00 | Not payable: 75 days after discharge 27/09/2026, outside 60-day post-hospitalisation window | 4.5, 3.37 | 0.00 |
| | **Total billed/claimed** | **84,730.00** | | | **83,550.00** |

- Check: hospital lines sum to 81,800.00 vs bill grand total 81,800.00 -> agree
- Total claimed (hospital + other bills) = 84,730.00

## Step results
1. Room/ICU excess over caps (4.1(i)/(ii)): 0.00
2. Non-payable / subsumed items (4.7, Annexure A; 4.1.1(v); 4.5): 1,180.00
3. Proportionate deduction: nil
4. Admissible before sub-limit/co-pay = 83,550.00
5. Sub-limits: none applicable
6. Co-payment 5% (Clause 9.3; DECISIONS #3, on admissible after all deductions/sub-limits): 83,550.00 x 5% = 4,177.50 -> 4,178
7. Net after co-pay = 79,372.00
8. Sum insured + CB this policy year = 210,000.00; earlier claims paid 0.00 / admitted 0.00 -> available 210,000.00 (by paid) / 210,000.00 (by admitted) (Clause 2, 3.47, DECISIONS #4)
9. **Payable = 79,372**

## Comparison with the settlement letter
| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 12,000 | disputable | 0 | ICU 10,000/day = ICU cap 10,000 (Clause 4.1(ii)); semi-private 3,500 < room cap 4,000 (4.1(i)); no excess. |
| Less: Attendant food and mineral water - List I (not payable) | 700 | matches | 700 | Annexure A List I items 9, 12 (Clause 4.7). |
| Less: Multivitamin tonic - outside post-hospitalisation period (75 days) | 480 | matches | 480 | 11/12/2026 is 75 days after discharge; Clause 4.5 allows 60 days. |
| Less: Proportionate deduction (room category above eligibility) | 22,920 | disputable | 0 | Clause 4.1 Note 2 applies only when room/ICU rate exceeds the limit; neither does. |
| Less: Co-payment 5% | 2,432 | consequential | 4,178 | 5% method right (Clause 9.3) but base cut by the two wrong deductions; 5% of 83,550 = 4,177.5 -> 4,178. |

- Insurer paid: 46,198 ; gold payable: 79,372 ; difference (payable - paid): 33,174
- Overall: **disputable**

## Notes
Insurer appears to have applied the 2% room cap (4,000) to ICU days. Room cap computed on base SI 2,00,000 (4,000/day); even with CB (4,200) the result is unchanged.
