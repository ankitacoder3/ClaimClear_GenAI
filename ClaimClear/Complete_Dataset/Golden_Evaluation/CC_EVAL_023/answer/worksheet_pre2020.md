> **Superseded 1 Dec 2026.** This worksheet uses the pre-2020 proportionate-deduction rule (only medicines spared;
> the lower of the room and ICU ratios). The answer now follows IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020;
> see `gold.json` for the current amounts.

# Worksheet - CC_EVAL_023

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

## Bill lines

| # | Bill line | Billed | Treatment | Payable before proportionate cut |
|---|---|---:|---|---:|
| 1 | Private room - room rent (5 days) | 30,000 | Room: 5 d x 6,000; cap 5,000/day (cl. 4.1(i)); excess 5,000 not payable | 25,000 |
| 2 | Orthopaedic surgeon fee | 69,000 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 69,000 (cut below) |
| 3 | Anaesthetist fee | 17,750 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 17,750 (cut below) |
| 4 | OT charges | 27,950 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 27,950 (cut below) |
| 5 | Knee implant system | 89,100 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 89,100 (cut below) |
| 6 | Pharmacy | 20,750 | Medicines - payable, exempt from proportionate deduction (cl. 4.1 Note 2) | 20,750 |
| 7 | Consumables | 15,000 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 15,000 (cut below) |
| 8 | In-patient physiotherapy | 5,500 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 5,500 (cut below) |
| 9 | X-rays, blood work | 9,750 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 9,750 (cut below) |
| 10 | Knee immobilizer | 2,400 | Not payable - Annexure A List I item 46 | 0 |
| 11 | Walker | 1,800 | Not payable - Annexure A List I item 34 walking aids | 0 |
| | **Total claimed** | **2,89,000** | | |

## Calculation

1. Total claimed (bill line items): 2,89,000
2. Less room/ICU rent above cap (cl. 4.1(i)/(ii)): 5,000
3. Less Annexure-A / excluded items (cl. 4.7, Annexure A; cl. 4.5 where noted): 4,200
5. Proportionate deduction (cl. 4.1 Note 2; DECISIONS 1-2: only medicines exempt; lower ratio if both over): ratios room 5,000/6,000 = 0.833333; applied ratio 5/6 = 0.833333. Base (non-medicine hospital charges excluding room/ICU rent, non-payables, ambulance) = 2,34,050; deduction = 2,34,050 x (1 - 5/6) = 39,008
6. Admissible before sub-limit: 2,40,792
8. Co-pay 5% on admissible 2,40,792 (cl. 9.3; DECISIONS 3): 12,040
9. Net after co-pay: 2,28,752
10. Sum insured + CB remaining this policy year (cl. 2, 3.47): 4,60,000 (no earlier claims shown)
11. **Final payable: 2,28,752**

## Comparison with the settlement letter

Insurer paid 1,86,944; policy requires 2,28,752; difference 41,808.

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 10,000 | disputable | 5,000 | Cap is min(2% of 4,00,000, 5,000) = 5,000/day, not 4,000; excess (6,000-5,000) x 5 = 5,000 (cl. 4.1(i)). |
| Less: Knee immobilizer - List I (not payable) | 2,400 | matches | 2,400 | Annexure A List I item 46 (cl. 4.7). |
| Less: Walker - List I (not payable) | 1,800 | matches | 1,800 | Annexure A List I item 34 walking aids (cl. 4.7). |
| Less: Proportionate deduction (room category above eligibility) | 78,017 | consequential | 39,008 | Method right (medicines exempt, implant included per DECISIONS 1) but ratio must be 5,000/6,000, not 4,000/6,000 (cl. 4.1 Note 2). |
| Less: Co-payment 5% | 9,839 | consequential | 12,040 | 5% of admissible (cl. 9.3); differs because of the wrong room cap. |

**Overall: disputable**

## Notes

Insurer used a 4,000/day room cap (as if SI were 2,00,000); with SI 4,00,000 the cap is 5,000. Implant (89,100) is subject to the proportionate cut because the wording exempts only medicines (DECISIONS 1). Underpaid by 41,808.
