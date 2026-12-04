"""The checked document reader: ``extraction.llm_extractor`` with four fixes for what the dev cases showed (an add-on:
``extraction.py`` is unchanged and its prompt, normaliser, arithmetic checks and second ask are reused as they are).

Why (development cases, 26 Nov 2026; "Why the Dev Cases Passed, Then Failed"): given a correct reading the engine got
every verdict right, and every product-path failure came from the reading. Four reading errors were found, and this
reader removes each in plain code:

1. **The co-pay read twice.** The letter prints its co-payment among the deductions; the model put it in
   ``copay_amount`` and again as a deduction row, so the engine checked it twice and ``letter_issues`` never added up.
   ``fold_copay`` removes the repeat (or moves a lone co-pay row into ``copay_amount``) and numbers the rows again the
   way the letter's own rows and the answer files count them (R1, R2, ... without the co-pay).
2. **The insurer's reasons copied onto the bill.** The bill is read beside the letter, so the model marked bill lines
   "not payable" because the insurer said so, and the engine then agreed with the insurer (gen-dev-6ad373: a payable
   blood product, Rs 9,595 short). ``engine_decides`` clears the model's per-line ``non_payable`` and ``category``
   and the letter rows' ``kind``: the engine works them out from the printed words, as it does for every correct
   reading (all 42 dev cases give the same results with these fields cleared).
3. **Lines dropped from a second bill.** When the bill lines still don't add up to the printed total after the second
   ask, each bill file is read on its own and the lines are joined (gen-dev-3ce156: the three lines of
   ``other_bills.pdf`` were missed in one run).
4. **Readings that change from run to run.** The bill is read ``CLAIMCLEAR_READER_VOTES`` times at once (default 2)
   and the reading that adds up is kept; the bill and the letter are read at the same time, so this costs no waiting.
5. **Only printed amounts.** A bill that really doesn't add up (a net amount above its lines: syn-dev-013, ₹15,000
   with no line behind it) made fixes 3 and 4 prefer a reading where the model had invented a line to make it add up.
   Every choice between readings (the second ask, the votes, the per-file read) now first prefers the reading whose
   line amounts are all printed on the bill, then the one that adds up (``unprinted_lines``).
6. **A second bill stored as "other".** The chat stores a second bill (other_bills.pdf) with role "other", so it was
   never read as a bill: every reading took bill.pdf alone and added up to its own total (gen-dev-3ce156, 54ac32).
   "Other" uploads are now read with the bills, and with more than one bill file, lines short of the letter's
   claimed amount trigger the per-file read (kept only if all its amounts are printed and it comes closer).

``make_extractor(llm)`` is what the apps call: this reader, or the original one with ``CLAIMCLEAR_READER=classic``
(for comparisons). ``checks`` keeps the original shape (``found`` / ``left`` per document) and adds what was done.
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
import re
from decimal import Decimal, InvalidOperation
from typing import Any, Optional

from . import extraction as ex

log = logging.getLogger("claimclear.graph")

READER_ENV = "CLAIMCLEAR_READER"            # "classic": the original llm_extractor; anything else: this reader
VOTES_ENV = "CLAIMCLEAR_READER_VOTES"       # bill readings made at once (1-3, default 2)
DEFAULT_VOTES = 2
FILE_ROLES = ("bill", "other_bills", "other")   # the files whose lines make up the claim ("other": the chat stores a
#                                                   second bill such as other_bills.pdf with this role)
COPAY_TEXT = re.compile(r"\bco[-\s]?pay(ment)?\b", re.I)
ROW_ID = re.compile(r"^R(\d+)$")
ONE_FILE = ("\n\nThe documents above are ONE of the hospital's bills for this claim. List every line item printed on "
            "it, in order, exactly as printed, including a line that repeats an earlier one.")


def votes() -> int:
    try:
        return max(1, min(3, int(os.environ.get(VOTES_ENV, "") or DEFAULT_VOTES)))
    except ValueError:
        return DEFAULT_VOTES


# --------------------------------------------------------------------------- plain-code fixes on a reading


def is_copay_row(row: dict) -> bool:
    return row.get("kind") == "copay" or bool(COPAY_TEXT.search(str(row.get("particulars") or "")))


def _renumbered(rows: list[dict], before: list[dict]) -> list[dict]:
    """Rows numbered R1..Rn again, when the reading numbered every row R1..Rm in order (so the labels were counted,
    not printed out of order); otherwise the labels are kept as read."""
    ids = [ROW_ID.match(str(r.get("row_id") or "")) for r in before]
    if not all(ids) or [int(m.group(1)) for m in ids] != list(range(1, len(before) + 1)):
        return rows
    return [{**r, "row_id": f"R{i}"} for i, r in enumerate(rows, start=1)]


def fold_copay(letter: dict) -> dict:
    """The co-payment belongs in ``copay_amount`` only: the engine adds its own COPAY row.

    * ``copay_amount`` read and a co-pay row of the same amount (within Rs 1): the row is a repeat and is dropped.
    * no ``copay_amount`` and co-pay rows: their amounts move into ``copay_amount``.
    * anything else (a co-pay row of a different amount): left as read.
    """
    rows = list(letter.get("rows") or [])
    copay = [r for r in rows if is_copay_row(r)]
    if not copay or letter.get("letter_type") == "rejection":
        return letter
    have = ex._dec(letter.get("copay_amount"))
    out = dict(letter)
    if have:
        drop = [r for r in copay if (a := ex._dec(r.get("amount"))) is not None and abs(a - have) <= ex.TOLERANCE]
        if not drop:
            return letter
    else:
        amounts = [ex._dec(r.get("amount")) for r in copay]
        if any(a is None for a in amounts):
            return letter
        drop = copay
        out["copay_amount"] = str(sum(amounts, Decimal(0)))
    keep = [r for r in rows if not any(r is d for d in drop)]
    out["rows"] = _renumbered(keep, rows)
    return out


def engine_decides(claim: Optional[dict] = None, letter: Optional[dict] = None) -> tuple[Optional[dict], Optional[dict]]:
    """Clear the judgements the engine makes itself: each bill line's ``non_payable`` and ``category``, and each
    letter row's ``kind``. What is printed (descriptions, amounts, labels) is kept."""
    if claim is not None:
        claim = {**claim, "lines": [{k: v for k, v in line.items() if k not in ("non_payable", "category")}
                                    for line in claim.get("lines") or []]}
    if letter is not None:
        letter = {**letter, "rows": [{k: v for k, v in row.items() if k != "kind"} for row in letter.get("rows") or []]}
    return claim, letter


