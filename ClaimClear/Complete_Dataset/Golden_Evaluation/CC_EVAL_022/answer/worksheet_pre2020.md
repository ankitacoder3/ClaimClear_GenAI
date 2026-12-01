> **Superseded 1 Dec 2026.** This worksheet uses the pre-2020 proportionate-deduction rule (only medicines spared;
> the lower of the room and ICU ratios). The answer now follows IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020;
> see `gold.json` for the current amounts.

# Worksheet - CC_EVAL_022

## Facts from the documents

- Individual, SI 2,00,000, CB 0; NEW policy, first inception 01/09/2026; period 01/09/2026-31/08/2027.
- Patient Kavita G. Iyer (35); admitted 22/09/2026, discharged 26/09/2026 (4 days); second-degree scald burns (accidental); reimbursement.
- Bill total 61,060 = sum of line items and of the bill summary heads.

## Admissibility

- Admission is 21 days after first inception, inside the first-30-days wait (cl. 6.2(i)), but the exclusion does not apply to claims arising due to an accident; scald burn recorded as accidental (cl. 3.1, 3.22). Admissible.
- Stay 4 days > 24 h (cl. 4.1 Note 1).

## Limits (from Sum Insured, cl. 4.1)

- Sum insured 2,00,000; cumulative bonus 0.
- Room/boarding/nursing cap: min(2% x 2,00,000, 5,000) = 4,000 per day (cl. 4.1(i)).
- ICU/ICCU cap: min(5% x 2,00,000, 10,000) = 10,000 per day (cl. 4.1(ii)).

## Bill lines

| # | Bill line | Billed | Treatment | Payable before proportionate cut |
|---|---|---:|---|---:|
| 1 | Single room - room rent | 22,000 | Room: 4 d x 5,500; cap 4,000/day (cl. 4.1(i)); excess 6,000 not payable | 16,000 |
| 2 | Surgeon visits | 7,400 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 7,400 (cut below) |
| 3 | Pharmacy and IV fluids | 11,700 | Medicines - payable, exempt from proportionate deduction (cl. 4.1 Note 2) | 11,700 |
| 4 | Medicated burn dressings | 11,250 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 11,250 (cut below) |
| 5 | Blood tests, wound swab | 8,250 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 8,250 (cut below) |
| 6 | Discharge procedure charges | 460 | Not payable - Annexure A List II (subsumed in room charges) item 30 | 0 |
| | **Total claimed** | **61,060** | | |

## Calculation

1. Total claimed (bill line items): 61,060
2. Less room/ICU rent above cap (cl. 4.1(i)/(ii)): 6,000
3. Less Annexure-A / excluded items (cl. 4.7, Annexure A; cl. 4.5 where noted): 460
5. Proportionate deduction (cl. 4.1 Note 2; DECISIONS 1-2: only medicines exempt; lower ratio if both over): ratios room 4,000/5,500 = 0.727273; applied ratio 8/11 = 0.727273. Base (non-medicine hospital charges excluding room/ICU rent, non-payables, ambulance) = 26,900; deduction = 26,900 x (1 - 8/11) = 7,336
6. Admissible before sub-limit: 47,264
8. Co-pay 5% on admissible 47,264 (cl. 9.3; DECISIONS 3): 2,363
9. Net after co-pay: 44,901
10. Sum insured + CB remaining this policy year (cl. 2, 3.47): 2,00,000 (no earlier claims shown)
11. **Final payable: 44,901**

## Comparison with the settlement letter

Insurer paid 37,128; policy requires 44,901; difference 7,773.

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 6,000 | matches | 6,000 | Cap 4,000/day (2% of 2,00,000); (5,500-4,000) x 4 (cl. 4.1(i)). |
| Less: Medicated burn dressings - Crepe bandage - List I (not payable) | 11,250 | disputable | 0 | Medicated burn dressings are the treatment itself, not a crepe bandage; not in Annexure A List I (item 16 is crepe bandage only). |
| Less: Discharge procedure charges - List II (part of room charges) | 460 | matches | 460 | Annexure A List II item 30 (cl. 4.7). |
| Less: Proportionate deduction (room category above eligibility) | 4,268 | consequential | 7,336 | Method right (ratio 4,000/5,500, medicines exempt, cl. 4.1 Note 2) but base must include the wrongly disallowed dressings 11,250. |
| Less: Co-payment 5% | 1,954 | consequential | 2,363 | 5% of admissible (cl. 9.3); differs because of the dressings disallowance. |

**Overall: disputable**

## Notes

'Pharmacy and IV fluids' treated as medicines (exempt from Note 2). Medicated burn dressings treated as payable consumables subject to the proportionate cut. Underpaid by 7,773.
