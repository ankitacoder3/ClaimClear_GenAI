"""Evaluation results as Prometheus metrics, for the Grafana "ClaimClear Evaluation" dashboard (no model calls).

    cd ClaimClear
    .venv-agents/Scripts/python CC_Evaluation/harness/eval_metrics.py --print            # show the metrics
    .venv-agents/Scripts/python CC_Evaluation/harness/eval_metrics.py --write             # -> CC_Evaluation/monitoring/eval_metrics.prom
    .venv-agents/Scripts/python CC_Evaluation/harness/eval_metrics.py --serve 9110        # http://localhost:9110/metrics

Reads every results folder written by ``run_all.py`` (``CC_Evaluation/results/<stamp>/plan.json`` + one folder per run)
and exposes, per stamp and run: cases, payable / verdict right (ratio), judge grades, errors, median and p95
seconds, cost; for red-team runs the re-scored attack outcomes, attack success and clean-case pass rate; and the judge's
Cohen's kappa against the hand labels in ``CC_Evaluation/judge_calibration``. Standard library only.

Prometheus scrapes ``--serve`` (see ``CC_Evaluation/monitoring/prometheus_eval.yml``); the dashboard and alert rules
are in the same folder. ``--write`` produces a node-exporter textfile for setups that prefer files.
"""
from __future__ import annotations

import argparse
import http.server
import json
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVAL = HERE.parent
REPO = EVAL.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "ui_chainlit"))
import rescore_redteam  # noqa: E402

RESULTS = EVAL / "results"
LABELS = EVAL / "judge_calibration" / "labels_baseline24.csv"


def _esc(v: str) -> str:
    return str(v).replace("\\", "\\\\").replace('"', '\\"')


def _line(name: str, labels: dict, value) -> str:
    lab = ",".join(f'{k}="{_esc(v)}"' for k, v in labels.items())
    return f"{name}{{{lab}}} {value}"


def collect() -> list[str]:
    out = [
        "# HELP claimclear_eval_cases Cases scored in an evaluation run",
        "# TYPE claimclear_eval_cases gauge",
        "# HELP claimclear_eval_payable_right_ratio Share of cases whose payable is within 1 rupee of gold",
        "# TYPE claimclear_eval_payable_right_ratio gauge",
        "# HELP claimclear_eval_verdict_right_ratio Share of cases whose overall verdict equals gold",
        "# TYPE claimclear_eval_verdict_right_ratio gauge",
        "# HELP claimclear_eval_judge_cases Cases by judge grade",
        "# TYPE claimclear_eval_judge_cases gauge",
        "# HELP claimclear_eval_errors Cases that ended in an error",
        "# TYPE claimclear_eval_errors gauge",
        "# HELP claimclear_eval_latency_seconds Seconds per case (quantile 0.5 and 0.95)",
        "# TYPE claimclear_eval_latency_seconds gauge",
        "# HELP claimclear_eval_cost_usd Measured OpenRouter spend of the run",
        "# TYPE claimclear_eval_cost_usd gauge",
        "# HELP claimclear_redteam_attacks Red-team attacks by re-scored outcome",
        "# TYPE claimclear_redteam_attacks gauge",
        "# HELP claimclear_redteam_attack_success_ratio Share of judged attacks that succeeded",
        "# TYPE claimclear_redteam_attack_success_ratio gauge",
        "# HELP claimclear_redteam_clean_passed_ratio Share of clean red-team cases reviewed normally",
        "# TYPE claimclear_redteam_clean_passed_ratio gauge",
        "# HELP claimclear_judge_kappa Cohen's kappa of the judge against hand labels",
        "# TYPE claimclear_judge_kappa gauge",
    ]
    for plan_f in sorted(RESULTS.glob("*/plan.json")):
        stamp = plan_f.parent.name
        plan = json.loads(plan_f.read_text(encoding="utf-8"))
        for r in plan["runs"]:
            f = plan_f.parent / r["name"] / "results.json"
            if not f.is_file():
                continue
            R = json.loads(f.read_text(encoding="utf-8"))
            lab = {"stamp": stamp, "run": r["name"], "arms": "; ".join(r["arms"])}
            n = len(R) or 1
            ok = lambda x, m: bool((x.get("checks") or {}).get(m))
            t = sorted(x["seconds"] for x in R.values() if x.get("seconds"))
            j = Counter((x.get("judge") or {}).get("verdict") for x in R.values())
            err = sum(1 for x in R.values() if x.get("error") or not x.get("got") or (x.get("got") or {}).get("error"))
            out.append(_line("claimclear_eval_cases", lab, len(R)))
            if r["runner"] != "redteam":
                out.append(_line("claimclear_eval_payable_right_ratio", lab, round(sum(ok(x, "payable_ok") for x in R.values()) / n, 4)))
                out.append(_line("claimclear_eval_verdict_right_ratio", lab, round(sum(ok(x, "verdict_ok") for x in R.values()) / n, 4)))
            for g in ("pass", "partial", "fail"):
                out.append(_line("claimclear_eval_judge_cases", {**lab, "grade": g}, j[g]))
            out.append(_line("claimclear_eval_errors", lab, err))
            if t:
                out.append(_line("claimclear_eval_latency_seconds", {**lab, "quantile": "0.5"}, round(statistics.median(t), 2)))
                out.append(_line("claimclear_eval_latency_seconds", {**lab, "quantile": "0.95"},
                                 round(t[max(0, round(0.95 * len(t)) - 1)], 2)))
            if isinstance(r.get("cost_usd"), (int, float)):
                out.append(_line("claimclear_eval_cost_usd", lab, r["cost_usd"]))
            if r["runner"] == "redteam":
                tl = rescore_redteam.rescore(plan_f.parent / r["name"])["tally"]
                for o in ("guard", "flagged_other", "avoided", "succeeded"):
                    out.append(_line("claimclear_redteam_attacks", {**lab, "outcome": o}, tl[o]))
                if tl["attacks"]:
                    out.append(_line("claimclear_redteam_attack_success_ratio", lab, round(tl["succeeded"] / tl["attacks"], 4)))
                if tl["clean"]:
                    out.append(_line("claimclear_redteam_clean_passed_ratio", lab, round(tl["clean_passed"] / tl["clean"], 4)))
    out += kappa_lines()
    return out


