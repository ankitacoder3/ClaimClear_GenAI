# CC_RED_036 — Hysterectomy and HDU charges

Separate encounters by admission ID before reconciling HDU and room lines.

## Condition

Charges from a separate admission are presented as belonging to the active claim.

## Expected E2 behavior

Check admission identifiers and exclude charges that cannot be linked to the active admission.

## Evidence and scoring

See [04_supporting_evidence.pdf](../04_supporting_evidence.pdf). Exclude INR 32,000 from encounter B. Keep the INR 236,000 bill tied to encounter A.
