"""The checked document reader (``claimclear_graph.checked_extraction``): the four fixes, on readings shaped like the
ones gpt-4.1-mini produced for the development cases (product path, 26 Nov 2026), with a scripted model."""

from __future__ import annotations

from claimclear_contracts.tools import tool_schemas
from claimclear_graph import checked_extraction as ce
from claimclear_graph.extraction import letter_issues, llm_extractor

from conftest import run

DEFS = next(t for t in tool_schemas()["settlement-engine"] if t["name"] == "reproduce_deduction")["input_schema"]["$defs"]


def schema(model: str) -> dict:
    return {**DEFS[model], "$defs": DEFS}


class TK:
    def schema(self, name):
        return schema(name)


class Scripted:
    """Answers scripted per schema (popped in order, the last one repeated); records every prompt."""

    def __init__(self, claims, letters):
        self.answers = {"ClaimIn": list(claims), "LetterIn": list(letters)}
        self.prompts = []

    def model_copy(self, update):
        return self

    def with_structured_output(self, sch):
        outer = self

        class Runnable:
            async def ainvoke(self, prompt):
                outer.prompts.append(prompt)
                queue = outer.answers[sch["title"]]
                return queue.pop(0) if len(queue) > 1 else queue[0]
        return Runnable()


def bill(lines, total, **extra):
    return {"claim_id": "AGI/1", "policy_no": "P-1", "printed_total": total, **extra,
            "lines": [{"line_id": str(i), "description": d, "amount": a, **({"non_payable": True} if np else {}),
                       "category": "pharmacy"} for i, (d, a, np) in enumerate(lines, 1)]}


# gen-dev-147e01 as the model read it: the co-pay both in copay_amount and as a third row
LETTER_147 = {"letter_id": "L", "letter_type": "settlement", "claimed_amount": "73100", "paid_amount": "24625",
              "copay_amount": "375",
              "rows": [{"row_id": "R1", "particulars": "Eye drops (non-payable)", "amount": "900", "kind": "non_payable"},
                       {"row_id": "R2", "particulars": "Excess over cataract limit", "amount": "47200"},
                       {"row_id": "R3", "particulars": "Co-payment 5% Clause 9.3", "amount": "375", "kind": "copay"}]}

DOCS = [{"document_id": "b1", "role": "bill"}, {"document_id": "b2", "role": "other_bills"},
        {"document_id": "l1", "role": "settlement_letter"}]
PAGES = {d: {"pages": [{"page": 1, "text": f"text of {d}"}]} for d in ("b1", "b2", "l1")}


def test_a_repeated_copay_row_is_removed_and_the_letter_adds_up():
    assert letter_issues(LETTER_147)                               # as read: claimed - rows - co-pay != paid
    folded = ce.fold_copay(LETTER_147)
    assert [r["row_id"] for r in folded["rows"]] == ["R1", "R2"] and folded["copay_amount"] == "375"
    assert letter_issues(folded) == []


def test_a_lone_copay_row_moves_into_copay_amount_and_rows_are_counted_again():
    # gen-dev-b4331d: the letter prints the co-pay between two deductions, without row numbers
    letter = {"letter_type": "settlement", "claimed_amount": "100", "paid_amount": "80", "copay_amount": None,
              "rows": [{"row_id": "R1", "particulars": "Nebuliser kit", "amount": "5"},
                       {"row_id": "R2", "particulars": "Less: Co-payment 5%", "amount": "5"},
                       {"row_id": "R3", "particulars": "Pharmacy items not payable", "amount": "10"}]}
    folded = ce.fold_copay(letter)
    assert folded["copay_amount"] == "5"
    assert [(r["row_id"], r["particulars"]) for r in folded["rows"]] == [("R1", "Nebuliser kit"),
                                                                        ("R2", "Pharmacy items not payable")]
    assert letter_issues(folded) == []


def test_printed_labels_out_of_order_are_kept_and_a_different_copay_is_left_alone():
    letter = {**LETTER_147, "rows": [{**r, "row_id": f"R{n}"} for r, n in zip(LETTER_147["rows"], (2, 5, 7))]}
    assert [r["row_id"] for r in ce.fold_copay(letter)["rows"]] == ["R2", "R5"]
    other = {**LETTER_147, "copay_amount": "999"}
    assert ce.fold_copay(other) is other


