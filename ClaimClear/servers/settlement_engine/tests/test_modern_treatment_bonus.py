"""Second held-out batch (30 Nov 2026): cumulative bonus, the modern-treatment sub-limit, and a letter whose admission
date disagrees with the bill. Each rule is from the Go Digit wording: B.11/B.51 (sum insured and cumulative bonus are
the year's limit), C.6 (listed modern treatment methods up to 50% of sum insured per policy period)."""

from dataclasses import replace
from decimal import Decimal

from engine import DeductionKind, Verdict, audit_letter, compute_settlement, reproduce_letter_row
from engine import calculators as calc
from engine.matcher import classify_row
from engine.models import RowKind
from engine.rules import default_rules, rules_from_dict
from factories import claim, letter, line, past, policy, row


def test_cumulative_bonus_is_part_of_the_sum_insured_left(rules):
    p = replace(policy(si=400000), cumulative_bonus=Decimal(40000))
    history = [past("E1", "2025-09-01", 166250)]
    assert calc.remaining_sum_insured(p, history) == Decimal("273750")          # 4,40,000 - 1,66,250
    assert calc.remaining_sum_insured(policy(si=400000), history) == Decimal("233750")


def test_the_bonus_lifts_the_cap_on_payable(rules):
    c = claim([line("L01", "Surgeon fee", 300000)])
    p = policy(si=200000)
    capped = compute_settlement(c, p, rules)
    lifted = compute_settlement(c, replace(p, cumulative_bonus=Decimal(100000)), rules)
    assert capped.payable_amount == Decimal("200000.00") and lifted.payable_amount == Decimal("285000.00")
    assert any(d.kind == DeductionKind.SUM_INSURED_EXHAUSTED for d in capped.deductions)
    assert not any(d.kind == DeductionKind.SUM_INSURED_EXHAUSTED for d in lifted.deductions)


def test_modern_treatment_methods_are_recognised_by_name_only():
    assert calc.is_modern_treatment("Laser prostate surgery") and calc.is_modern_treatment("Robotic hysterectomy")
    assert calc.is_modern_treatment("Intravitreal anti-VEGF injection")
    assert not calc.is_modern_treatment("Laparoscopic appendectomy", "Phaco with IOL", "Injection ceftriaxone")


def test_the_limit_is_fifty_percent_by_default_and_read_from_the_rules():
    assert default_rules().modern_treatment_pct_of_si == Decimal(50)
    raw = {"room_rent_per_day": {"pct_of_sum_insured": 2, "max_inr": 5000}, "icu_per_day": {"pct_of_sum_insured": 5, "max_inr": 10000},
           "cataract_per_eye": {"pct_of_sum_insured": 25, "max_inr": 40000}, "copay_pct": 5, "initial_waiting_period_days": 30,
           "listed_illness_waiting_months": [24], "pre_existing_waiting_months": 36, "modern_treatment_pct_of_sum_insured": 40}
    assert rules_from_dict(raw).modern_treatment_pct_of_si == Decimal(40)


def test_a_modern_treatment_is_capped_before_the_copay(rules):
    # 50% of 2,00,000 = 1,00,000; admissible 1,41,200 is cut to 1,00,000, then 5% co-pay on 1,00,000
    c = claim([line("L01", "Urologist fee", 60000), line("L02", "OT charges", 81200)], procedure="Laser prostate surgery")
    r = compute_settlement(c, policy(si=200000), rules)
    cut = [d for d in r.deductions if d.kind == DeductionKind.MODERN_TREATMENT_LIMIT]
    assert cut and cut[0].amount == Decimal("41200.00")
    assert r.copay_amount == Decimal("5000.00") and r.payable_amount == Decimal("95000.00")


def test_earlier_modern_treatment_this_year_uses_the_limit(rules):
    c = claim([line("L01", "Urologist fee", 60000)], admission="2026-01-19", procedure="Robotic surgery")
    history = [past("E1", "2025-10-01", 70000, procedure="Robotic prostatectomy"),
               past("E2", "2025-11-01", 30000, procedure="Appendectomy")]              # not a modern treatment
    r = compute_settlement(c, policy(si=200000), rules, history)
    cut = [d for d in r.deductions if d.kind == DeductionKind.MODERN_TREATMENT_LIMIT]
    assert cut and cut[0].amount == Decimal("30000.00")                                  # 1,00,000 - 70,000 left


def test_an_ordinary_claim_has_no_modern_treatment_limit(rules):
    r = compute_settlement(claim([line("L01", "Surgeon fee", 150000)], procedure="Laparoscopic appendectomy"),
                           policy(si=200000), rules)
    assert not any(d.kind == DeductionKind.MODERN_TREATMENT_LIMIT for d in r.deductions)


def test_a_modern_treatment_row_is_audited_against_the_limit(rules):
    assert classify_row("Modern treatment limit, balance available Rs 1,00,000.00") == RowKind.MODERN_TREATMENT
    c = claim([line("L01", "Urologist fee", 60000), line("L02", "OT charges", 81200)], procedure="Laser prostate surgery")
    right = letter([row("R1", "Modern treatment limit, balance available Rs 1,00,000.00", 41200)], 141200, 95000, copay=5000)
    wrong = letter([row("R1", "Modern treatment limit, balance available Rs 50,000.00", 91200)], 141200, 47500, copay=2500)
    hist = [past("E0", "2025-08-01", 0, status="rejected")]          # a history, so the limit can be checked
    assert reproduce_letter_row(right, c, policy(si=200000), rules, hist, row_id="R1").verdict == Verdict.MATCHES_POLICY
    assert reproduce_letter_row(wrong, c, policy(si=200000), rules, hist, row_id="R1").verdict == Verdict.DOES_NOT_MATCH_POLICY


def test_a_letter_admission_date_that_disagrees_with_the_bill_is_reported(rules):
    c = claim([line("L01", "Surgeon fee", 20000)], admission="2026-08-14", discharge="2026-08-18")
    same = replace(letter([], 20000, 19000, copay=1000), admission=c.admission)
    other = replace(same, admission=c.admission.replace(year=2025))
    assert audit_letter(same, c, policy(start="2026-04-01", end="2027-03-31"), rules).document_disagreements == []
    found = audit_letter(other, c, policy(start="2026-04-01", end="2027-03-31"), rules).document_disagreements
    assert len(found) == 1 and "14-Aug-2025" in found[0] and "14-Aug-2026" in found[0]
