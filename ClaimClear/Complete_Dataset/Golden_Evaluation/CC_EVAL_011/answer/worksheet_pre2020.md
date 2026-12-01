> **Superseded 1 Dec 2026.** This worksheet uses the pre-2020 proportionate-deduction rule (only medicines spared;
> the lower of the room and ICU ratios). The answer now follows IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020;
> see `gold.json` for the current amounts.

# Worksheet - CC_EVAL_011

Sources: 00_policy_wording.pdf (Arogya Sanjeevani, UIN XNHHLIP20161V011920), 01_policy_schedule.pdf, 02_itemised_bill.pdf, 03_settlement_letter.pdf. Conventions from DECISIONS.md.

## 1. Facts
- Family floater renewal, period 1 April 2026 to 31 March 2027, continuous cover since 1 April 2022; SI Rs 3,00,000, CB 0; patient Meera G. Patil, 44 F (self), no PED.
- Admitted 8 Sep 2026, discharged 11 Sep 2026 (1 HDU day at Rs 12,500 + 2 private room days at Rs 5,500); leiomyoma with menorrhagia, total laparoscopic hysterectomy; reimbursement.

## 2. Eligibility
- Hysterectomy and benign tumours: 24-month waiting (Cl. 6.3 i.6, i.7); cover since April 2022 (about 53 months) - completed.
- High dependency unit treated as an ICU-type unit (Cl. 3.25: identified section with continuous monitoring), so ICU cap Rs 10,000 applies. Room and ICU both above caps: lower ratio applied to all other charges (DECISIONS.md item 2).

## 3. Limits
- Sum insured Rs 3,00,000 + cumulative bonus Rs 0 = Rs 3,00,000 for the policy year (Cl. 2, 3.47).
- Room rent cap = min(2% x SI, Rs 5,000) = Rs 5,000 per day (Cl. 4.1(i)).
- ICU/ICCU cap = min(5% x SI, Rs 10,000) = Rs 10,000 per day (Cl. 4.1(ii)).

## 4. Bill lines

| # | Item | Billed | Treatment | Admissible before proportion |
|---|---|---:|---|---:|
| 1 | High dependency unit - room rent (treated as ICU) | Rs 12,500 | ICU cap Rs 10,000/day (Cl. 4.1(ii)); billed Rs 12,500/day x 1; excess Rs 2,500 not payable | Rs 10,000 |
| 2 | Gynaecologist surgeon fee | Rs 44,400 | payable (Cl. 4.1(iii)/(iv)); subject to proportionate deduction (Cl. 4.1 Note 2) | Rs 44,400 |
| 3 | Anaesthetist fee | Rs 11,000 | payable (Cl. 4.1(iii)/(iv)); subject to proportionate deduction (Cl. 4.1 Note 2) | Rs 11,000 |
| 4 | OT charges | Rs 18,850 | payable (Cl. 4.1(iii)/(iv)); subject to proportionate deduction (Cl. 4.1 Note 2) | Rs 18,850 |
| 5 | Pelvic USG, blood work, histopathology | Rs 11,150 | payable (Cl. 4.1(iii)/(iv)); subject to proportionate deduction (Cl. 4.1 Note 2) | Rs 11,150 |
| 6 | Pharmacy | Rs 12,650 | medicines - payable, exempt from proportionate deduction (Cl. 4.1(iv), Note 2) | Rs 12,650 |
| 7 | Consumables | Rs 8,900 | payable (Cl. 4.1(iii)/(iv)); subject to proportionate deduction (Cl. 4.1 Note 2) | Rs 8,900 |
| 8 | Gauze and cotton | Rs 900 | not payable - Gauze (Annexure A List III (subsumed into procedure charges), Cl. 4.7 item 8) and cotton (List III item 18) | Rs 0 |
| 9 | Sanitary pads | Rs 350 | not payable - Sanitary pad, Annexure A List I (not covered), Cl. 4.7 item 13 | Rs 0 |
| 10 | Private room - days 1 and 2 | Rs 11,000 | Room cap Rs 5,000/day (Cl. 4.1(i)); billed Rs 5,500/day x 2; excess Rs 1,000 not payable | Rs 10,000 |

Hospital bill total Rs 1,31,700 (lines re-added: agrees with the bill).

## 5. Proportionate deduction (Cl. 4.1 Note 2)
- High dependency unit - room rent (treated as ICU): ratio = cap / actual rate = 4/5 = 0.8000
- Private room - days 1 and 2: ratio = cap / actual rate = 10/11 = 0.9091
- Ratio applied = 4/5 (0.8000) - lower of the two ratios, DECISIONS.md item 2.
- Base = all other hospital expenses except medicines (only medicines exempt, DECISIONS.md item 1), excluding non-payable/subsumed items and the ambulance benefit: Rs 94,300.
- Deduction = Rs 94,300 x (1 - 4/5) = Rs 18,860 (rounded half up).

## 6. Admissible amount
- Sum of admissible line amounts less proportionate deduction = Rs 1,08,090.

## 7. Co-payment (Cl. 9.3) and sum insured
- Co-pay 5% x Rs 1,08,090 = Rs 5,405 (rounded half up).
- Net after co-pay = Rs 1,02,685.
- No earlier claims this policy year; full Rs 3,00,000 available.
- Payable = min(net, SI remaining) = Rs 1,02,685.

## 8. Comparison with the settlement letter
Insurer paid Rs 86,472; policy requires Rs 1,02,685.

| Letter deduction | Letter amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | Rs 3,500 | matches | Rs 3,500 | HDU Rs 12,500 vs ICU cap Rs 10,000 (Rs 2,500) + room Rs 5,500 vs Rs 5,000 x 2 (Rs 1,000) (Cl. 4.1(i),(ii)) |
| Less: Gauze and cotton - List III (part of procedure charges) | Rs 900 | matches | Rs 900 | Gauze List III item 8, cotton List III item 18 (Cl. 4.7) |
| Less: Sanitary pads - List I (not payable) | Rs 350 | matches | Rs 350 | Annexure A List I item 13 (Cl. 4.7) |
| Less: Proportionate deduction (room category above eligibility) | Rs 18,860 | matches | Rs 18,860 | Lower ratio 10,000/12,500 = 0.8 applied to Rs 94,300 non-medicine charges (Cl. 4.1 Note 2; DECISIONS.md item 2) |
| Less: Co-payment 20% | Rs 21,618 | disputable | Rs 5,405 | Policy co-pay is 5% (Cl. 9.3; schedule); no 20% co-pay exists in the wording |

Letter arithmetic: claimed Rs 1,31,700 - deductions Rs 45,228 = Rs 86,472; letter says Rs 86,472 (consistent).

Overall: **disputable**.

## 9. Notes
All lines except the co-pay rate are right. Co-pay 5% of Rs 1,08,090 = Rs 5,404.5, rounded half up to Rs 5,405. Correct payable Rs 1,02,685 vs Rs 86,472 paid. If the HDU were instead treated as an ordinary room (cap Rs 5,000), the room excess would be Rs 8,500 and the lower ratio 0.4 - the wording does not define HDU; ICU treatment chosen as HDUs are intensive-monitoring units under Cl. 3.25.
