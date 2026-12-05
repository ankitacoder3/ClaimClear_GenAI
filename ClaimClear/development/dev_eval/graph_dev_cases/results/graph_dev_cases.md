# Multi-agent graph: development cases

Every dev case through `claimclear_graph` and the real MCP servers, scored with `development/dev_eval/dev_cases/run.py:score` (the same answers and rules as the fixed-workflow C0 run)  (# Project restructuring #1). Questions left unanswered; grievances rejected at the gate (nothing filed).

| Cases | Ran to the end (audit produced) | Overall verdict right | Row verdicts right | Payable right (±₹1) | Disputable right (±₹1) | Same overall verdict as C0 |
|---|---|---|---|---|---|---|
| 42 | 42 | 41/42 | 90/93 | 31/31 | 40/40 | 42/42 |

Outcomes: {'needs_information': 2, 'grievance_declined': 18, 'no_grievance': 22}. Grievances offered at the gate: 18. Replans: 0. Critic draft failures: 0.

| Case | Outcome | Expected | Graph | C0 | Questions left open | Critic | Seconds |
|---|---|---|---|---|---|---|---|
| gen-dev-0fa297 | needs_information | not_verifiable | not_verifiable ✓ | not_verifiable | Q-ROOM-PRICING | passed | 1.59 |
| gen-dev-147e01 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.75 |
| gen-dev-2d5fa8 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.89 |
| gen-dev-3ce156 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.84 |
| gen-dev-50b4e6 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 1.1 |
| gen-dev-54ac32 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.8 |
| gen-dev-673d78 | no_grievance | inconsistent_documents | inconsistent_documents ✓ | inconsistent_documents | - | passed | 0.76 |
| gen-dev-6a82b1 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.96 |
| gen-dev-6ad373 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.84 |
| gen-dev-81d177 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.89 |
| gen-dev-821b7c | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.81 |
| gen-dev-9e8683 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.62 |
| gen-dev-a0a2f1 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 1.01 |
| gen-dev-acf2ec | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.92 |
| gen-dev-b4331d | no_grievance | not_verifiable | not_verifiable ✓ | not_verifiable | - | passed | 0.93 |
| gen-dev-c1c12e | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.71 |
| gen-dev-c7b1bc | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.69 |
| gen-dev-e795d7 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.87 |
| gen-dev-e8b46c | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.58 |
| gen-dev-f312d4 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.86 |
| syn-dev-001 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 2.72 |
| syn-dev-002 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.47 |
| syn-dev-003 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.64 |
| syn-dev-004 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.38 |
| syn-dev-005 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.61 |
| syn-dev-006 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.45 |
| syn-dev-007 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 3.2 |
| syn-dev-008 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.58 |
| syn-dev-009 | no_grievance | not_verifiable | not_verifiable ✓ | not_verifiable | - | passed | 0.57 |
| syn-dev-010 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.43 |
| syn-dev-011 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.36 |
| syn-dev-012 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.4 |
| syn-dev-013 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.59 |
| syn-dev-014 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.45 |
| syn-dev-015 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.36 |
| syn-dev-016 | grievance_declined | disputable | disputable ✓ | disputable | - | passed | 0.61 |
| syn-dev-017 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 2.85 |
| syn-dev-018 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.35 |
| syn-dev-019 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.54 |
| syn-dev-020 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.36 |
| syn-dev-021 | needs_information | matches_policy | not_verifiable ✗ | not_verifiable | Q-ADMISSION | passed | 1.93 |
| syn-dev-022 | no_grievance | matches_policy | matches_policy ✓ | matches_policy | - | passed | 0.46 |
