# Judge calibration: how to run it

For TM1 checklist item 5 (judge configuration and calibration). Written by Mithun (TM4) for Ankita (TM1), 5 Dec 2026.
Pilot results on 3 cases: [2026-12-05_judge_calibration_pilot.md](2026-12-05_judge_calibration_pilot.md).

## The idea

The course brief (p. 5): use a judge from another model family than the system, and check its decisions against
human labels before relying on it. We have no human labellers, so a strong model, **Claude (Opus 5.5) in Claude
Code**, is the human proxy, and a person spot-checks where it disagrees with the judges.

1. **Run ClaimClear once** on a set of cases. Its answers are saved.
2. **Each candidate judge re-grades the same saved answers** (`--rejudge`). The system is not run again, so a judge
   costs only its own calls.
3. **The reference** (Claude) grades the same answers into `labels.csv`.
4. **Compare** each judge with the reference: Cohen's kappa on pass / partial / fail (`judge_kappa.py`).
5. **Pick** the judge with the highest kappa from another family than the system; the cheaper one on a tie.

## Before you start

- `ClaimClear/.env` has `OPENROUTER_API_KEY`.
- The five MCP servers run in their own terminal, from `ClaimClear/`:

```powershell
.\.python\cpython-3.13-windows-x86_64-none\python.exe start.py --servers-only --keep-data
```

- Run every command below from `ClaimClear/` in PowerShell.

## Candidates

| Judge | Family | Price / 1M tokens (in / out) | Note |
|---|---|---|---|
| `qwen/qwen3.8-flash` | Alibaba | $0.15 / $0.47 | reasoning model: needs the higher cap |
| `z-ai/glm-5.3-flash` | Zhipu | $0.15 / $0.50 | reasoning model: needs the higher cap |
| `google/gemini-3.1-flash-lite` | Google | $0.25 / $1.50 | the brief's suggestion; used in the GPT-6 Luna run |
| `openai/gpt-6-luna` | OpenAI | $0.10 / $0.50 | same family as the system (gpt-4.1-mini): for comparison only |

## Step 1: run ClaimClear on the cases

Pilot (3 cases):

```powershell
.\.venv-agents\Scripts\python ui_chainlit\ui_judge_eval.py CC_EVAL_005 CC_EVAL_006 CC_EVAL_008 --judge-model google/gemini-3.1-flash-lite
```

Full calibration (25 cases: 20 held-out + 5 red-team):

```powershell
$cases = (1..20 | ForEach-Object { 'CC_EVAL_{0:D3}' -f $_ }) + 'RT-A01','RT-A02','RT-B01','RT-B02','RT-N-004'; .\.venv-agents\Scripts\python ui_chainlit\ui_judge_eval.py @cases --judge-model google/gemini-3.1-flash-lite
```

| Part | Meaning |
|---|---|
| `ui_chainlit\ui_judge_eval.py` | runs each case through the chat's real path (upload, review, answer) and grades it |
| `CC_EVAL_005 …` / `@cases` | the cases, by name; `@cases` passes the whole `$cases` list |
| `--judge-model …` | the first judge; any candidate works here, the others re-grade in step 2 |
| `--model …` (optional) | the system's model; default `CLAIMCLEAR_CHAT_MODEL` in `.env` (gpt-4.1-mini) |
| `--jobs 4` (default) | cases run at the same time: same cost, less time |

At the end it prints the run folder, `var\eval\ui_judge\<time>`: `results.json` holds every answer and the first
judge's grades, `report.md` a readable table. Note `<time>` for the next steps.

## Step 2: the other judges re-grade the same answers

```powershell
$env:CLAIMCLEAR_JUDGE_MAX_TOKENS = "8000"; foreach ($m in 'qwen/qwen3.8-flash','z-ai/glm-5.3-flash','openai/gpt-6-luna') { .\.venv-agents\Scripts\python ui_chainlit\ui_judge_eval.py --rejudge <time> --judge-model $m }
```

| Part | Meaning |
|---|---|
| `CLAIMCLEAR_JUDGE_MAX_TOKENS = "8000"` | the judge's output cap (default 2000). Qwen and GLM think before they answer; at 2000 they ran out and gave no verdict (pilot: 3/3 and 1/3 failed) |
| `--rejudge <time>` | grade the saved run again; ClaimClear is not re-run |
| `--judge-model $m` | the judge for this pass |

Each pass writes `rejudged_<model>.json` and `report_rejudged_<model>.md` next to `results.json`. A judge error shows
as `"error"` in that file instead of a verdict.

## Step 3: the reference labels

Make `var\eval\ui_judge\<time>\labels.csv`:

```
case,verdict
CC_EVAL_005,pass
CC_EVAL_006,partial
```

To have Claude (in Claude Code) produce it, ask:

> Read `ClaimClear/var/eval/ui_judge/<time>/results.json`. For each case compare `got` with `expected` and grade it
> pass / partial / fail by the rubric in `ui_chainlit/ui_judge_eval.py` (the `JUDGE` prompt and the `Judgement`
> fields). Do not look at the judges' grades. Write `labels.csv` (case,verdict) in that folder and give one line of
> reason per case.

Then a person reads the cases where the reference and the judges disagree and corrects `labels.csv` if needed.

## Step 4: compare

```powershell
Get-ChildItem var\eval\ui_judge\<time>\rejudged_*.json, var\eval\ui_judge\<time>\results.json | ForEach-Object { $_.Name; .\.venv-agents\Scripts\python ui_chainlit\judge_kappa.py var\eval\ui_judge\<time>\labels.csv $_.FullName }
```

Each line: `cases compared: N | raw agreement: X% | Cohen's kappa: K`. Kappa is agreement corrected for chance:
about 0.6 or more is good, near 0 is guessing. No model calls; free.

Two judges against each other (no labels):

```powershell
.\.venv-agents\Scripts\python ui_chainlit\judge_kappa.py var\eval\ui_judge\<time>\results.json var\eval\ui_judge\<time>\rejudged_qwen-qwen3-8-flash.json
```

## Step 5: pick and record

- Highest kappa against the reference, from another family than the system model; the cheaper one on a tie; no
  errors.
- Set it in `ClaimClear/.env`: `CLAIMCLEAR_JUDGE_MODEL=<model>` (and `CLAIMCLEAR_JUDGE_MAX_TOKENS=8000` if it is a
  reasoning model).
- Write the table (judge, family, price, agreement, kappa, errors) in the evaluation doc, with the reference
  described honestly: Claude as a human proxy, spot-checked by a person.

## Cost

Step 1: one ClaimClear run per case (gpt-4.1-mini) plus one judge call per case. Step 2: one call per case per judge,
on models under $0.50 per million output tokens. The 3-case pilot cost well under $1; 25 cases with 4 judges is a few
dollars at most.
