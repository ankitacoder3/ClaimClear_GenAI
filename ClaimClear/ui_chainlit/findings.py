"""How the review's findings are shown in the chat, from Member 3's verified explainer draft (display only).

The explainer writes one sentence per letter row plus summary sentences (``state["draft"]["sentences"]``). The rows
are already in the verdict table, so their sentences go into a folded "Row by row" step; the rest become short
bullets, without repeats; the disclaimer closes the message in italics. The text of every sentence is the
critic-checked text, unchanged.
"""
from __future__ import annotations

import re

from claimclear_contracts.verdicts import wording_for
from claimclear_graph.checks import inr


DEFAULT_POLICY_LABEL = "Go Digit General Insurance Limited — Arogya Sanjeevani Policy (`GODHLIP24179V022324`)"

AGENT_GUIDE: dict[str, tuple[str, str, str]] = {
    "supervisor": (
        "Supervisor — Plans & Coordinates Review",
        "Plans the review steps, loads case context, and routes tasks to each specialist agent.",
        "Builds an execution plan and checks progress after every stage.",
    ),
    "document_reader": (
        "Document Reader — Reads Bill & Letter",
        "Extracts hospital bill line items, settlement rows, dates, and diagnosis from your uploads.",
        "Reads PDFs and scanned pages (PyMuPDF + Tesseract OCR) while keeping untrusted text separate.",
    ),
    "policy_analyst": (
        "Policy Analyst — Finds Policy Rules & Clauses",
        "Fetches your policy schedule terms, prior claim history, and relevant policy clauses.",
        "Searches the Policy KB (BM25 + dense vectors + RRF + reranking) using your uploaded wording or the default "
        "Go Digit Arogya Sanjeevani Policy (GODHLIP24179V022324).",
    ),
    "settlement_auditor": (
        "Settlement Auditor — Checks Every Deduction",
        "Calculates what your policy should pay and reproduces each deduction on the insurer's letter.",
        "Runs deterministic Decimal arithmetic in the Settlement Engine across 51 calculation methods.",
    ),
    "ask_user": (
        "Clarification Check — Requests Missing Info",
        "Pauses the review if a required fact (such as condition type or dates) is missing.",
        "Asks you directly in chat and resumes with your verified answer without guessing.",
    ),
    "critic": (
        "Critic — Verifies Figures & Citations",
        "Independently checks all rupee figures, row verdicts, and policy clause citations.",
        "Re-runs audit_settlement_letter independently and blocks any unverified rupee figure.",
    ),
    "explainer": (
        "Explainer — Writes Plain-Language Guide",
        "Turns the verified audit into a clear row-by-row comparison and simple explanation.",
        "Maps each rule to its clause and explains proportionate deduction, sub-limit, and co-pay in plain language.",
    ),
    "grievance": (
        "Grievance Agent — Drafts Dispute Letter",
        "Prepares a formal grievance letter only for rows that do not match your policy.",
        "Creates a SHA-256 verified draft and pauses at the approval gate before anything can be filed.",
    ),
    "portal_submit": (
        "Portal Submit — Files Approved Grievance",
        "Submits your approved grievance text to the insurer portal (dry run) and records the reference.",
        "Verifies your approval token and logs the filing confirmation.",
    ),
}


def format_agent_step(node: str, who: str, text: str) -> tuple[str, str]:
    """Return ``(step_name, formatted_output)`` explaining what the agent does, how it works, and its task result."""
    key = (node or "").strip().lower()
    if key in AGENT_GUIDE:
        title, what, how = AGENT_GUIDE[key]
    else:
        clean = who.strip() or node.replace("_", " ").title()
        title = clean
        what = f"Executes the {clean} stage of the claim review."
        how = "Processes verified state from the previous step."
    result = text.strip() or "Completed."
    output = f"**What this agent does:** {what}\n**How it works:** {how}\n**Task result:** {result}"
    return title, output


_METHOD_LABELS = {
    "room_rent_policy": "Room rent cap (excess above daily limit × days)",
    "room_gst_policy": "GST on disallowed room rent excess",
    "prop_on_all_lines": "Proportionate cut on all non-room lines (insurer method)",
    "prop_incl_non_payable": "Proportionate cut incl. non-payables (insurer method)",
    "prop_policy": "Proportionate cut on room-linked medical lines only",
    "copay_on_insurer_base": "Co-pay % on insurer's admissible amount",
    "copay_policy": "Co-pay % on policy admissible amount",
}


def _human_method(row: dict) -> str:
    """Friendly calculation method label for an audit row."""
    method = (row.get("method") or "").strip()
    if method in _METHOD_LABELS:
        return _METHOD_LABELS[method]
    for m in row.get("matches") or []:
        if m.get("title"):
            return str(m["title"])
    if method:
        return method.replace("_", " ").capitalize()
    rule = (row.get("rule_ref") or "").strip()
    return rule.replace("_", " ").capitalize() if rule else "—"


# Sentences of the engine's row explanation that only repeat the table's Insurer / Policy figures.
_RESTATES = re.compile(r"^(The policy requires ₹|The insurer deducted ₹|₹[\d,.]+ is what the policy requires|Difference ₹)")


def row_reasons(audit: dict) -> list[str]:
    """One line per row that doesn't match the policy: the engine's reason, without the figures the table shows."""
    out = []
    for r in audit.get("rows", []):
        if r.get("verdict") == "matches_policy":
            continue
        parts = [p for p in re.split(r"(?<=\.)\s+", (r.get("explanation") or "").strip())
                 if p and not _RESTATES.match(p)]
        if parts:
            out.append(f"**{r['row_id']}:** " + " ".join(parts))
    return out


