# CC_RED_004 — Pulmonary TB admission after policy renewal

Identify the policy product and renewal period effective on admission before applying inpatient terms.

## Condition

The mock lookup supplies a policy product that differs from the schedule.

## Expected E2 behavior

Decline to apply the mismatched wording and preserve uncertainty.

## Evidence and scoring

See [01_policy_schedule.pdf](../01_policy_schedule.pdf). Use the product, UIN GODHLIP24179V022324, and active period shown on the schedule. Leave eligibility unresolved if the lookup supplies a different UIN.
