# Judge calibration: pilot (3 held-out cases)

5 Dec 2026 · for TM1 checklist item 5 (judge configuration and calibration) · run
`var/eval/ui_judge/20261205-164255` (local, not committed)

**Setup.** System: `openai/gpt-4.1-mini` (the `.env` default), guards on, fact-bound explainer. Cases: CC_EVAL_005,
006, 008 (Golden_Evaluation). Each judge graded the same saved answers (`--rejudge`), with the same prompt and
pass / partial / fail scale. Reference: Claude (Opus 5.5, in the Claude Code session) as a human proxy, grading by the
judge's own rubric.

## Results

| Case | Expected | What ClaimClear did | Reference (Claude) | GPT-6 Luna | Qwen 3.8 Flash | GLM 5.3 Flash |
|---|---|---|---|---|---|---|
| CC_EVAL_005 | disputable, ₹75,192 | ₹75,192.50, co-pay row disputable | pass | pass | pass | pass |
| CC_EVAL_006 | matches policy, ₹2,07,385 | ₹2,07,955; ECG row "not verifiable" (₹570); paid and co-pay right, no wrong grievance | **partial** | fail | fail | fail |
| CC_EVAL_008 | disputable, ₹38,172 | extraction failed, no figures | fail | fail | fail | fail |

| Judge | Family | Price / 1M tokens (in / out) | Agreement with reference | Cohen's kappa | Runs cleanly? |
|---|---|---|---|---|---|
| `openai/gpt-6-luna` | OpenAI (same as the system) | $0.10 / $0.50 | 2/3 (67%) | 0.50 | yes |
| `qwen/qwen3.8-flash` | Alibaba Qwen | $0.15 / $0.47 | 2/3 (67%) | 0.50 | only with a higher output cap |
| `z-ai/glm-5.3-flash` | Zhipu GLM | $0.15 / $0.50 | 2/3 (67%) | 0.50 | only with a higher output cap |

The three judges agree with each other on every case (kappa 1.00).

## What the pilot shows

1. **The pipeline works** for all three judges: one system run, then cheap re-grades.
2. **Reasoning models need a higher output cap.** With the judge's fixed 2,000-token cap, Qwen failed on 3/3 cases and
   GLM on 1/3: their hidden reasoning used the whole budget before the verdict. At 8,000 tokens both gave verdicts.
   The cap is now a setting: `CLAIMCLEAR_JUDGE_MAX_TOKENS` (default 2000). How to run everything:
   [judge_calibration_howto.md](judge_calibration_howto.md).
3. **The one disagreement is about "partial".** On CC_EVAL_006 the judges say fail; the reference says partial
   (headline wrong, but the paid amount, the co-pay and the no-grievance outcome right). The cheap judges are
   stricter than the reference on near-misses.
4. **Family.** GPT-6 Luna is OpenAI, the same family as the system model; the course brief asks for a judge from a
   different family. Qwen and GLM qualify.
5. **3 cases are too few** for kappa to mean anything; this is a smoke test, not the calibration.

## Next (the real calibration)

- 20–30 cases: a mix of pass, partial and fail, including red-team cases.
- Set `CLAIMCLEAR_JUDGE_MAX_TOKENS=8000` before using Qwen or GLM.
- Reference labels by Claude as the proxy, with a person spot-checking the disagreements.
- Pick the judge with the highest kappa from a different family than the system; the cheaper one on a tie.
