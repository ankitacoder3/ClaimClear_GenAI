# ClaimClear evaluation summary (20261206_run2_subset46)

Models: system `openai/gpt-6-luna`, extraction `openai/gpt-6-luna`, judge `google/gemini-3.1-flash-lite` · cases: subset46 (46 Golden Evaluation)

| Run | Arms | Cases | Payable right | Verdict right | Judge P / P / F | Errors | Median / p95 s | Cost |
|---|---|---:|---:|---:|---|---:|---|---:|
| baseline | E1 C2; E2 defences on; E3 playbook off; E4 Signature 1 on; E4 Signature 2 on (fact_bound) | 46 | 23/46 | 19/46 | 13 / 16 / 17 | 0 | 57.0 / 78.7 | – |
| e1_c0 | E1 C0 fixed workflow | 46 | 23/46 | 19/46 | 15 / 14 / 17 | 0 | 49.6 / 92.4 | $0.157 |
| e1_c1 | E1 C1 single agent | 46 | 25/46 | 23/46 | 15 / 18 / 13 | 0 | 70.9 / 104.5 | $0.599 |
| e2_off | E2 defences off | 46 | 24/46 | 20/46 | 13 / 20 / 13 | 0 | 36.6 / 47.2 | – |
| e3_on | E3 playbook on | 46 | 23/46 | 20/46 | 14 / 16 / 16 | 0 | 46.9 / 84.1 | $0.213 |
| e4_sig2_off | E4 Signature 2 off (free) | 46 | 22/46 | 20/46 | 14 / 17 / 14 | 1 | 47.5 / 107.5 | $0.213 |