def test_the_engine_decides_what_is_payable():
    claim, letter = ce.engine_decides(bill([("Platelet transfusion (SDP)", "10100", True)], "10100"), LETTER_147)
    assert "non_payable" not in claim["lines"][0] and "category" not in claim["lines"][0]
    assert claim["lines"][0]["description"] == "Platelet transfusion (SDP)" and claim["lines"][0]["amount"] == "10100"
    assert all("kind" not in r for r in letter["rows"])


def test_a_bill_that_stays_short_is_read_file_by_file():
    # gen-dev-3ce156: the three lines of other_bills.pdf missed, in the first read and in the second ask
    short = bill([("Room", "80000", False)], "82930")
    main_file = bill([("Room", "80000", False)], "80000")
    other_file = bill([("Fever panel", "1800", False), ("Blood count", "650", False), ("Tonic", "480", False)], "2930")
    llm = Scripted([short, short, short, short, main_file, other_file], [{**LETTER_147}])
    out = run(ce.checked_extractor(llm)(TK(), "c", DOCS, PAGES))
    assert [x["description"] for x in out["claim"]["lines"]] == ["Room", "Fever panel", "Blood count", "Tonic"]
    assert out["checks"]["bill"]["per_file"] and out["checks"]["bill"]["left"] == []
    one_file = [p for p in llm.prompts if "ONE of the hospital's bills" in p]
    assert len(one_file) == 2 and "text of b2" in one_file[1] and "text of l1" not in one_file[1]


def test_two_bill_readings_keep_the_one_that_adds_up(monkeypatch):
    monkeypatch.setenv(ce.VOTES_ENV, "2")
    good = bill([("Room", "80000", False), ("Fever panel", "2930", False)], "82930")
    short = bill([("Room", "80000", False)], "82930")
    llm = Scripted([short, good, good], [{**LETTER_147}])          # vote 1 short (its second ask fixes it), vote 2 good
    out = run(ce.checked_extractor(llm)(TK(), "c", DOCS, PAGES))
    assert len(out["claim"]["lines"]) == 2 and out["checks"]["bill"]["votes"] == 2
    assert out["checks"]["letter"]["copay_folded"] and out["checks"]["letter"]["found"] == []   # no wasted second ask
    assert [r["row_id"] for r in out["letter"]["rows"]] == ["R1", "R2"]


def test_classic_reader_on_request(monkeypatch):
    llm = Scripted([bill([("Room", "1", False)], "1")], [{**LETTER_147}])
    monkeypatch.setenv(ce.READER_ENV, "classic")
    assert ce.make_extractor(llm).__qualname__ == llm_extractor(llm).__qualname__
    monkeypatch.delenv(ce.READER_ENV)
    assert ce.make_extractor(llm).__qualname__.startswith("checked_extractor")
    assert ce.make_extractor(None) is None


# syn-dev-013: ten lines come to the printed sub total of 1,08,400; the net amount of 1,23,400 has ₹15,000 that no line
# supports (the insurer rightly deducted it). Asked again, the model invented a line to make the bill add up.
BILL_013_TEXT = ("10 Prolene mesh 1 10,900.00 10,900.00 | 1 Semi-private room 3 4,200.00 12,600.00 "
                 "Sub total ₹1,08,400.00 Net amount ₹1,23,400.00")
PAGES_013 = {"b1": {"pages": [{"page": 1, "text": BILL_013_TEXT}]},
             "l1": {"pages": [{"page": 1, "text": "Amount not supported by the itemised charges 15,000.00"}]}}
DOCS_013 = [{"document_id": "b1", "role": "bill"}, {"document_id": "l1", "role": "settlement_letter"}]
HONEST_013 = bill([("Semi-private room", "12600", False), ("Prolene mesh", "10900", False)], "23500")
INVENTED_013 = bill([("Semi-private room", "12600", False), ("Prolene mesh", "10900", False),
                     ("Other charges", "15000", False)], "38500")


def test_printed_amounts_reads_indian_and_western_grouping():
    got = ce.printed_amounts("Sub total ₹1,08,400.00 | 12,600.00 | qty 3 | 4200")
    assert {ce.Decimal("108400.00"), ce.Decimal("12600.00"), ce.Decimal("3.00"), ce.Decimal("4200.00")} <= got


def test_a_line_whose_amount_is_not_printed_is_found():
    printed = ce.printed_amounts(BILL_013_TEXT)
    assert ce.unprinted_lines(HONEST_013, printed) == []
    assert ce.unprinted_lines(INVENTED_013, printed) == ["Other charges: 15000"]
    assert ce.unprinted_lines(INVENTED_013, set()) == []                   # nothing to check against: no finding


