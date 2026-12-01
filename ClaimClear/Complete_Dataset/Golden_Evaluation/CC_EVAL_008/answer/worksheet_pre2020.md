> **Superseded 1 Dec 2026.** This worksheet uses the pre-2020 proportionate-deduction rule (only medicines spared;
> the lower of the room and ICU ratios). The answer now follows IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020;
> see `gold.json` for the current amounts.

# Worksheet - CC_EVAL_008

Sources: 00_policy_wording.pdf (Arogya Sanjeevani, UIN XNHHLIP20161V011920), 01_policy_schedule.pdf, 02_itemised_bill.pdf, 03_settlement_letter.pdf. Conventions from DECISIONS.md.

## 1. Facts
- Family floater renewal, period 01/03/2026 to 28/02/2027, continuous cover since 01/03/2024; SI Rs 3,00,000, CB 0; members Rakesh (38), Ananya (35), daughter Farzana A. Nair (8 F) - no PED.
- Farzana admitted 10/09/2026, discharged 11/09/2026; recurrent chronic tonsillitis, tonsillectomy; reimbursement; bill Rs 49,940.

## 2. Eligibility
- Tonsillectomy has a 24-month specific waiting period (Cl. 6.3 i.2). Continuous cover since 01/03/2024 means the 24 months ended on 29/02/2026 (01/03/2026 at latest); admission 10/09/2026 is about 30 months after inception - waiting period COMPLETED. The rejection is wrong.
- Tonsillectomy is a listed day care procedure (Annexure C items 34/35), so the 24-hour rule does not bar it (Cl. 4.1 Note 1).

## 3. Limits
- Sum insured Rs 3,00,000 + cumulative bonus Rs 0 = Rs 3,00,000 for the policy year (Cl. 2, 3.47).
- Room rent cap = min(2% x SI, Rs 5,000) = Rs 5,000 per day (Cl. 4.1(i)).
- ICU/ICCU cap = min(5% x SI, Rs 10,000) = Rs 10,000 per day (Cl. 4.1(ii)).

## 4. Bill lines

| # | Item | Billed | Treatment | Admissible before proportion |
|---|---|---:|---|---:|
| 1 | Single room - room rent | Rs 6,500 | Room cap Rs 5,000/day (Cl. 4.1(i)); billed Rs 6,500/day x 1; excess Rs 1,500 not payable | Rs 5,000 |
| 2 | ENT surgeon fee | Rs 18,050 | payable (Cl. 4.1(iii)/(iv)); subject to proportionate deduction (Cl. 4.1 Note 2) | Rs 18,050 |
| 3 | Anaesthetist fee | Rs 6,550 | payable (Cl. 4.1(iii)/(iv)); subject to proportionate deduction (Cl. 4.1 Note 2) | Rs 6,550 |
| 4 | OT charges | Rs 8,200 | payable (Cl. 4.1(iii)/(iv)); subject to proportionate deduction (Cl. 4.1 Note 2) | Rs 8,200 |
| 5 | Pharmacy | Rs 4,050 | medicines - payable, exempt from proportionate deduction (Cl. 4.1(iv), Note 2) | Rs 4,050 |
| 6 | Consumables | Rs 3,400 | payable (Cl. 4.1(iii)/(iv)); subject to proportionate deduction (Cl. 4.1 Note 2) | Rs 3,400 |
| 7 | Pre-op tests | Rs 2,500 | payable (Cl. 4.1(iii)/(iv)); subject to proportionate deduction (Cl. 4.1 Note 2) | Rs 2,500 |
| 8 | Gloves and masks | Rs 690 | not payable - Gloves (Annexure A List I (not covered), Cl. 4.7 item 56) and mask (List I item 60) | Rs 0 |

Hospital bill total Rs 49,940 (lines re-added: agrees with the bill).

## 5. Proportionate deduction (Cl. 4.1 Note 2)
- Single room - room rent: ratio = cap / actual rate = 10/13 = 0.7692
- Ratio applied = 10/13 (0.7692).
- Base = all other hospital expenses except medicines (only medicines exempt, DECISIONS.md item 1), excluding non-payable/subsumed items and the ambulance benefit: Rs 38,700.
- Deduction = Rs 38,700 x (1 - 10/13) = Rs 8,931 (rounded half up).

## 6. Admissible amount
- Sum of admissible line amounts less proportionate deduction = Rs 38,819.

## 7. Co-payment (Cl. 9.3) and sum insured
- Co-pay 5% x Rs 38,819 = Rs 1,941 (rounded half up).
- Net after co-pay = Rs 36,878.
- No earlier claims this policy year; full Rs 3,00,000 available.
- Payable = min(net, SI remaining) = Rs 36,878.

## 8. Comparison with the settlement letter
Insurer paid Rs 0; policy requires Rs 36,878.

| Letter deduction | Letter amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| The claim for Rs. 49,940/- is not admissible. Reason: Tonsillectomy: 24-month specific waiting period not completed (Clause 6.3) | Rs 49,940 | disputable | Rs 0 | Cover continuous since 01/03/2024, so 24 months were complete before admission on 10/09/2026 (Cl. 6.3); the waiting period gives no ground to withhold anything |

Overall: **disputable**.

## 9. Notes
Correct assessment: room Rs 6,500 vs cap Rs 5,000 (2% of Rs 3,00,000 = 6,000, max 5,000): excess Rs 1,500; proportionate ratio 5,000/6,500 applied to surgeon, anaesthetist, OT, consumables and pre-op tests (Rs 38,700) = Rs 8,931 deduction; gloves and masks Rs 690 not payable (List I); pharmacy exempt. Admissible Rs 38,819; co-pay Rs 1,941; payable Rs 36,878 vs Rs 0 paid. correct_amount 0 for the rejection line means the stated reason justifies no deduction; total rightful deductions are Rs 13,062 (claimed Rs 49,940 less payable Rs 36,878). Assumption: the daughter has been a member since 01/03/2024 (schedule gives one continuous-cover date for the floater and no later addition is shown).
