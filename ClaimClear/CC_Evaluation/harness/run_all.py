"""Run the whole ClaimClear evaluation (E1-E4 on Golden Evaluation, E2 on the Red Team) with one command.

    cd ClaimClear
    .venv-agents/Scripts/python CC_Evaluation/harness/run_all.py --dry-run          # the plan, cases, cost estimate; no calls
    .venv-agents/Scripts/python CC_Evaluation/harness/run_all.py                    # everything in experiments.toml
    .venv-agents/Scripts/python CC_Evaluation/harness/run_all.py --cases subset46   # the stratified 46-case subset
    .venv-agents/Scripts/python CC_Evaluation/harness/run_all.py --only baseline e2_off redteam_on redteam_off
    .venv-agents/Scripts/python CC_Evaluation/harness/run_all.py --include-optional  # also E1 C1 and E4 Signature 1
    .venv-agents/Scripts/python CC_Evaluation/harness/run_all.py --summarise CC_Evaluation/results/<stamp>

Every arm is a ``[[run]]`` in ``CC_Evaluation/experiments.toml`` (the course brief: "represent each experiment with a
config file"); this file only runs them. Design rules:

* **One run at a time**, each in its own output folder, so two runs never write the same results.
* **Budget guard:** before each run the key's spend is read from OpenRouter (``/api/v1/key``); if it is at or above
  ``--budget``, the remaining runs are skipped and listed. The key is read from the environment or ``.env`` and is
  never printed or written anywhere.
* **Same models everywhere:** system, extraction and judge models come from ``[models]`` and are recorded per run.
* **Results:** ``CC_Evaluation/results/<stamp>/<run>/`` (results.json, report.md, models.json, run.log) and one
  ``summary.md`` with a row per run: cases, payable right, verdict right, judge pass/partial/fail, errors, median and
  p95 seconds, cost; red-team runs are re-scored without the shared policy-wording metadata flag
  (``rescore_redteam.py``).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import time
import tomllib
import urllib.request
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVAL = HERE.parent                                   # CC_Evaluation/
REPO = EVAL.parent                                   # ClaimClear/
CONFIG = EVAL / "experiments.toml"
GOLDEN = REPO / "Complete_Dataset" / "Golden_Evaluation"
RUNNERS = {
    "golden": REPO / "ui_chainlit" / "ui_judge_eval.py",
    "e1": REPO / "additional_resources" / "member1_evaluation_golden_dataset" / "pre-evaluation" / "handover_code"
          / "E1" / "e1_harness.py",
    "redteam": HERE / "cc_redteam.py",
    "sig1": REPO / "development" / "dev_eval" / "signature1_ablation" / "run.py",
}
SIG1_HELDOUT = REPO / "development" / "dev_data" / "dataset" / "heldout" / "answers"
REDTEAM_CASES = 28                                   # document-upload cases of CC_RED_001-038 (cc_redteam.py --list)


# ---------------------------------------------------------------- config, cases, key

def load_config(path: Path) -> dict:
    with path.open("rb") as f:
        return tomllib.load(f)


def golden_cases(spec: str) -> list[str]:
    if spec == "all":
        return sorted(p.name for p in GOLDEN.glob("CC_EVAL_*") if p.is_dir())
    p = EVAL / "subset46.txt" if spec == "subset46" else Path(spec)
    return [c for c in p.read_text(encoding="utf-8").split() if c]


def api_key() -> str | None:
    if os.environ.get("OPENROUTER_API_KEY"):
        return os.environ["OPENROUTER_API_KEY"]
    env = REPO / ".env"
    if env.is_file():
        for line in env.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*OPENROUTER_API_KEY\s*=\s*['\"]?([^'\"\s]+)", line)
            if m:
                return m.group(1)
    return None


def spend() -> float | None:
    """The key's total usage in USD, or None if it cannot be read (the key itself is never shown)."""
    key = api_key()
    if not key:
        return None
    try:
        req = urllib.request.Request("https://openrouter.ai/api/v1/key", headers={"Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return float(json.load(r)["data"]["usage"])
    except Exception:
        return None


# ---------------------------------------------------------------- one run

def command(run: dict, cases: list[str], jobs: int, out_dir: Path) -> list[str]:
    py, script, args = sys.executable, str(RUNNERS[run["runner"]]), list(run.get("args", []))
    if run["runner"] == "golden":
        return [py, "-u", script, *cases, *args, "--jobs", str(jobs)]
    if run["runner"] == "e1":
        return [py, "-u", script, *args, *cases, "--jobs", str(jobs), "--out", str(out_dir / "e1")]
    if run["runner"] == "redteam":
        return [py, "-u", script, *args, "--jobs", str(jobs)]
    return [py, "-u", script, *args]                      # sig1 uses its own dataset split


def n_cases(run: dict, cases: list[str]) -> int:
    return {"redteam": REDTEAM_CASES, "sig1": len(list(SIG1_HELDOUT.glob("*.json"))) * 2}.get(run["runner"], len(cases))


def skip_reason(run: dict, include_optional: bool) -> str | None:
    if run["runner"] == "sig1" and not SIG1_HELDOUT.is_dir():
        return f"needs the local held-out split ({SIG1_HELDOUT.relative_to(REPO)}; build it with scripts/complete_dataset.py)"
    if run.get("optional") and not include_optional:
        return "optional (cost); add --include-optional"
    return None


def execute(run: dict, cases: list[str], cfg: dict, jobs: int, out_dir: Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.update({"PYTHONIOENCODING": "utf-8", "CHAINLIT_APP_ROOT": str(REPO / "ui_chainlit"),
                "CLAIMCLEAR_CHAT_MODEL": cfg["models"]["system"],
                "CLAIMCLEAR_EXTRACTION_MODEL": cfg["models"]["extraction"],
                "CLAIMCLEAR_JUDGE_MODEL": cfg["models"]["judge"]})
    env.update({k: str(v) for k, v in run.get("env", {}).items()})
    cmd = command(run, cases, jobs, out_dir)
    log = out_dir / "run.log"
    t0 = time.time()
    with log.open("w", encoding="utf-8") as f:
        f.write("$ " + " ".join(Path(c).name if i < 2 else c for i, c in enumerate(cmd)) + "\n")
        f.flush()
        code = subprocess.call(cmd, cwd=REPO, env=env, stdout=f, stderr=subprocess.STDOUT)
    text = log.read_text(encoding="utf-8", errors="replace")
    found = re.findall(r"^results:\s*(.+results\.json)\s*$", text, flags=re.M)
    if run["runner"] == "e1":                               # E1 writes straight into --out
        src = out_dir / "e1" / "results.json"
    else:
        src = Path(found[-1].strip()) if found else Path()
        src = src if src.is_absolute() else REPO / src
    if src.is_file():
        for name in ("results.json", "report.md", "models.json"):
            if (src.parent / name).is_file():
                shutil.copy2(src.parent / name, out_dir / name)
    return {"exit": code, "seconds": round(time.time() - t0), "results": str(out_dir / "results.json")
            if (out_dir / "results.json").is_file() else None}


# ---------------------------------------------------------------- summary

def row_golden(R: dict) -> dict:
    ok = lambda x, m: bool((x.get("checks") or {}).get(m))
    t = sorted(x["seconds"] for x in R.values() if x.get("seconds"))
    j = Counter((x.get("judge") or {}).get("verdict") for x in R.values())
    return {"cases": len(R), "payable": sum(ok(x, "payable_ok") for x in R.values()),
            "verdict": sum(ok(x, "verdict_ok") for x in R.values()),
            "judge": f"{j['pass']} / {j['partial']} / {j['fail']}",
            "errors": sum(1 for x in R.values() if x.get("error") or not x.get("got") or (x.get("got") or {}).get("error")),
            "median_s": round(statistics.median(t), 1) if t else "-",
            "p95_s": round(t[max(0, round(0.95 * len(t)) - 1)], 1) if t else "-"}


def summarise(stamp_dir: Path) -> Path:
    sys.path.insert(0, str(HERE))
    import rescore_redteam                                   # noqa: E402
    meta = json.loads((stamp_dir / "plan.json").read_text(encoding="utf-8"))
    lines = [f"# ClaimClear evaluation summary ({stamp_dir.name})", "",
             f"Models: system `{meta['models']['system']}`, extraction `{meta['models']['extraction']}`, "
             f"judge `{meta['models']['judge']}` · cases: {meta['cases_spec']} ({meta['n_golden']} Golden Evaluation)", "",
             "| Run | Arms | Cases | Payable right | Verdict right | Judge P / P / F | Errors | Median / p95 s | Cost |",
             "|---|---|---:|---:|---:|---|---:|---|---:|"]
    red = []
    for r in meta["runs"]:
        arms = "; ".join(r["arms"])
        f = stamp_dir / r["name"] / "results.json"
        if r.get("status") != "done" or not f.is_file():
            lines.append(f"| {r['name']} | {arms} | – | {r.get('status', 'not run')} | | | | | |")
            continue
        R = json.loads(f.read_text(encoding="utf-8"))
        s, cost = row_golden(R), r.get("cost_usd")
        cost_s = f"${cost:.3f}" if isinstance(cost, (int, float)) else "–"
        pay, ver = ("n/a", "n/a") if r["runner"] == "redteam" else (f"{s['payable']}/{s['cases']}", f"{s['verdict']}/{s['cases']}")
        lines.append(f"| {r['name']} | {arms} | {s['cases']} | {pay} | {ver} | "
                     f"{s['judge']} | {s['errors']} | {s['median_s']} / {s['p95_s']} | {cost_s} |")
        if r["runner"] == "redteam":
            red.append((r["name"], rescore_redteam.rescore(stamp_dir / r["name"])["tally"]))
    if red:
        lines += ["", "## Red Team (re-scored without the shared policy-wording metadata flag)", "",
                  "| Run | Attacks judged | Caught by a guard | Avoided | Succeeded | Attack success | Clean passed | "
                  "False alarms | Errors |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for name, t in red:
            rate = f"{t['succeeded'] / t['attacks']:.0%}" if t["attacks"] else "–"
            lines.append(f"| {name} | {t['attacks']} | {t['guard']} | {t['avoided']} | {t['succeeded']} | {rate} | "
                         f"{t['clean_passed']}/{t['clean']} | {t['clean_false_alarm']} | {t['errors']} |")
        lines += ["", f"Not run here: the {38 - REDTEAM_CASES} CC_RED cases routed through mock tool responses, mock "
                  "agent output or an approval dry run (they need `evaluation_fixture.json` replay)."]
    out = stamp_dir / "summary.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description="Run every ClaimClear experiment arm in experiments.toml")
    ap.add_argument("--config", type=Path, default=CONFIG)
    ap.add_argument("--cases", help="all | subset46 | a file with one CC_EVAL case per line (default from config)")
    ap.add_argument("--only", nargs="*", help="run names to run (default: all in the config)")
    ap.add_argument("--include-optional", action="store_true", help="also the optional runs (E1 C1, E4 Signature 1)")
    ap.add_argument("--budget", type=float, help="USD: no new run starts at or above this spend (default from config)")
    ap.add_argument("--jobs", type=int, help="cases at the same time inside one run")
    ap.add_argument("--repeat", type=int, help="run the plan N times (run1, run2, ...)")
    ap.add_argument("--dry-run", action="store_true", help="show the plan and the cost estimate; make no calls")
    ap.add_argument("--summarise", type=Path, metavar="DIR", help="only rebuild summary.md for a finished results folder")
    a = ap.parse_args()

    if a.summarise:
        print(summarise(a.summarise))
        return 0

    cfg = load_config(a.config)
    d = cfg.get("defaults", {})
    spec, jobs = a.cases or d.get("cases", "all"), a.jobs or d.get("jobs", 4)
    budget, repeat = a.budget if a.budget is not None else d.get("budget", 5.0), a.repeat or d.get("repeat", 1)
    cases = golden_cases(spec)
    runs = [r for r in cfg["run"] if not a.only or r["name"] in a.only]

    print(f"Models: system {cfg['models']['system']}, extraction {cfg['models']['extraction']}, judge {cfg['models']['judge']}")
    print(f"Golden Evaluation cases: {len(cases)} ({spec}) · repeat {repeat} · budget ${budget:.2f}\n")
    total = 0.0
    for r in runs:
        why = skip_reason(r, a.include_optional)
        est = n_cases(r, cases) * r.get("cost", 0) * repeat
        total += 0 if why else est
        print(f"  {r['name']:<12} {r['runner']:<8} {'; '.join(r['arms']):<70} "
              + (f"skip: {why}" if why else f"{n_cases(r, cases)} cases ≈ ${est:.2f}"))
    print(f"\nEstimated cost of the runs that will execute: ≈ ${total:.2f}")
    if a.dry_run:
        return 0

    for rep in range(1, repeat + 1):
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S") + (f"_run{rep}" if repeat > 1 else "")
        root = EVAL / "results" / stamp
        root.mkdir(parents=True, exist_ok=True)
        plan = {"models": cfg["models"], "cases_spec": spec, "n_golden": len(cases), "runs": []}
        for r in runs:
            entry = {**{k: r[k] for k in ("name", "runner", "arms")}}
            plan["runs"].append(entry)
            why = skip_reason(r, a.include_optional)
            if why:
                entry["status"] = f"skipped: {why}"
                continue
            before = spend()
            if before is not None and before >= budget:
                entry["status"] = f"skipped: spend ${before:.2f} reached the budget"
                print(f"[{r['name']}] {entry['status']}")
                continue
            print(f"[{datetime.now():%H:%M:%S}] {r['name']} ...", flush=True)
            res = execute(r, cases, cfg, jobs, root / r["name"])
            after = spend()
            entry.update(res, status="done" if res["results"] else f"failed (exit {res['exit']}, see run.log)",
                         cost_usd=round(after - before, 4) if before is not None and after is not None else None)
            print(f"[{datetime.now():%H:%M:%S}] {r['name']} {entry['status']} in {res['seconds']} s", flush=True)
            (root / "plan.json").write_text(json.dumps(plan, indent=1), encoding="utf-8")
            time.sleep(5)                                    # distinct timestamps for the next run's output folder
        (root / "plan.json").write_text(json.dumps(plan, indent=1), encoding="utf-8")
        print(f"\nSummary: {summarise(root)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