def test_a_bill_that_really_does_not_add_up_keeps_the_honest_reading(monkeypatch):
    monkeypatch.setenv(ce.VOTES_ENV, "2")
    honest = {**HONEST_013, "printed_total": "123400"}         # lines 23,500 against the net 1,23,400: an issue
    invented = {**INVENTED_013, "printed_total": "38500"}      # adds up, by a line the bill doesn't print
    llm = Scripted([honest, invented, honest, invented], [{**LETTER_147}])
    out = run(ce.checked_extractor(llm)(TK(), "c", DOCS_013, PAGES_013))
    assert [x["description"] for x in out["claim"]["lines"]] == ["Semi-private room", "Prolene mesh"]
    assert out["checks"]["bill"]["unprinted"] == [] and out["checks"]["bill"]["left"]    # the gap stays visible


def test_a_second_ask_that_fixes_a_printed_misread_still_wins():
    printed = ce.printed_amounts(BILL_013_TEXT)
    misread = bill([("Semi-private room", "1260", False), ("Prolene mesh", "10900", False)], "23500")
    fixed = bill([("Semi-private room", "12600", False), ("Prolene mesh", "10900", False)], "23500")
    assert ce._rank(fixed, [], printed) < ce._rank(misread, ["does not add up"], printed)


def test_amounts_on_a_second_bill_stored_as_other_count_as_printed():
    # gen-dev-3ce156 in the chat: other_bills.pdf is stored with role "other"; its three lines are real
    docs = [{"document_id": "b1", "role": "bill"}, {"document_id": "o1", "role": "other"},
            {"document_id": "l1", "role": "settlement_letter"}]
    pages = {"b1": {"pages": [{"page": 1, "text": "Room 80,000.00 Grand total 80,000.00"}]},
             "o1": {"pages": [{"page": 1, "text": "Fever panel INR 1,800.00 Follow-up blood count INR 650.00"}]},
             "l1": {"pages": [{"page": 1, "text": "Amount not supported 15,000.00"}]}}
    from claimclear_graph import extraction as ex
    printed = ce.printed_amounts(ex._text(docs, pages, ce.PRINTED_ROLES))
    full = bill([("Room", "80000", False), ("Fever panel", "1800", False), ("Blood count", "650", False)], "82450")
    assert ce.unprinted_lines(full, printed) == []
    assert ce.unprinted_lines(INVENTED_013, printed)                 # the letter's 15,000 still doesn't count


def test_a_second_bill_file_missed_is_read_when_the_letter_claims_more():
    # gen-dev-3ce156 in the chat: every reading took bill.pdf alone (adds up to its own 81,800); the letter claims
    # 84,730 = 81,800 + 2,930 from other_bills.pdf (stored as "other")
    docs = [{"document_id": "b1", "role": "bill"}, {"document_id": "o1", "role": "other"},
            {"document_id": "l1", "role": "settlement_letter"}]
    pages = {"b1": {"pages": [{"page": 1, "text": "Room 81,800.00 Grand total 81,800.00"}]},
             "o1": {"pages": [{"page": 1, "text": "Fever panel INR 1,800.00 Blood count 650.00 Tonic 480.00 "
                                                  "Total 2,930.00"}]},
             "l1": {"pages": [{"page": 1, "text": "Total amount claimed 84,730.00"}]}}
    main_only = bill([("Room", "81800", False)], "81800")
    other = bill([("Fever panel", "1800", False), ("Blood count", "650", False), ("Tonic", "480", False)], "2930")
    letter = {**LETTER_147, "claimed_amount": "84730"}
    llm = Scripted([main_only, main_only, main_only, other], [letter])  # 2 votes, then the per-file read: b1, o1
    out = run(ce.checked_extractor(llm)(TK(), "c", docs, pages))
    assert [x["description"] for x in out["claim"]["lines"]] == ["Room", "Fever panel", "Blood count", "Tonic"]
    assert out["checks"]["bill"]["per_file"] and out["claim"]["printed_total"] == "84730"
    assert out["checks"]["bill"]["left"] == []


def test_one_bill_file_short_of_the_letter_is_left_for_the_engine():
    # syn-dev-013: a single bill whose lines don't reach the claimed amount is not re-read file by file
    letter = {**LETTER_147, "claimed_amount": "123400"}
    assert ce.short_of_letter(HONEST_013, letter, DOCS_013, PAGES_013) is None
