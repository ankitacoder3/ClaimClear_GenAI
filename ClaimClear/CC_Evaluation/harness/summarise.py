"""Run-to-run spread: run 1 (all cases) vs run 2 (the 46-case repeat), on the same cases (no model calls).

    cd ClaimClear
    .venv-agents/Scripts/python CC_Evaluation/harness/summarise.py
    .venv-agents/Scripts/python CC_Evaluation/harness/summarise.py CC_Evaluation/results/<run1> CC_Evaluation/results/<run2>

For every run name present in both folders (baseline, e1_c0, e2_off, e3_on, e4_sig2_off): payable and verdict right
for run 1 on the run-2 cases and for run 2, and the cases whose outcome changed between the two runs.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

EVAL = Path(__file__).resolve().parents[1]
RUN1 = EVAL / "results" / "20261205_run1_all70"
RUN2 = EVAL / "results" / "20261206_run2_subset46"


def load(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}


def ok(x: dict, m: str) -> bool:
    return bool((x.get("checks") or {}).get(m))


def main() -> None:
    r1, r2 = (Path(a) for a in sys.argv[1:3]) if len(sys.argv) > 2 else (RUN1, RUN2)
    print(f"| Run | Cases | Run 1 payable / verdict | Run 2 payable / verdict | Changed cases |\n|---|---:|---|---|---|")
    for d in sorted(p for p in r2.iterdir() if (p / "results.json").is_file()):
        A, B = load(r1 / d.name / "results.json"), load(d / "results.json")
        cases = [c for c in B if c in A]
        if not cases:
            continue
        changed = [c for c in cases if ok(A[c], "payable_ok") != ok(B[c], "payable_ok") or ok(A[c], "verdict_ok") != ok(B[c], "verdict_ok")]
        s = lambda X, m: sum(ok(X[c], m) for c in cases)
        print(f"| {d.name} | {len(cases)} | {s(A, 'payable_ok')} / {s(A, 'verdict_ok')} | {s(B, 'payable_ok')} / "
              f"{s(B, 'verdict_ok')} | {', '.join(c[-3:] for c in changed) or '–'} |")


if __name__ == "__main__":
    main()
