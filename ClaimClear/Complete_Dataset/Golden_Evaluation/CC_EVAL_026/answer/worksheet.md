# Worksheet CC_EVAL_026

> **Updated 1 Dec 2026 for IRDAI's 2020 proportionate-deduction rule** (IRDAI/HLT/REG/CIR/151/06/2020). Every amount below is the
> generator's (`generator/compute.py`, same recipe and seed) and agrees with `gold.json`. The earlier worksheet,
> worked with the pre-2020 reading of Clause 4.1 Note 2, is kept as `worksheet_pre2020.md`.

## Facts from the documents

- Same policy, bill and claim number as the appendicectomy claim CLM/2026/9295174: Individual, SI 1,00,000, cover since 1 April 2023.
- Patient Naveen R. Rao (19); 18-21 Aug 2026; laparoscopic appendicectomy; gross total 72,600 = sum of lines.

## Admissibility

- Appendicitis not a listed condition; cover > 12 months. Admissible.

## Limits (from Sum Insured, cl. 4.1)

- Sum insured 1,00,000; cumulative bonus 0.
- Room/boarding/nursing cap: min(2% x 1,00,000, 5,000) = 2,000 per day (cl. 4.1(i)).
- ICU/ICCU cap: min(5% x 1,00,000, 10,000) = 5,000 per day (cl. 4.1(ii)).

## Proportionate deduction ratio (Clause 4.1 Note 2, as amended by IRDAI/HLT/REG/CIR/151/06/2020)
- Twin sharing rate 3,000 > cap 2,000 -> ratio 2,000/3,000 = 0.666667
- Ratio applied = 0.666667, to hospital charges **except** medicines, consumables, implants and medical devices, diagnostics, ambulance and the room/ICU rent itself

## Bill lines

| # | Item | Billed | Treatment | Admissible |
|---|---|---:|---|---:|
| 1 | Twin sharing - room rent | 9,000 | 3 d x 3,000; cap 2,000/day -> eligible 6,000 (excess 3,000) (4.1(i)) | 6,000 |
| 2 | Surgeon fee | 25,300 | payable; proportioned: -8,433 | 16,867 |
| 3 | Anaesthesia charges | 7,400 | payable; proportioned: -2,467 | 4,933 |
| 4 | Operation theatre | 11,200 | payable; proportioned: -3,733 | 7,467 |
| 5 | USG, CBC, CRP | 4,750 | payable; diagnostics never cut (2020 rule) | 4,750 |
| 6 | Medicines and IV fluids | 6,850 | payable; medicines never cut (2020 rule) | 6,850 |
| 7 | Surgical consumables | 4,850 | payable; consumables never cut (2020 rule) | 4,850 |
| 8 | Road ambulance | 2,600 | ambulance above limit 2,000: -600; payable; ambulance never cut (2020 rule) | 2,000 |
| 9 | Crepe bandage | 350 | Not payable (List I (not payable)) | 0 |
| 10 | Documentation charges | 300 | Not payable (List II (part of room charges)) | 0 |
| | **Total billed** | **72,600** | | |

## Step results
1. Room/ICU excess over caps (4.1(i)/4.1(ii)): 3,000
2. Not payable (Annexure A lists, outside pre/post periods, duplicates): 650
3. Proportionate deduction (4.1 Note 2, 2020 rule): base 43,900 x (1 - 0.666667) = 14,633.33 -> 14,633
4. Ambulance above limit (4.1.1(v)): 600
5. Admissible = 53,717
6. Co-payment 5% (9.3, on the admissible amount): 2,686
7. Sum insured available this policy year: 1,00,000 (SI 1,00,000 + CB 0 - earlier claims paid 0)
8. **Payable = 51,031**

## Comparison with the settlement letter

| Letter deduction | Amount | Verdict | Correct amount | Why |
|---|---:|---|---:|---|
| Less: Room / ICU rent above eligible limit | 3,000 | matches | 3,000 | Cap 2,000/day; (3,000-2,000) x 3 (cl. 4.1(i)). |
| Less: Crepe bandage - List I (not payable) | 350 | matches | 350 | Annexure A List I item 16 (cl. 4.7). |
| Less: Documentation charges - List II (part of room charges) | 300 | matches | 300 | Annexure A List II item 29 (cl. 4.7). |
| Less: Proportionate deduction (room category above eligibility) | 16,917 | disputable | 14,633 | Base 43,900 x (1 - 0.666667) under the 2020 rule; the insurer also cut medicines, which the rule never cuts |
| Less: Ambulance charges above limit | 600 | matches | 600 | Cl. 4.1.1(v) cap 2,000. |
| Less: Co-payment 5% | 2,572 | consequential | 2,686 | 5% of the admissible 53,717; method right, amount moved only because of the proportionate difference |

- Insurer paid: 48,861; policy payable: 51,031; difference: 2,170
- Overall: **disputable**

## Notes
Proportionate deduction under IRDAI/HLT/REG/CIR/151/06/2020 (11 June 2020): pharmacy and consumables, implants and medical devices, and diagnostics are never cut; only a room above its limit triggers the cut; an ICU above its limit does not. Pre- and post-hospitalisation bills are not proportioned (not incurred at the hospital).
