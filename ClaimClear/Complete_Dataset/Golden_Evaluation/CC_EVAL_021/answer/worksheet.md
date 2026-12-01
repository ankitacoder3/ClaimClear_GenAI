> **Superseded 1 Dec 2026.** This worksheet uses the pre-2020 proportionate-deduction rule (only medicines spared;
> the lower of the room and ICU ratios). The answer now follows IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020;
> see `gold.json` for the current amounts.

# Worksheet - CC_EVAL_021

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

## Bill lines

| # | Bill line | Billed | Treatment | Payable before proportionate cut |
|---|---|---:|---|---:|
| 1 | Single room - room rent | 20,000 | Room: 4 d x 5,000; cap 4,000/day (cl. 4.1(i)); excess 4,000 not payable | 16,000 |
| 2 | Pulmonologist visits | 9,100 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 9,100 (cut below) |
| 3 | Chest X-ray, CBC, cultures, ABG | 14,150 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 14,150 (cut below) |
| 4 | Antibiotics and pharmacy | 23,300 | Medicines - payable, exempt from proportionate deduction (cl. 4.1 Note 2) | 23,300 |
| 5 | Consumables | 6,800 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 6,800 (cut below) |
| 6 | Oxygen charges | 7,850 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 7,850 (cut below) |
| 7 | Urine bag | 180 | Not payable - Annexure A List IV (subsumed in cost of treatment) item 18 Urine bag | 0 |
| 8 | Discharge procedure charges | 360 | Not payable - Annexure A List II (subsumed in room charges) item 30 | 0 |
| 9 | Attendant food | 380 | Not payable - Annexure A List I item 9 (food other than patient's diet) / item 24 attendant charges | 0 |
| | **Total claimed** | **82,120** | | |

## Calculation

1. Total claimed (bill line items): 82,120
2. Less room/ICU rent above cap (cl. 4.1(i)/(ii)): 4,000
3. Less Annexure-A / excluded items (cl. 4.7, Annexure A; cl. 4.5 where noted): 920
5. Proportionate deduction (cl. 4.1 Note 2; DECISIONS 1-2: only medicines exempt; lower ratio if both over): ratios room 4,000/5,000 = 0.800000; applied ratio 4/5 = 0.800000. Base (non-medicine hospital charges excluding room/ICU rent, non-payables, ambulance) = 37,900; deduction = 37,900 x (1 - 4/5) = 7,580
6. Admissible before sub-limit: 69,620
8. Co-pay 5% on admissible 69,620 (cl. 9.3; DECISIONS 3): 3,481
9. Net after co-pay: 66,139
10. Sum insured + CB remaining this policy year (cl. 2, 3.47): 2,00,000 (no earlier claims shown)
11. **Final payable: 66,139**

## Comparison with the settlement letter

Insurer paid 61,712; policy requires 66,139; difference 4,427.

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 4,000 | matches | 4,000 | Cap 2% of 2,00,000 = 4,000/day; (5,000-4,000) x 4 days (cl. 4.1(i)). |
| Less: Urine bag - List IV (part of cost of treatment) | 180 | matches | 180 | Annexure A List IV item 18 (cl. 4.7). |
| Less: Attendant food - List I (not payable) | 380 | matches | 380 | Annexure A List I item 9 / 24 (cl. 4.7). |
| Less: Discharge procedure charges - List II (part of room charges) | 360 | matches | 360 | Annexure A List II item 30 (cl. 4.7). |
| Less: Proportionate deduction (room category above eligibility) | 12,240 | disputable | 7,580 | Cl. 4.1 Note 2 exempts cost of medicines; insurer cut 20% of 61,200 incl. pharmacy 23,300; correct 20% of 37,900. |
| Less: Co-payment 5% | 3,248 | consequential | 3,481 | 5% of admissible (cl. 9.3); differs only because the proportionate cut was too large. |

**Overall: disputable**

## Notes

Insurer applied the proportionate deduction to the pharmacy line (23,300) as well; cl. 4.1 Note 2 exempts cost of medicines, so the cut should be on 37,900 only. Underpaid by 4,427.