def _fingerprint(claim: dict) -> tuple:
    amounts = [ex._dec(x.get("amount")) for x in claim.get("lines") or []]
    total = sum((a for a in amounts if a is not None), Decimal(0))
    return len(amounts), str(total.quantize(Decimal("0.01")))


# where a bill line's amount may be printed: the bills, and "other" uploads (the chat stores a second bill such as
# other_bills.pdf as "other"); never the letter (it prints the very deduction an invented line would copy) or policy
PRINTED_ROLES = ex.BILL_ROLES + ("other",)
AMOUNT_TEXT = re.compile(r"\d{1,3}(?:,\d{2,3})+(?:\.\d+)?|\d+(?:\.\d+)?")   # 1,08,400.00 / 12,600.00 / 4200
PAISA = Decimal("0.01")


def printed_amounts(text: str) -> set[Decimal]:
    """Every number printed in ``text`` (Indian or Western digit grouping), to the paisa."""
    found = set()
    for m in AMOUNT_TEXT.finditer(text or ""):
        try:
            found.add(Decimal(m.group().replace(",", "")).quantize(PAISA))
        except InvalidOperation:
            continue
    return found


def unprinted_lines(claim: dict, printed: set[Decimal]) -> list[str]:
    """Bill lines whose amount is printed nowhere on the bill: the model invented or changed a figure (for instance
    to make the lines meet the printed total). Nothing to check against (no numbers in the text): none."""
    if not printed:
        return []
    out = []
    for line in claim.get("lines") or []:
        amount = ex._dec(line.get("amount"))
        if amount is not None and abs(amount).quantize(PAISA) not in printed:
            out.append(f"{line.get('description') or 'a line'}: {amount}")
    return out


