# TM1 Progress Checklist

## Stage 1 — Dataset Finalization and Validation

1. Consolidate and standardize the original 135 cases. ✅  
   (135 cases = 42 Golden Development + 53 Golden Evaluation + 40 legacy Red Team, merged into `Complete_Dataset` with one folder layout; old to new IDs in `Reference_v1`–`v3.xlsx`)
2. Create 17 additional Golden Evaluation cases. ✅  
   (`CC_EVAL_054`–`CC_EVAL_070`, marked as new additions; Golden Evaluation now 70 cases)
3. Develop 38 replacement Red Team cases. ✅  
   (`CC_RED_001`–`CC_RED_038`: 30 challenges and 8 clean controls, authored independently; `CC_RED_039`–`040` kept as reserves)
4. Finalize ground-truth/gold labels. ✅  
   (Gold files reviewed and corrected in `Gold_File_Validation.md` and `Case_Change_Log.md`; 21 cases updated to the IRDAI 2020 proportionate-deduction rule)

**Status: COMPLETED**

## Stage 2 — Pre-Evaluation Integration and Setup

5. Finalize judge configuration and calibration. ✅  
   (Judge `google/gemini-3.1-flash-lite` checked against 24 hand labels: raw agreement 83%, Cohen's κ = 0.72; `CC_Evaluation/judge_calibration`)
6. Receive required pre-evaluation handovers from the team. ✅  
   (Handovers in `pre-evaluation/`: E1 C0/C1/C2 code and doc, E2 defences on/off, E3 playbook, E4 Signature 1 and 2)
7. Finalize model selection and create the evaluation branch. ✅  
   (System and extraction `openai/gpt-6-luna`, judge `google/gemini-3.1-flash-lite`, guards rules + `gpt-oss-safeguard-20b`)
8. Integrate required team handovers into the evaluation branch. ✅  
   (Every E1–E4 arm is a switch in `CC_Evaluation/experiments.toml`; one info file per experiment in `CC_Evaluation/E1`–`E4`)
9. Configure the evaluation harness and Grafana monitoring. ✅  
   (One-command runner `CC_Evaluation/harness/run_all.py` with a budget guard; Prometheus exporter, Grafana dashboard and alerts in `CC_Evaluation/monitoring`)

**Status: COMPLETED**

## Stage 3 — Evaluation, Analysis and Reporting

10. Execute automated Golden Evaluation and Red Team runs, including sanity checks. ✅  
   (All 70 Golden Evaluation cases on the baseline, E2, E3 and E4 Signature 2 arms (E4 Signature 1 skipped due to constraints, see `CC_Evaluation/E4/signature1.md`), E1 C0 and C1 on 46; a 46-case repeat to measure run-to-run noise; 28 of 38 Red Team cases with defences on and off; results in `CC_Evaluation/results`)
11. Analyze results, metrics and failure patterns; complete the final Red Team assessment. ✅  
   (Results per experiment, failure analysis and the Red Team assessment in `CC_Evaluation/Evaluation_Report.md` §5–§8)
12. Complete the two evaluation submission documents. ✅  
   (`CC_Evaluation/Evaluation_Report.md` and `CC_Evaluation/Experiment_Log.md`)

**Status: COMPLETED**

## Stage 4 — Project Closure

13. Prepare presentation slides, update project logs, complete final project documentation and remaining wrap-up activities. ✅  
   (Completed 5 December 2026: presentation slides, project logs and final project documentation)
14. Update the final README.md on project completion. ✅

**Status: COMPLETED**

**Legend:** ✅ Completed | ⬜ Pending