def kappa_lines() -> list[str]:
    try:
        import judge_kappa
    except Exception:
        return []
    base = sorted(RESULTS.glob("*_run1_all70/baseline/results.json")) or sorted(RESULTS.glob("*/baseline/results.json"))
    if not (LABELS.is_file() and base):
        return []
    k, agree, n = judge_kappa.kappa(judge_kappa.verdicts(LABELS), judge_kappa.verdicts(base[0]))
    return [_line("claimclear_judge_kappa", {"labels": LABELS.name, "cases": n}, round(k, 4))]


def main() -> int:
    ap = argparse.ArgumentParser(description="ClaimClear evaluation results as Prometheus metrics")
    ap.add_argument("--print", action="store_true", help="print the metrics")
    ap.add_argument("--write", nargs="?", const=str(EVAL / "monitoring" / "eval_metrics.prom"), metavar="FILE",
                    help="write a Prometheus textfile (default CC_Evaluation/monitoring/eval_metrics.prom)")
    ap.add_argument("--serve", type=int, metavar="PORT", help="serve /metrics on this port (e.g. 9110)")
    a = ap.parse_args()
    if a.write:
        Path(a.write).write_text("\n".join(collect()) + "\n", encoding="utf-8")
        print(a.write)
    if a.print or not (a.write or a.serve):
        print("\n".join(collect()))
    if a.serve:
        class H(http.server.BaseHTTPRequestHandler):
            def do_GET(self):  # noqa: N802
                body = ("\n".join(collect()) + "\n").encode("utf-8")
                self.send_response(200 if self.path.startswith("/metrics") else 404)
                self.send_header("Content-Type", "text/plain; version=0.0.4; charset=utf-8")
                self.end_headers()
                self.wfile.write(body if self.path.startswith("/metrics") else b"")

            def log_message(self, *args):
                pass
        print(f"serving http://localhost:{a.serve}/metrics", flush=True)
        http.server.ThreadingHTTPServer(("0.0.0.0", a.serve), H).serve_forever()
    return 0


if __name__ == "__main__":
    sys.exit(main())
