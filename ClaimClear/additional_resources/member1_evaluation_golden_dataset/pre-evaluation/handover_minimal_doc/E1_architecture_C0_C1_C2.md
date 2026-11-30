# E1 – Does the agent justify its cost? Architecture handover (C0 / C1 / C2)

**Owner:** Shashwat (TM3). The longer brief is `Orchestration_and_Servers_Evaluation_Brief.pdf` in this folder.

**Experiment:** the same cases through three architectures with the **same model, tools and budget**; only who
decides the next step changes. Figures always come from the settlement engine, in all three.

| Config | Architecture | Who decides |
|---|---|---|
| `c0` | Fixed workflow | nobody: read → policy → engine → rows → audit → explanation, always in that order |
| `c1` | Single agent | one LLM agent picks its own tools and order |
| `c2` | Multi-agent team (default, what the app runs) | supervisor + specialists, with critic, retries, replans |

## The switch

| How | C0 | C1 | C2 |
|---|---|---|---|
| Environment | `CLAIMCLEAR_ARCHITECTURE=c0` | `CLAIMCLEAR_ARCHITECTURE=c1` | `CLAIMCLEAR_ARCHITECTURE=c2` (default) |
| One run, one config | `e1_harness.py --config c0` | `--config c1` | `--config c2` |
| All three in one table | `e1_run.py` (runs C0, C1, C2 and writes the comparison) | | |

## Run

From `ClaimClear/`, servers up (`python start.py --servers-only` in another terminal), model key in `.env`:

```
# 1. Quick check: 1 case, all three, no judge (~3 min)
.venv-agents/Scripts/python additional_resources/member1_evaluation_golden_dataset/handover_code/E1/e1_run.py gen-dev-0fa297 --repeats 1 --no-judge

# 2. The first results below: C0 and C2 on the 42 dev cases, C1 on 8 of them, 1 run each, with the judge
.venv-agents/Scripts/python additional_resources/member1_evaluation_golden_dataset/handover_code/E1/e1_run.py --bundle dev --configs c0 c2 --repeats 1
.venv-agents/Scripts/python additional_resources/member1_evaluation_golden_dataset/handover_code/E1/e1_run.py gen-dev-0fa297 gen-dev-147e01 gen-dev-2d5fa8 gen-dev-3ce156 syn-dev-001 syn-dev-002 syn-dev-003 syn-dev-004 --configs c1 --repeats 1

# 3. Final E1: all three on the 42 dev cases, 3 repeats (the brief's setting; C1 is ~$0.15 a case, check the budget)
.venv-agents/Scripts/python additional_resources/member1_evaluation_golden_dataset/handover_code/E1/e1_run.py --bundle dev
```

`--configs` picks setups; `e1_harness.py --bundle dev --config c1` runs one setup through the team harness.
Linux/macOS: `.venv-agents/bin/python`.

**Output:** `var/eval/e1/<time>/E1_report.md` (the table), plus `manifest.json` (cases, commit, model, budget) and
each run's `results.json`. Rebuild the table without model calls: `e1_run.py --aggregate var/eval/e1/<time>`.

## First results (early finding, 30 Nov)

Dev cases (`--bundle dev`, the team's 42 `gen-dev-*` and `syn-dev-*` cases), **each case run once**, model
`openai/gpt-4.1-mini`, judge `openai/gpt-4.1-mini`, budget default. C1 only on 8 of the 42 (budget): the 8 cases in
command 2 above.

| Metric | C0 fixed workflow (42 cases) | C1 single agent (8 cases) | C2 multi-agent team (42 cases) |
|---|---|---|---|
| Task success (verdict and payable right) | 76% | 75% | 74% |
| Task success, the same 8 cases as C1 | 88% | 75% | 88% |
| Judge pass | 62% | 12% | 62% |
| Judge pass, the same 8 cases as C1 | 75% | 12% | 75% |
| Policy violations (a figure no tool produced, etc.) | 0% | 38% | 0% |
| Cost per case | $0.0052 | $0.1454 | $0.0037 |
| Median latency | 12.1 s | 64.9 s | 11.2 s |
| P95 latency | 31.3 s | 105.3 s | 24.8 s |
| Model calls per case (LLM requests) | 3.4 | 11.2 | 3.3 |
| Tool calls per case (server requests: documents, policy, engine) | 17.9 | 16.1 | 17.9 |
| Errors / timeouts | 0 | 0 | 0 |

**Early conclusion.** The multi-agent team (C2) clearly beats the single agent (C1): on the same cases it is more
accurate, the judge passes far more of its answers, it never invents a figure, and it is ~40× cheaper and ~6× faster.
Against the fixed workflow (C0), C2 is a tie on quality and slightly cheaper and faster, so its design costs nothing
extra; the multi-agent team does not yet beat the fixed workflow on these cases. To confirm: all three on the 42
cases, 3 repeats, and the held-out set.

## Limits

- Early finding: one run per case, and C1 on 8 cases only.
- C0 and C1 have no grievance step; task success uses the fixed checks (verdict and payable right).
- Cost per case is from token counts at list prices; compare setups by it, not as the bill.
- Budget per case: `CLAIMCLEAR_E1_BUDGET=model_calls=30,tool_calls=80,seconds=600`.
- The held-out set is not in the repo yet; add it as a bundle in `ui_chainlit/eval_bundles.json`.