def _rank(claim: dict, issues: list[str], printed: set[Decimal]) -> tuple[int, int]:
    """Lower is better: first a reading whose line amounts are all printed on the bill, then fewer arithmetic
    discrepancies. Yes/no, not a count, so a poorly read bill (no reading fully printed) falls back to fewer
    discrepancies alone, and a reading with more lines is never penalised for them."""
    return (1 if unprinted_lines(claim, printed) else 0), len(issues)


# --------------------------------------------------------------------------- the reads


async def _read_bill(reader: Any, schema: dict, prompt: str, printed: set[Decimal]) -> tuple[dict, list[str], list[str]]:
    """``extraction._read`` for the bill (same second ask, same prompt), but the second reading replaces the first only
    when it ranks better by ``_rank``: a reading that adds up by an amount the bill doesn't print never wins."""
    first = ex.normalise(dict(await ex._ask(reader, prompt)), schema)
    issues = ex.bill_issues(first)
    if not issues:
        return first, [], []
    try:
        again = ex.normalise(dict(await ex._ask(reader, prompt + ex.RECHECK.format(
            issues="; ".join(issues), previous=json.dumps(first, ensure_ascii=False, default=str)[:6000]))), schema)
    except Exception as exc:                             # the second ask is a bonus: keep the first reading
        log.info("second bill ask failed (%s)", type(exc).__name__)
        return first, issues, issues
    left = ex.bill_issues(again)
    return (again, issues, left) if _rank(again, left, printed) < _rank(first, issues, printed) else (first, issues, issues)


async def _bill_votes(reader: Any, schema: dict, prompt: str, n: int,
                      printed: set[Decimal]) -> tuple[dict, list[str], list[str], dict]:
    """``n`` bill readings at once (each with the second ask); keep the best by ``_rank``, then the most lines."""
    got = await asyncio.gather(*(_read_bill(reader, schema, prompt, printed) for _ in range(n)),
                               return_exceptions=True)
    ok = [g for g in got if not isinstance(g, BaseException)]
    if not ok:
        raise got[0]
    best = min(ok, key=lambda g: (*_rank(g[0], g[2], printed), -len(g[0].get("lines") or [])))
    info = {"votes": len(ok), "agreed": len({_fingerprint(g[0]) for g in ok}) == 1}
    return best[0], best[1], best[2], info


async def _per_file(reader: Any, schema: dict, claim: dict, documents: list[dict], pages: dict) -> Optional[dict]:
    """Each bill file read on its own, the lines joined in file order, the rest of the claim kept as read."""
    files = [d for d in documents if d.get("role") in FILE_ROLES and d["document_id"] in pages]
    if not files:
        return None
    parts = await asyncio.gather(*(ex._ask(reader, ex._prompt(ex._text([d], pages, FILE_ROLES)) + ONE_FILE)
                                   for d in files), return_exceptions=True)
    lines: list[dict] = []
    totals: list[Optional[Decimal]] = []
    for part in parts:
        if isinstance(part, BaseException):
            log.info("per-file bill read failed (%s)", type(part).__name__)
            return None
        part = ex.normalise(dict(part), schema)
        lines += part.get("lines") or []
        totals.append(ex._dec(part.get("printed_total")))
    if not lines:
        return None
    joined = {**claim, "lines": ex.normalise_item_ids(lines, "line_id", "L")}
    if len(files) > 1 and all(t is not None for t in totals):      # each file's own printed total, added up
        joined["printed_total"] = str(sum(totals, Decimal(0)))
    return joined


