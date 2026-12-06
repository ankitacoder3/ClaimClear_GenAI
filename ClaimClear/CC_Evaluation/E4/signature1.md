# E4 Signature 1: engine + matcher vs LLM-only

Signature 1 is "reproduce the insurer's arithmetic". **On** (the design, and the baseline of this evaluation): the
settlement engine computes the policy-correct settlement and the matcher tries 51 calculation methods on every letter
row, so tested code gives every verdict and rupee figure. **Off** (the ablation): one LLM call per case judges every
row itself.

| | |
|---|---|
| Runner | [`development/dev_eval/signature1_ablation/run.py`](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/development/dev_eval/signature1_ablation/run.py) `--signature1 on\|off\|both` |
| Pre-evaluation handover | [`E4_signature1_ablation.md`](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E4_signature1_ablation.md) |
| Signature 1 status | **not run on Golden Evaluation** (constraint below) |

## Constraint: why it was not run on Golden Evaluation

The ablation runner does not read the case PDFs. It reads a structured version of each case: the document roles, the
insurer's policy record, the claim history, and the bill and the settlement letter as data. That structured version
is not available for the 70 held-out Golden Evaluation cases, so the runner cannot be pointed at them as it is.

What it would take, for the record:

| Needed | For the 70 held-out cases |
|---|---|
| Case index with document roles | can be built from the file names |
| Expected answers | available (`gold.json`) |
| Policy record and claim history | to be read from each policy schedule and supporting document |
| Bill and letter as data | the existing parser reads the 40 generated cases; the 13 synthetic and 17 new cases need a new one |

**Next step:** build the structured version for the 40 generated held-out cases and run Signature 1 on and off.

## Supporting evidence: the handover run on development cases

The Signature 1 owner ran the ablation on the **42 Golden Development cases**, three times per configuration, with the
same scorer. These are development cases, not held-out ones, so this is supporting evidence, not an evaluation result.

| Signature 1 | Overall verdict right | Row verdicts right | Disputable within ₹1 | False disputes (rows) | LLM cost per run | Median s |
|---|---:|---:|---:|---:|---:|---:|
| **On** (engine + matcher) | **40/42** (all 3 runs) | **89/94** | **37/40** | **1/67** | none | 0.5–0.9 |
| Off (LLM only, `gpt-4.1-mini`) | 20–24/42 | 58–61/94 | 18–19/42 | 8–11/67 | ≈ $0.10 | 3.7–3.9 |

The engine nearly doubles verdict accuracy, reproduces almost every disputable amount to the rupee and raises far fewer
false disputes, with no LLM cost in this step.

Results:
[ON](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/development/dev_eval/signature1_ablation/results/signature1_on_2026-11-24_1813.md) ·
[OFF](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/development/dev_eval/signature1_ablation/results/signature1_off_2026-11-24_1835.md) ·
[history.csv](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/development/dev_eval/signature1_ablation/results/history.csv)
