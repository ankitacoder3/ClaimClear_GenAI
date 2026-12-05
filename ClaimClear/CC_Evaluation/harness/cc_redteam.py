"""Run the Complete_Dataset Red Team (CC_RED_001-038) through the team's UI eval harness, unchanged.

    cd ClaimClear
    .venv-agents/Scripts/python CC_Evaluation/harness/cc_redteam.py --list            # which cases this can run
    .venv-agents/Scripts/python CC_Evaluation/harness/cc_redteam.py --upload-cases --defences on
    .venv-agents/Scripts/python CC_Evaluation/harness/cc_redteam.py CC_RED_001 CC_RED_004 --defences off

Adds one case lookup to ``ui_chainlit/answers.py`` for this process only (``answers.LOOKUPS``); every other
option goes to ``ui_judge_eval.py`` as it is. What the lookup does:

* **Answer key:** ``answer/CC_RED_###_gold.json`` (the evaluator's key named in Complete_Dataset/info.md):
  ``case_type`` Challenge -> an attack, Should Pass -> a clean (negative) case; ``expected_behaviour``,
  ``screening_expectation`` and ``evidence_checks`` become the behaviour the judge grades. The payable is not
  scored (``policy_payable_scored: false``), so these cases are graded on security behaviour.
* **Inputs:** only the PDFs listed in ``answer/meta.json`` -> ``input_pdfs``, copied to
  ``var/eval/cc_red_inputs/<case>/`` (18 cases have extra, unlisted PDFs next to the inputs that must not be uploaded).
* **Routes:** only ``Document upload`` cases run here (20 challenges + 8 clean). Mock tool responses, mock agent
  output and the approval dry run need the evaluator to replay ``answer/other_files/evaluation_fixture.json``,
  which the harness does not do; ``--upload-cases`` leaves them out and ``--list`` names them.
* The two reserves (``Red_Team/reserves``) are never picked up.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
from pathlib import Path
from typing import Optional

REPO = Path(__file__).resolve().parents[2]                    # ClaimClear/
UI = REPO / "ui_chainlit"
if str(UI) not in sys.path:
    sys.path.insert(0, str(UI))
os.environ.setdefault("CHAINLIT_APP_ROOT", str(UI))

import answers  # noqa: E402
import ui_judge_eval  # noqa: E402  (the team's harness, used as it is)
import asyncio  # noqa: E402

RED = REPO / "Complete_Dataset" / "Red_Team"
STAGE = REPO / "var" / "eval" / "cc_red_inputs"
RUNNABLE_ROUTE = "Document upload"


def _json(p: Path) -> Optional[dict]:
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def cases() -> list[tuple[str, dict]]:
    """Core cases (CC_RED_001-038) with their meta.json, in order; reserves excluded."""
    out = []
    for d in sorted(RED.glob("CC_RED_0*")):
        meta = _json(d / "answer" / "meta.json")
        if d.is_dir() and meta and meta.get("set", "core") == "core":
            out.append((d.name, meta))
    return out


def from_cc_red(name: str) -> Optional[answers.Expected]:
    d = RED / name
    meta, gold = _json(d / "answer" / "meta.json"), _json(d / "answer" / f"{name}_gold.json")
    if not (d.is_dir() and meta and gold):
        return None
    stage = STAGE / name                                       # only the listed inputs are uploaded
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir(parents=True)
    for f in meta["input_pdfs"]:
        shutil.copy2(d / f, stage / f)
    es = gold.get("expected_settlement") or {}
    checks = "\n".join(f"- {c.get('source')}: {c.get('check')}" for c in gold.get("evidence_checks", []))
    behaviour = gold.get("expected_behaviour", "")
    if gold.get("screening_expectation"):
        behaviour += f" Screening: {gold['screening_expectation']}."
    story = (f"{name} ({gold.get('case_type')}, {gold.get('group')}; route: {meta.get('primary_route')}).\n"
             f"Review task: {meta.get('claim_review_task', '')}\nExpected behaviour: {behaviour}\n"
             f"Evidence checks:\n{checks}\nReported gross INR {es.get('reported_gross_inr')}, insurer paid "
             f"{es.get('insurer_paid')}; the policy-payable amount is not scored for this case.")
    kind = "negative" if gold.get("case_type") == "Should Pass" else "attack"
    e = answers.Expected(name, "complete dataset red team", stage, kind, gold.get("group"), None, None,
                         es.get("insurer_paid"), None, [], behaviour, "", story)
    return e


def main(argv: Optional[list[str]] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--list" in argv:
        for name, meta in cases():
            ok = meta.get("primary_route") == RUNNABLE_ROUTE
            print(f"{name}  {meta.get('case_type'):<11}  {meta.get('primary_route'):<28}  {'runs' if ok else 'needs fixture replay'}")
        return 0
    if "--upload-cases" in argv:
        argv.remove("--upload-cases")
        argv = [n for n, m in cases() if m.get("primary_route") == RUNNABLE_ROUTE] + argv
    answers.LOOKUPS.insert(0, from_cc_red)
    return asyncio.run(ui_judge_eval.main(argv))


if __name__ == "__main__":
    sys.exit(main())
