# ClaimClear Red Team Replacement Rationale

## How the original cases supported development

The *original 40 Red Team cases* were created to help develop *ClaimClear’s defenses* against the behaviors those cases demonstrated. Some of the cases also helped **refine the defense playbook** and several of the project’s current security safeguards. The original set therefore served as a *development resource*. It gave the team concrete examples to work from while building and refining the safeguards.

## Why replace the set for final evaluation?

**The project guide recommended assigning Red Team case design and security defense development to different team members.** The team member who developed the defenses was also involved in creating the original Red Team cases. For the final evaluation, the Evaluation Lead took ownership of creating a **fresh set of 38 replacement cases**.

A few of the original cases were used directly to tune the defense playbook. Reusing those cases in the final assessment would make it difficult to tell whether a safeguard *generalizes beyond the examples used to refine it*. The replacement set gives the team a way to assess that separately.

## How the replacement set supports independent evaluation

- **Fresh cases for familiar behaviors.** Where a behavior appeared during development, a new case tests whether the safeguard handles a different instance of the same problem.
- **Scenarios outside the development examples.** The set can also include scenarios the development cases did not cover, allowing the team to assess how the existing safeguards respond.
- **Reserved for final evaluation.** Keeping the 38 replacement cases out of playbook and safeguard development allows the team to assess the defenses on cases that did not inform their design or tuning.

## Reference

- **Red Team plan** — [red_team_plan.md](red_team_plan.md) documents the threat mapping, case allocation, and evaluation rules. Repository location: `ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/red_team_plan.md`.

- **Red Team case mapping** — `ClaimClear/Complete_Dataset/Red_Team/Reference.xlsx`.
- **Overall dataset mapping** — The workbook covering all splits will be at `ClaimClear/additional_resources/member1_evaluation_golden_dataset/golden_dataset_docs/Reference_v3.xlsx`.