def _lines_total(claim: dict) -> Decimal:
    """The bill lines as read, with their GST, less any discount (as ``extraction.bill_issues`` adds them)."""
    total = Decimal(0)
    for line in claim.get("lines") or []:
        amount = ex._dec(line.get("amount")) or Decimal(0)
        total += amount + amount * (ex._dec(line.get("gst_pct")) or Decimal(0)) / 100
    return total - (ex._dec(claim.get("discount")) or Decimal(0))


def short_of_letter(claim: dict, letter: dict, documents: list[dict], pages: dict) -> Optional[Decimal]:
    """With more than one bill file, how far the bill lines fall short of the amount the letter says was claimed
    (gen-dev-3ce156: only bill.pdf read, other_bills.pdf missed, every reading adding up to bill.pdf's own total).
    ``None`` when there is one bill file (a bill that doesn't reach the claim is then the insurer's point to make:
    syn-dev-013) or nothing to compare."""
    files = [d for d in documents if d.get("role") in FILE_ROLES and d["document_id"] in pages]
    claimed = ex._dec((letter or {}).get("claimed_amount"))
    if len(files) < 2 or claimed is None:
        return None
    gap = claimed - _lines_total(claim)
    return gap if gap > ex.TOLERANCE else None


def checked_extractor(llm: Any):
    """An ``Extractor`` (same call and result as ``extraction.llm_extractor``) with the four fixes above."""
    from .chat import with_max_tokens
    llm = with_max_tokens(llm, ex.extraction_max_tokens())

    async def extract(toolkit: Any, case_id: str, documents: list[dict], pages: dict[str, dict]) -> dict:
        claim_schema, letter_schema = toolkit.schema("ClaimIn"), toolkit.schema("LetterIn")
        claim_reader = llm.with_structured_output(claim_schema)
        letter_reader = llm.with_structured_output(letter_schema)
        bill_prompt = ex._prompt(ex._text(documents, pages, PRINTED_ROLES + ex.LETTER_ROLES))   # "other" too: a 2nd bill
        letter_prompt = ex._prompt(ex._text(documents, pages, ex.LETTER_ROLES))

        printed = printed_amounts(ex._text(documents, pages, PRINTED_ROLES))     # bills' figures, never the letter's
        (claim, bill_found, bill_left, bill_info), (letter, letter_found, letter_left) = await asyncio.gather(
            _bill_votes(claim_reader, claim_schema, bill_prompt, votes(), printed),
            ex._read(letter_reader, letter_schema, letter_prompt, lambda reading: ex.letter_issues(fold_copay(reading))))

        per_file = False
        if bill_left:
            joined = await _per_file(claim_reader, claim_schema, claim, documents, pages)
            if joined is not None and _rank(joined, ex.bill_issues(joined), printed) < _rank(claim, bill_left, printed):
                claim, bill_left, per_file = joined, ex.bill_issues(joined), True
        gap = None if per_file else short_of_letter(claim, fold_copay(letter), documents, pages)
        if gap is not None:                              # a second bill file missed: each file read on its own
            joined = await _per_file(claim_reader, claim_schema, claim, documents, pages)
            claimed = ex._dec(letter.get("claimed_amount"))
            if (joined is not None and not unprinted_lines(joined, printed)
                    and abs(claimed - _lines_total(joined)) < gap):
                claim, bill_left, per_file = joined, ex.bill_issues(joined), True

        folded = fold_copay(letter)
        unprinted = unprinted_lines(claim, printed)
        claim, letter = engine_decides(claim, folded)
        return {"claim": claim, "letter": letter, "sources": {},
                "checks": {"bill": {"found": bill_found, "left": bill_left, **bill_info, "per_file": per_file,
                                    "unprinted": unprinted},
                           "letter": {"found": letter_found, "left": letter_left,
                                      "copay_folded": folded is not letter}}}

    return extract


def make_extractor(llm: Any):
    """The reader the apps use: this one, or ``extraction.llm_extractor`` when ``CLAIMCLEAR_READER=classic``."""
    if llm is None:
        return None
    if (os.environ.get(READER_ENV) or "").strip().lower() == "classic":
        return ex.llm_extractor(llm)
    return checked_extractor(llm)