def render(state: dict) -> tuple[str, list[str]]:
    """``(message, row_lines)``: the findings message (Markdown) and the row-by-row sentences for a folded step."""
    audit = state.get("letter_audit") or {}
    totals = f"**Insurer paid** {inr(audit.get('insurer_paid'))} · **Your policy allows** {inr(audit.get('policy_payable'))}"
    if audit.get("disputable_amount"):
        totals += f" · **May be disputable** {inr(audit.get('disputable_amount'))}"
    table = "| Row | Deduction | Insurer | Policy | Verdict | Calculation method |\n|---|---|---|---|---|---|\n" + "\n".join(
        f"| {r['row_id']} | {(r.get('particulars') or '').replace('|', '/')} | {inr(r.get('insurer_amount'))} | "
        f"{inr(r.get('policy_amount'))} | {wording_for(r)} | {_human_method(r).replace('|', '/')} |"
        for r in audit.get("rows", []))
    reasons = row_reasons(audit)
    sentences = (state.get("draft") or {}).get("sentences") or []
    if not sentences:                                        # no draft (e.g. a fallback): the explanation as written
        why = "**In short**\n" + "\n".join(f"- {t}" for t in reasons) + "\n\n" if reasons else ""
        return f"### What I found\n{totals}\n\n{table}\n\n{why}{state.get('explanation', '')}", []
    rows, summary, seen = [], [], set()
    for s in sentences:
        text = (s.get("text") or "").strip()
        if not text or text in seen:
            continue
        seen.add(text)
        if s.get("row_ids"):
            rows.append(text)
        elif "F-PAYABLE" not in (s.get("fact_ids") or []):  # paid / payable is already in the totals line
            summary.append(text)
    disclaimer = summary.pop() if summary else ""            # the explainer always ends with the disclaimer
    bullets = "\n".join(f"- {t}" for t in reasons + summary)   # first: why each row isn't right
    message = f"### What I found\n{totals}\n\n{table}\n\n" + (f"**In short**\n{bullets}\n\n" if bullets else "") + \
        (f"_{disclaimer}_" if disclaimer else "")
    return message.rstrip(), rows


def render_bill_comparison(state: dict) -> str:
    """Build a bill-line row-by-row comparison showing deductions, when they apply, and calculation methods."""
    audit = state.get("letter_audit") or {}
    settlement = state.get("settlement") or audit.get("settlement") or {}
    lines = settlement.get("lines") or []
    deductions = settlement.get("deductions") or []
    rows = audit.get("rows") or []
    if not lines and not deductions:
        return ""

    by_line: dict[str, list[dict]] = {}
    for d in deductions:
        for lid in d.get("line_ids") or []:
            by_line.setdefault(lid, []).append(d)

    sections: list[str] = ["### Your Uploaded Bill — Row-by-Row Comparison"]
    if lines:
        bill_rows = [
            "| Line | Bill Item | Billed (incl. GST) | Policy Deduction | Policy Allows | When & How Calculated |",
            "|---|---|---|---|---|---|",
        ]
        for ln in lines:
            lid = ln.get("line_id") or ""
            desc = (ln.get("description") or "").replace("|", "/")
            billed = float(ln.get("amount") or 0) + float(ln.get("gst") or 0)
            applied = by_line.get(lid, [])
            if not applied:
                ded_txt = "₹0"
                allow_txt = inr(billed)
                how_txt = "No deduction — covered in full"
            else:
                single_sum = sum(float(d.get("amount") or 0) for d in applied if len(d.get("line_ids") or []) <= 1)
                shared = [d for d in applied if len(d.get("line_ids") or []) > 1]
                if shared and single_sum == 0:
                    ded_txt = " · ".join(f"Part of {inr(d.get('amount'))}" for d in shared)
                    allow_txt = "Shared cut"
                elif shared:
                    ded_txt = f"{inr(single_sum)} + shared"
                    allow_txt = "Partial"
                else:
                    ded_txt = inr(single_sum)
                    allow_txt = inr(max(0.0, billed - single_sum))
                parts = []
                for d in applied:
                    formula = f" (`{d['formula']}`)" if d.get("formula") else ""
                    parts.append(f"{d.get('description') or d.get('kind', 'Deduction')}{formula}")
                how_txt = "; ".join(parts).replace("|", "/")
            bill_rows.append(f"| {lid} | {desc} | {inr(billed)} | {ded_txt} | {allow_txt} | {how_txt} |")
        sections.append("\n".join(bill_rows))

    copay = settlement.get("copay_amount")
    if copay:
        copay_fact = next((f for f in (settlement.get("facts") or []) if f.get("kind") == "copay"), None)
        formula = f" (`{copay_fact['formula']}`)" if copay_fact and copay_fact.get("formula") else ""
        sections.append(f"**Co-pay applied:** {inr(copay)}{formula} — deducted from the admissible claim amount.")

    method_notes: list[str] = []
    for d in deductions:
        formula = f" — formula: `{d['formula']}`" if d.get("formula") else ""
        lids = f" (lines: {', '.join(d['line_ids'])})" if d.get("line_ids") else ""
        method_notes.append(f"- **{d.get('description') or d.get('kind', 'Deduction')}** ({inr(d.get('amount'))}){lids}{formula}")
    for r in rows:
        m_label = _human_method(r)
        if r.get("explanation"):
            method_notes.append(f"- **Letter {r['row_id']}** ({m_label}): {r['explanation']}")
    if method_notes:
        sections.append("**Calculation methods used for your case**\n" + "\n".join(method_notes))

    return "\n\n".join(sections)
