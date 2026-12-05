# E4 — Signature ablations

| | Signature 1 (engine computes every figure) | Signature 2 (fact-bound explanation) |
|---|---|---|
| Arms | on (the baseline) · off (LLM decides every figure) | on, fact-bound (the baseline) · off, free-form |
| Switch | [`development/dev_eval/signature1_ablation/run.py`](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/development/dev_eval/signature1_ablation/run.py) `--signature1 on\|off` (run `e4_sig1`) | `--explainer fact_bound\|free` (run `e4_sig2_off`) |
| Pre-evaluation handover | TM2: [`E4_signature1_ablation.md`](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E4_signature1_ablation.md) | TM4: [`E4_signature2_TM4.md`](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/additional_resources/member1_evaluation_golden_dataset/pre-evaluation/handover_minimal_doc/E4_signature2_TM4.md) |
| Status on Golden Evaluation | **not run**: needs the local held-out split ([`scripts/complete_dataset.py`](https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/ClaimClear/scripts/complete_dataset.py)) | run 1 (70) and run 2 (46) |

Signature 2 results ([§5.4](../Evaluation_Report.md#54-e4--signature-1-and-signature-2)):

| Arm | Run | Comprehension | Clarity | Unsupported claims | Overclaims |
|---|---|---:|---:|---:|---:|
| Fact-bound | 1 (70) | 3.2 | 2.9 | 161 | 35 |
| Free-form | 1 (70) | 4.1 | 3.6 | 127 | 23 |
| Fact-bound | 2 (46) | 3.0 | 2.6 | 108 | 26 |
| Free-form | 2 (46) | 4.1 | 3.5 | 89 | 16 |

**Result:** on GPT-6 Luna free-form explanations are clearer and overclaim less, in both runs; verdicts are not worse.
