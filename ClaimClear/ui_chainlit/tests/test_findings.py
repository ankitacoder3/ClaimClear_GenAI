"""The findings message built from Member 3's explainer draft (findings.render)."""
from __future__ import annotations

from findings import format_agent_step, render, render_bill_comparison

DISCLAIMER = "ClaimClear explains your settlement against your policy wording. It is guidance, not a decision."
NOTE = "Note: your policy also allows a deduction the letter doesn't show: Room rent above the limit: ₹19,000."
STATE = {
    "letter_audit": {"insurer_paid": 63025, "policy_payable": 42395.91, "disputable_amount": 0, "rows": [
        {"row_id": "R1", "particulars": "Gauze | cotton", "insurer_amount": 550, "policy_amount": 550,
         "verdict": "matches_policy"}]},
    "draft": {"sentences": [
        {"text": "The insurer paid ₹63,025. Checked against your policy, the amount payable works out to ₹42,395.91.",
         "fact_ids": ["F-PAYABLE"]},
        {"text": "R1, Gauze and cotton: the insurer deducted ₹550; your policy allows ₹550. Verdict: matches your policy.",
         "row_ids": ["R1"]},
        {"text": "Nothing on this letter looks disputable under your policy."},
        {"text": NOTE}, {"text": NOTE},                                    # the explainer repeats a note
        {"text": DISCLAIMER}]},
    "explanation": "one long paragraph"}


def test_summary_bullets_rows_folded_and_no_repeats():
    message, rows = render(STATE)
    assert message.startswith("### What I found\n**Insurer paid** ₹63,025 · **Your policy allows** ₹42,395.91")
    assert "| R1 | Gauze / cotton | ₹550 | ₹550 |" in message                  # a | in a name can't break the table
    assert "**In short**\n- Nothing on this letter looks disputable under your policy.\n- " + NOTE in message
    assert message.count("Room rent above the limit") == 1
    assert message.endswith(f"_{DISCLAIMER}_")
    assert "The insurer paid ₹63,025. Checked" not in message                 # already in the totals line
    assert rows == [STATE["draft"]["sentences"][1]["text"]]                    # for the folded "Row by row" step
    assert "one long paragraph" not in message


def test_without_a_draft_the_explanation_is_shown_as_written():
    message, rows = render({**STATE, "draft": None})
    assert message.endswith("one long paragraph") and rows == []


def test_bill_comparison_shows_lines_deductions_and_methods():
    state = {
        **STATE,
        "letter_audit": {
            **STATE["letter_audit"],
            "rows": [{
                "row_id": "R1", "particulars": "Room rent excess", "insurer_amount": 6000,
                "policy_amount": 6000, "verdict": "matches_policy", "method": "room_rent_policy",
                "explanation": "₹6,000 is what the policy requires for this row (₹6,000).",
            }],
        },
        "settlement": {
            "lines": [
                {"line_id": "L01", "description": "Private room", "amount": 21000, "gst": 1050},
                {"line_id": "L02", "description": "Nursing", "amount": 4500, "gst": 0},
            ],
            "deductions": [
                {"deduction_id": "D-ROOM", "kind": "room_rent_excess", "amount": 6000,
                 "description": "Room rent above limit", "formula": "3 x (7,000 - 5,000)", "line_ids": ["L01"]},
            ],
            "copay_amount": 500,
            "facts": [{"kind": "copay", "formula": "5% of 10,000"}],
        },
    }
    msg, _ = render(state)
    assert "Room rent cap (excess above daily limit × days)" in msg
    comp = render_bill_comparison(state)
    assert "### Your Uploaded Bill — Row-by-Row Comparison" in comp
    assert "| L01 | Private room | ₹22,050 | ₹6,000 | ₹16,050 |" in comp
    assert "| L02 | Nursing | ₹4,500 | ₹0 | ₹4,500 | No deduction — covered in full |" in comp
    assert "3 x (7,000 - 5,000)" in comp
    assert "**Co-pay applied:** ₹500 (`5% of 10,000`)" in comp


def test_format_agent_step_explains_what_how_and_result():
    title, output = format_agent_step("settlement_auditor", "SettlementAuditor", "policy payable ₹95,617.50")
    assert "Settlement Auditor" in title
    assert "**What this agent does:**" in output
    assert "**How it works:**" in output
    assert "**Task result:** policy payable ₹95,617.50" in output
