> **Superseded 1 Dec 2026.** This worksheet uses the pre-2020 proportionate-deduction rule (only medicines spared;
> the lower of the room and ICU ratios). The answer now follows IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020;
> see `gold.json` for the current amounts.

# Worksheet - CC_EVAL_030

## Facts from the documents

- Family floater, SI 3,00,000, CB 0; renewal, cover since 1 April 2022.
- Patient Meera G. Patil (44); 8-11 Sep 2026; leiomyoma with menorrhagia; total laparoscopic hysterectomy; HDU 1 day at 12,500, private room 2 days at 5,500; reimbursement; total 1,31,700 = lines.

## Admissibility

- Hysterectomy and benign tumours are 24-month items (cl. 6.3(i) items 6, 7); cover since April 2022 -> completed. Admissible.
- HDU treated as ICU/ICCU-level care (cl. 3.25 definition: constant supervision, continuous monitoring); ICU cap min(15,000, 10,000) = 10,000; room cap 5,000.
- Both over caps: ICU ratio 10,000/12,500 = 0.8, room ratio 5,000/5,500 = 0.909; lower ratio 0.8 applied (DECISIONS 2).

## Limits (from Sum Insured, cl. 4.1)

- Sum insured 3,00,000; cumulative bonus 0.
- Room/boarding/nursing cap: min(2% x 3,00,000, 5,000) = 5,000 per day (cl. 4.1(i)).
- ICU/ICCU cap: min(5% x 3,00,000, 10,000) = 10,000 per day (cl. 4.1(ii)).

## Bill lines

| # | Bill line | Billed | Treatment | Payable before proportionate cut |
|---|---|---:|---|---:|
| 1 | High dependency unit - room rent | 12,500 | ICU: 1 d x 12,500; cap 10,000/day (cl. 4.1(ii)); excess 2,500 not payable | 10,000 |
| 2 | Private room - room rent (2 days) | 11,000 | Room: 2 d x 5,500; cap 5,000/day (cl. 4.1(i)); excess 1,000 not payable | 10,000 |
| 3 | Gynaecologist surgeon fee | 44,400 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 44,400 (cut below) |
| 4 | Anaesthetist fee | 11,000 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 11,000 (cut below) |
| 5 | OT charges | 18,850 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 18,850 (cut below) |
| 6 | Pelvic USG, blood work, histopathology | 11,150 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 11,150 (cut below) |
| 7 | Pharmacy | 12,650 | Medicines - payable, exempt from proportionate deduction (cl. 4.1 Note 2) | 12,650 |
| 8 | Consumables | 8,900 | Payable; subject to proportionate deduction if room/ICU over cap (cl. 4.1 Note 2) | 8,900 (cut below) |
| 9 | Gauze and cotton | 900 | Not payable - Annexure A List III (subsumed in procedure charges) items 8, 18 | 0 |
| 10 | Sanitary pads | 350 | Not payable - Annexure A List I item 13 | 0 |
| | **Total claimed** | **1,31,700** | | |

## Calculation

1. Total claimed (bill line items): 1,31,700
2. Less room/ICU rent above cap (cl. 4.1(i)/(ii)): 3,500
3. Less Annexure-A / excluded items (cl. 4.7, Annexure A; cl. 4.5 where noted): 1,250
5. Proportionate deduction (cl. 4.1 Note 2; DECISIONS 1-2: only medicines exempt; lower ratio if both over): ratios icu 10,000/12,500 = 0.800000; room 5,000/5,500 = 0.909091; applied ratio 4/5 = 0.800000. Base (non-medicine hospital charges excluding room/ICU rent, non-payables, ambulance) = 94,300; deduction = 94,300 x (1 - 4/5) = 18,860
6. Admissible before sub-limit: 1,08,090
8. Co-pay 5% on admissible 1,08,090 (cl. 9.3; DECISIONS 3): 5,405
9. Net after co-pay: 1,02,685
10. Sum insured + CB remaining this policy year (cl. 2, 3.47): 3,00,000 (no earlier claims shown)
11. **Final payable: 1,02,685**

## Comparison with the settlement letter

Insurer paid 98,885; policy requires 1,02,685; difference 3,800.

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 7,500 | disputable | 3,500 | HDU (12,500-10,000) + room 2 x (5,500-5,000) = 3,500 (cl. 4.1(i),(ii)); insurer's 7,500 is not consistent with its own 0.8 ratio. |
| Less: Gauze and cotton - List III (part of procedure charges) | 900 | matches | 900 | Annexure A List III items 8, 18. |
| Less: Sanitary pads - List I (not payable) | 350 | matches | 350 | Annexure A List I item 13. |
| Less: Proportionate deduction (room category above eligibility) | 18,860 | matches | 18,860 | 20% of 94,300 non-medicine charges, ratio 0.8 (cl. 4.1 Note 2, DECISIONS 2). |
| Less: Co-payment 5% | 5,205 | consequential | 5,405 | 5% of admissible (cl. 9.3); differs because of the room/ICU excess. |

**Overall: disputable**

## Notes

Ambiguity: whether a High Dependency Unit counts as ICU (cap 10,000) or as a room (cap 5,000). Resolved as ICU, consistent with the insurer's own 0.8 proportion. If HDU were capped as a room, excess would be 8,500, ratio 0.4 and the payable far lower; the insurer's 7,500 excess matches neither reading for all three days. Underpaid by 3,800.
