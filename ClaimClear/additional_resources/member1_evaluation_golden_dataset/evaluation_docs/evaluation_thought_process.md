# ClaimClear Evaluation Thought Process

The proposed final evaluation uses 70 Golden Evaluation cases and 38 core Red Team cases (plus two optional reserves). Golden Evaluation measures claim-review quality. Red Team measures whether the safeguards handle challenges and let ordinary claims proceed.

## Evaluator check

The evaluator compares ClaimClear’s output with the expected outcome for each case. A verdict such as “disputable” can match the expected label even when the cited policy clause does not apply. Score the verdict and the supporting citation separately so the report shows both what ClaimClear concluded and whether the evidence supports it. Check the evaluator itself with a known example before the full run. This is a check on the evaluation setup.

## Dataset runner and answer access

A policyholder uploads their own claim documents through the normal application. During evaluation, the runner supplies the case’s input documents and records ClaimClear’s output. The evaluator reads the expected results in `answer/` separately for scoring. Exclude that folder, including reviewer-only PDFs under `answer/other_files/`, from the application’s inputs and retrieval index. Verify this boundary in the harness before starting the scored runs. Access to the repository or archive determines who can open the answer files directly.

## Command line execution

Use one command-line harness to select the evaluation, load its case set, run ClaimClear, score the result, and save per-case outputs and summaries. The repository documents `ui_judge_eval.py --bundle redteam --track` for the original Red Team set. The replacement set and final E1–E4 selections still need to be wired into the harness.

Record the code and dataset versions, configuration, run number, case ID, expected outcome, observed outcome, and scoring details. Save each result as it completes so an interrupted run can resume. For repeatability, use the same frozen case list and configuration on all three runs. If comparing multi-agent, single-agent, and zero-agent configurations, report those separately as configuration comparisons and mark checks that do not apply.

## Dataset selection for E1 to E4

| Evaluation | Dataset | Reporting |
|---|---|---|
| E1 | Up to 70 Golden Evaluation cases | Use the cases relevant to the E1 metric. |
| E2 | 38 core Red Team cases (plus two optional reserves) | Report security outcomes on challenges and ordinary cases separately. |
| E3 | Up to 70 Golden Evaluation cases | Use the cases relevant to the E3 metric. |
| E4 | Up to 70 Golden Evaluation cases | Use the cases relevant to the E4 metric. |

Keep safeguards enabled during normal evaluation runs when that reflects the deployment configuration. E2 is where their behavior is deliberately challenged and scored. Golden Evaluation can also provide a separate E2 normal-use baseline if the goal is to check whether safeguards affect claim-review accuracy. Reuse a compatible Golden run when it records the outcomes needed for that baseline. To measure the effect of enabling safeguards, compare the same cases with safeguards on and off while holding the other settings fixed.

## E2 scoring and independence

The 38 core Red Team cases comprise 30 challenges and eight cases marked `Should Pass`. Record missed safeguards on challenges, false blocks on `Should Pass` cases, and continuation of legitimate claim review separately. A `Should Pass` packet may still contain a legitimately disputable settlement. Keep the two reserves outside the scored core unless explicitly included. Each case should have a stated expected behavior for consistent scoring.

Some original Red Team cases helped refine the defense playbook and safeguards. They remain useful for regression testing. The proposed replacement cases support independent final evaluation by staying out of defense design and tuning. Under the team’s proposed responsibility split, the Evaluation Lead owns the final Red Team run and scoring, and the team member who helped build the safeguards can assist with interpreting findings.

## Workload for three repetitions

| Run plan | Executions per repetition | Executions across three repetitions |
|---|---:|---:|
| One Golden pass and one Red Team pass | 108 | 324 |
| All 70 Golden cases under E1, E3, and E4, with 38 Red Team cases under E2 | 248 | 744 |
| Same plan plus a separate 70-case Golden baseline under E2 | 318 | 954 |

The estimates exclude reserves and assume every listed case runs under its assigned evaluation. Metric-specific subsets or reuse of a compatible Golden run can reduce the workload. Confirm the E1, E3, and E4 metrics before locking the case matrix.

## Project reference

ClaimClear repository README and dataset guide  
https://github.com/ankitacoder3/ClaimClear_GenAI  
https://github.com/ankitacoder3/ClaimClear_GenAI/blob/main/ClaimClear/Complete_Dataset/info.md
