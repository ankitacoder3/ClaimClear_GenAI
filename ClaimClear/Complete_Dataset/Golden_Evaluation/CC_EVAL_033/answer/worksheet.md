> **Superseded 1 Dec 2026.** This worksheet uses the pre-2020 proportionate-deduction rule (only medicines spared;
> the lower of the room and ICU ratios). The answer now follows IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020;
> see `gold.json` for the current amounts.

# Worksheet - CC_EVAL_033

## Facts from the documents

- Individual, SI 1,00,000, CB 0; renewal, cover since 1 April 2023.
- Patient Naveen R. Rao (19); 18-21 Aug 2026; laparoscopic appendicectomy; cashless.
- DOCUMENT CONFLICT: the bill's line items add up to 72,600 but the bill states 'Gross total 74,100' (1,500 more). The letter uses 72,600.

## Admissibility

- Appendicitis not a listed condition; cover > 12 months. Admissible.
- Calculation done on the line items (72,600), since only itemised charges can be assessed.

## Limits (from Sum Insured, cl. 4.1)

- Sum insured 1,00,000; cumulative bonus 0.
- Room/boarding/nursing cap: min(2% x 1,00,000, 5,000) = 2,000 per day (cl. 4.1(i)).
- ICU/ICCU cap: min(5% x 1,00,000, 10,000) = 5,000 per day (cl. 4.1(ii)).

## Bill lines

| # | Bill line | Billed | Treatment | Payable before proportionate cut |
|---|---|---:|---|---:|
| 1 | Twin sharing - room rent (3 days) | 9,000 | Room: 3 d x 3,000; cap 2,000/day (cl. 4.1(i)); excess 3,000 not payable | 6,000 |
| 2 | Surgeon fee | 25,300 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 25,300 (cut below) |
| 3 | Anaesthesia charges | 7,400 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 7,400 (cut below) |
| 4 | Operation theatre | 11,200 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 11,200 (cut below) |
| 5 | USG, CBC, CRP | 4,750 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 4,750 (cut below) |
| 6 | Medicines and IV fluids | 6,850 | Medicines - payable, exempt from proportionate deduction (cl. 4.1 Note 2) | 6,850 |
| 7 | Surgical consumables | 4,850 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 4,850 (cut below) |
| 8 | Road ambulance | 2,600 | Road ambulance, max 2,000 per hospitalisation (cl. 4.1.1(v)); excess 600; not treated as a hospital charge for Note 2 | 2,000 |
| 9 | Crepe bandage | 350 | Not payable - Annexure A List I item 16 | 0 |
| 10 | Documentation charges | 300 | Not payable - Annexure A List II (subsumed in room charges) item 29 | 0 |
| | **Total claimed** | **72,600** | | |

## Calculation

1. Total claimed (bill line items): 72,600
2. Less room/ICU rent above cap (cl. 4.1(i)/(ii)): 3,000
3. Less Annexure-A / excluded items (cl. 4.7, Annexure A; cl. 4.5 where noted): 650
4. Less ambulance above 2,000 (cl. 4.1.1(v)): 600
5. Proportionate deduction (cl. 4.1 Note 2; DECISIONS 1-2: only medicines exempt; lower ratio if both over): ratios room 2,000/3,000 = 0.666667; applied ratio 2/3 = 0.666667. Base (non-medicine hospital charges excluding room/ICU rent, non-payables, ambulance) = 53,500; deduction = 53,500 x (1 - 2/3) = 17,833
6. Admissible before sub-limit: 50,517
8. Co-pay 5% on admissible 50,517 (cl. 9.3; DECISIONS 3): 2,526
9. Net after co-pay: 47,991
10. Sum insured + CB remaining this policy year (cl. 2, 3.47): 1,00,000 (no earlier claims shown)
11. **Final payable: 47,991**

## Comparison with the settlement letter

Insurer paid 47,991; policy requires 47,991; difference 0.

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 3,000 | matches | 3,000 | Cap 2,000/day; (3,000-2,000) x 3 (cl. 4.1(i)). |
| Less: Crepe bandage - List I (not payable) | 350 | matches | 350 | Annexure A List I item 16. |
| Less: Documentation charges - List II (part of room charges) | 300 | matches | 300 | Annexure A List II item 29. |
| Less: Proportionate deduction (room category above eligibility) | 17,833 | matches | 17,833 | 1/3 of 53,500, medicines exempt (cl. 4.1 Note 2). |
| Less: Ambulance charges above limit | 600 | matches | 600 | Cl. 4.1.1(v). |
| Less: Co-payment 5% | 2,526 | matches | 2,526 | 5% of 50,517 (cl. 9.3). |

**Overall: inconsistent_documents**

## Notes

Bill gross total 74,100 does not equal the sum of its line items 72,600; the letter's claimed amount follows the line items. On the line items the insurer's settlement is correct (47,991). If the extra 1,500 were a genuine un-itemised charge it could not be assessed without a breakdown. Ambulance: the wording caps road ambulance at 2,000 per hospitalisation (cl. 4.1.1(v)) although List I item 67 says 'Ambulance'; the specific cover clause is read as overriding List I. Ambulance is treated as outside the Note 2 proportionate cut (transport, not a charge that varies with room category); if it were included, 2,000 x (1 - 2/3) = 667 more would be cut.
