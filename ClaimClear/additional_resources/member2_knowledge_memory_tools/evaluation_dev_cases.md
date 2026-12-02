# Whole-application run over the development cases

Every case of `development/dev_data/dataset/dev` goes through the agents' toolkit and all five MCP servers, the way
Member 3's graph will call them, and is scored against its answer file.

```bash
.venv-agents/Scripts/python.exe development/dev_eval/dev_cases/run.py                  # all 42 dev cases (servers over stdio)
.venv-agents/Scripts/python.exe development/dev_eval/dev_cases/run.py --only gen-dev-147e01 syn-dev-005
.venv/Scripts/python.exe scripts/dev_servers.py                         # in another terminal, then:
.venv-agents/Scripts/python.exe development/dev_eval/dev_cases/run.py --http            # the same over HTTP
```

On Windows, set `PYTHONIOENCODING=utf-8` if the console can't print ₹.

## What happens for each case

| Step | Who in the graph | Tools |
|---|---|---|
| 1. Upload | the app | `case_records.register_dataset --split dev` into `var/dev_cases/case_store` |
| 2. Read every document | document reader | `list_case_documents`, `get_document_text`; guardrail signals (unreadable pages, hidden or untrusted content) |
| 3. Policy | policy analyst | `get_policy`, `get_policy_wording`, `get_claim_history` |
| 4. Extract claim and letter | document reader | **development stand-in** (`extract.py`), see below |
| 5. Audit | settlement auditor | `expected_settlement`, `reproduce_deduction` for every row (plus COPAY or REJECTION) |
| 6. Explain and check | explainer, critic | `clauses_for_rule` for every row's rule in the case's wording (with the `case_id`, so an uploaded wording `upload:doc_…` works; an upload has no rule map, which counts as a rule without a clause, as in the graph's explainer), `audit_settlement_letter`, the critic's figure check |
| 7. Score | evaluation | overall verdict, each row's verdict, the policy-correct payable and the disputable amount, against `answers/` |

Routes the run can end in:

| Route | Meaning |
|---|---|
| `offer_grievance` | some rupees may be disputable |
| `no_grievance` | nothing disputable |
| `ask_user` | the engine needs an answer first (for example room pricing, or the condition type) |
| `invalid_extraction` | the extracted claim is impossible (discharge before admission); the graph would send it back |
| `ask_user_for_policy` | no policy on record; the graph would ask the user to confirm the schedule |

**Extraction stand-in.** Without an LLM there is no document reader agent, so `extract.py` provides
the `{claim, letter}` it would produce:

* **Synthetic cases:** the printed fields recorded for the bill and letter.
* **gen-data cases:** the PDFs, parsed by rebuilding table rows from word positions (item rows,
  day-wise rows, other bills, letter assessment rows, co-payment, rejection reason). The letter's
  closing paragraph ("the hospital may collect…", "authorised signatory", …) is never read into its
  last row, and the letter's own admission date is read from its "Admission / discharge" line
  (`LetterIn.admission`), so the engine can compare it with the bill's.

Every gen-data letter reconciles exactly (claimed − deductions − co-pay = paid), and every gen-data
bill adds up to its printed total. So differences in the results come from the checks, not from
reading.

When a bill prints the policy number with look-alike characters, the run uses the schedule's number
from `get_policy` and raises a guardrail flag, as the graph should.

## Results

Written to [`results/dev_cases.md`](../../development/dev_eval/dev_cases/results/dev_cases.md) (one line per case) and `results/dev_cases.json`
(every step's output). The current run:

| Source | Cases | Ran to the end | Overall verdict right | Row verdicts right | Payable right (±₹1) | Disputable right (±₹1) |
|---|---|---|---|---|---|---|
| synthetic | 22 | 22 | 21/22 | 20/20 | 14/14 | 21/21 |
| gen-data | 20 | 20 | 20/20 | 70/73 | 17/17 | 19/19 |
| all | 42 | 42 | 41/42 | 90/93 | 31/31 | 40/40 |

False disputes: none of the 67 rows the answer files call `matches_policy` is called
`does_not_match_policy`. Until 1 December gen-dev-50b4e6 was one (a recorded decision, see below); Member 4's
rebuild of the generated answer keys to IRDAI's 2020 proportionate rule settled it. The multi-agent graph gives
the same results as this fixed workflow (C0) on all 42 cases. The 30 November held-out fixes changed no
dev result.

The first run, before the engine fixes below, gave synthetic 12/22 overall and 17/20 rows, and gen-data
8/20 overall, 18/74 rows, 3/14 payable and 3/15 disputable. The run before the 18 November fixes (integrity
checks, rejection evidence, the condition the insurer accepted, co-pay order) gave 34/42 overall, 88/94 rows,
26/30 payable and 34/38 disputable.

### From the first run to today

| Run | Dev (42): overall · rows · payable · disputable · false disputes | Held-out (53): overall · rows · payable · disputable · false disputes |
|---|---|---|
| **First run** (dev 13 Nov, before any engine fix; held-out 30 Nov) | 20/42 (47.6%) · 35/94 (37.2%) · gen-data 3/14 · gen-data 3/15 · – | 30/53 (56.6%) · 116/165 (70.3%) · 18/40 · 24/45 · 9/116 |
| After the first engine fixes (13 Nov) | 34/42 · 88/94 · 26/30 · 34/38 · – | – |
| After the integrity checks and multi-invoice stays (18–20 Nov) | 40/42 · 89/94 · 28/31 · 37/40 · 1/67 | – |
| After the held-out fixes (30 Nov) | 40/42 · 89/94 · 28/31 · 37/40 · 1/67 (unchanged) | 38/53 (71.7%) · 126/165 (76.4%) · 23/40 · 30/45 · 7/116 |
| **Today**: answer keys follow the IRDAI 2020 rule (1 Dec, branch `irdai2020-cases`) | **41/42 (97.6%) · 90/93 (96.8%) · 31/31 · 40/40 · 0/67** | **40/53 (75.5%) · 136/164 (82.9%) · 34/40 · 42/45 · 0/118** |

The first dev run's payable and disputable figures were recorded for the gen-data cases only. Row totals move by
one (94 → 93, 165 → 164) because the rebuilt letters list one row fewer. On 1 December no engine code changed:
Member 4 found the case generator applied the pre-2020 proportionate rule (only medicines spared; ICU above its cap
triggers the cut) and rebuilt the generated cases' wordings, letters and answers with IRDAI's 2020 rule, the rule
the engine already applied (5 dev and 16 held-out answers; verdicts unchanged, only amounts). The graph gives the
same results as C0 on 42/42 dev and 53/53 held-out.

Every case read its documents, its wording status and, where a policy is on record, its policy and
history. policy-kb returned a clause for every rule a row cited except "GST follows the charge", which
has no clause in the wording, so its rule map entry is empty by design. The critic found no
unsupported figures in any draft.

## What the gen-data cases showed, and what was fixed

These cases were made independently, with another insurer's wording and phrasing, so they showed where
the engine was narrow. Every fix has hand-worked tests in
`servers/settlement_engine/tests/test_dev_case_gaps.py`.

| Gap | Cases (`gen-dev-…`) | Fix |
|---|---|---|
| **Items the policy never pays as separate lines were missing.** Gauze, cotton, eye kit and drape, urine bag, nebuliser kit, crepe bandage, mineral water, registration, file opening, documentation and discharge charges were treated as payable, or not recognised. An unrecognised "Mineral water" also made the engine ask about room pricing, which blocked every row of three cases | 147e01, 2d5fa8, 50b4e6, 673d78, 6a82b1, 81d177, 821b7c, a0a2f1, acf2ec, b4331d, c1c12e, c7b1bc, e795d7, f312d4 | IRDAI's Annexure A, Lists I–IV, in `categories.ANNEXURE_A`. Letter rows citing "List I–IV", "Annexure" or "part of room/procedure charges" are classified as non-payable rows, not room-rent rows |
| **Too hesitant to call out a mistake.** With the right policy figure in hand, the engine said "can't verify" whenever it couldn't rebuild the insurer's arithmetic | 147e01, 2d5fa8, 3ce156, 81d177, acf2ec, c7b1bc | After every hypothesis is tested, a deduction larger than the policy figure is `does_not_match_policy`, and the insurer is asked for its working. It stays `not_verifiable` when the insurer took less, when the row names a line the engine doesn't recognise, or when it is part of a line that groups many items. New hypothesis: cataract limit shared between the two eyes |
| **Rules missing** | 3ce156, 54ac32, 6ad373, b4331d, e795d7, f312d4 | Road ambulance up to ₹2,000 per hospitalisation; dated bills more than 30 days before admission or 60 days after discharge are outside cover |
| **Rows matched to the wrong line.** "Platelets - blood products not payable" was measured against the attendant-food line, "Crepe bandage" against registration | 6ad373, c1c12e | A row about particular lines is measured against the engine's deduction on the lines it names |
| **Whole-claim checks missing** | 9e8683, e8b46c, 673d78, b4331d; syn-dev-018, 020, 008, 013 | A rejection for an admission "outside the policy period" is checked against the schedule; the waiting-period list comes from the condition (hernia is on the 24-month list); a claim for a hospitalisation an earlier settled claim already paid is not admissible; a test the bill charges twice that the insurer paid is flagged (`inconsistent_documents`); "Room / ICU rent above limit" rows count both caps; an amount the bill's printed total carries but no line supports matches when the insurer takes it out |

## What is still different, and why

| Case | What differs | Why |
|---|---|---|
| gen-dev-50b4e6, 6a82b1, a0a2f1 | **Settled on 1 December.** Until then: the proportionate deduction (₹15,046.15 vs the answer's ₹17,988 on 50b4e6), so the payable and disputable amounts; only 50b4e6's overall verdict differed | The answer keys now follow IRDAI's 2020 rule too (Member 4's rebuild, branch `irdai2020-cases`); all three score right |
| gen-dev-0fa297 | Rows wait for an answer | The bill has fresh frozen plasma. IRDAI's circular doesn't say whether blood products may be cut, so the engine asks whether the hospital prices them by room type. The overall verdict (`not_verifiable`) is right |
| syn-dev-021 | A pharmacy bill with no admission date asks for it (`not_verifiable`; the answer says `matches_policy`) | By design (`Q-ADMISSION`): settling it needs a judgement about the admission that the documents don't give |

Fixed on 18 November (tests in `servers/settlement_engine/tests/test_integrity.py` and `test_letter_settles.py`):

| Case | Was | Fix |
|---|---|---|
| syn-dev-004, 006, 012, 015 | A rejection for impossible dates, fraud, an invented hospital or an altered date came back `not_verifiable` or stopped | **Integrity checks** (`engine/integrity.py`) find the evidence in the documents: discharge before admission, room days beyond the stay, inpatient lines dated outside the stay, a malformed GSTIN. A definite finding confirms the letter's REJECTION row (hypotheses `not_genuine_documents`, `waiting_period_on_line_dates`), payable ₹0. The engine still never accuses: it reports what the documents show |
| syn-dev-017 | Asked which waiting-period list a meniscus tear is on | A **paid** claim with no waiting-period row means the insurer accepted the condition; the engine takes it from the letter (fact `F-CONDITION-FROM-LETTER`, kind `assumption`), and the explanation says so |
| gen-dev-b4331d | ₹215.50 disputable against the answer's nothing | The co-pay was computed before the row the engine can't verify, so that row no longer rescales the co-pay (keep factor 1); see below |

Fixed on 20 November (tests in `test_integrity.py` and `test_letter_gaps.py`):

| Case | Was | Fix |
|---|---|---|
| syn-dev-014 | One stay billed on two invoices: the development reader took only the first, so the payable was ₹1,88,955 instead of ₹3,24,425 (the verdict was right) | Invoices of the same stay (same IP number, or patient ID and dates) are one claim (`engine/dataset.py`, `claim_from_invoices`); the claim keeps every invoice number (`bill_numbers`) and the new integrity finding `split_invoices` names the split. Payable 27/31 → 28/31 |

## Where the answer key may be wrong

### Proportionate deduction (gen-dev-50b4e6, 6a82b1, a0a2f1)

When the room is above its limit, part of the other hospital charges is cut in proportion. The engine
and these three answers disagree on **which charges** the cut may touch, and on **what triggers it**.

| Source | Charges never cut | Triggered by |
|---|---|---|
| The case's own wording (fictional insurer, UIN XNHHLIP20161V011920), clause 4.1 Note 2 | "cost of medicines" only | room **or** ICU above its limit |
| Go Digit's filed Arogya Sanjeevani wording (GODHLIP24179V022324), clause C.1.1 Notes 2–3 | pharmacy and consumables, implants and medical devices, diagnostics; nothing where the hospital doesn't price by room category | room or ICU above its limit |
| IRDAI circular IRDAI/HLT/REG/CIR/151/06/2020 (June 2020) | pharmacy and consumables, implants and medical devices, diagnostics; and no proportionate deduction on ICU charges | — |
| **The engine** | the circular's list, and ICU | a room above its cap only |
| **The answer key** ("DECISIONS #1, #2") | medicines only (consumables, implants and diagnostics are cut) | the lower of the room and ICU ratios |

On gen-dev-50b4e6 (room ₹6,500 a day against a ₹5,000 cap, one ICU day at ₹12,000 against ₹10,000):

* **The answer:** cuts ₹77,950: surgeon, anaesthesia, physician, operation theatre, laboratory and
  radiology, and consumables. It uses the room ratio 5,000/6,500, the lower of the two, which gives
  ₹17,988.
* **The engine:** cuts ₹65,200: surgeon, anaesthesia, physician and operation theatre. It leaves out
  tests and consumables, and works out 65,200 × (19,500 − 15,000) / 19,500 = ₹15,046.15.

**Why the engine is likely right:**

* The circular binds every insurer. A policyholder can rely on it in a grievance or before the
  Ombudsman, whatever an older copy of a wording says.
* The standard product as insurers file it now (Go Digit's copy) already carries the exemptions. The
  case's wording reads like the text before the circular.
* The answer key marks its choices as its own "DECISIONS" notes: a modelling choice by whoever made the
  cases, not something the regulation supports.

**Why the data isn't simply wrong:**

* Inside that case, the policy's own document says only medicines are spared.
* Both wordings name an ICU above its limit as a trigger.

An insurer following its printed wording could defend ₹17,988.

**Decided: keep the 2020 rule.** The engine applies IRDAI's circular whatever an older copy of a wording
says, and the policyholder can rely on it in a grievance. The three answers are left as they are (they
are Member 1's). [`decisions.json`](../../development/dev_eval/dev_cases/decisions.json) records the decision, and the run labels these cases
"answer key differs by decision" and still counts them as misses. **Update, 1 December:** Member 4 rebuilt
the generated cases with the 2020 rule (wording text, letters and answers), so the answers and the engine now
agree and these cases are no longer misses. The alternative was to follow each
case's printed wording: its exempt categories and ICU trigger would go into its rules file, and the
engine would apply the narrower rule for that wording.

### Co-pay before a disputed deduction (gen-dev-b4331d)

The letter takes the 5% co-pay (₹3,818) before its own ₹4,300 pharmacy deduction:

* **If the ₹4,300 stands,** the co-pay should have been ₹3,603, so the insurer kept ₹215 too much.
* **If it doesn't stand,** the insurer owes ₹4,300.50.

So at least ₹215.50 is owed either way, which is what the engine used to report. The answer's own note says
"if that deduction stood, co-pay should be 3,603", yet it scores the case as nothing disputable. Since
18 November the engine treats the pharmacy row as unverifiable and does not rescale a co-pay the letter worked
out before it, which agrees with the answer (₹0.50 rounding).

The checks use the standard Arogya Sanjeevani limits, because ClaimClear hasn't reviewed this insurer's
wording (`get_policy_wording` returns `not_reviewed`). The main limits match the standard product
(room 2% up to ₹5,000, ICU 5% up to ₹10,000, cataract 25% up to ₹40,000 per eye, ambulance ₹2,000,
30/60 days). The longer waiting-period list there is 48 months, not 36.

## On Complete_Dataset (2 December)

The same runs over Member 1's master copy, mapped to the standard format by `scripts/complete_dataset.py`
(`CLAIMCLEAR_DATASET=var/complete_dataset`, see the [dataset guide](dataset_guide.md#9-tools)):

* **Development, 42 cases:** every case maps and the answer keys agree; 41 / 42 overall, 90 / 93 rows, 31 / 31
  payable, 40 / 40 disputable, the graph identical to C0. The same as the standard split.
* **Evaluation, 53 of 70 cases** (the 17 newest are left out, unseen): every verdict and row is the same as on the
  standard split (40 / 53 overall, 136 / 164 rows, 42 / 45 disputable, graph = C0). Payable is 30 / 35 instead of
  34 / 40 only because five answer keys now leave the payable open (`null`, Member 1's 29 November gold-file
  review), so those cases are no longer scored on it; the local copy still had the earlier values.

## With an LLM reading the documents (30 November)

The runs above read each case with the development stand-in. The graph runner can use the app's reader instead
(Member 3's checked reader): `graph_dev_cases/run.py --llm-extract`, with the model in
`CLAIMCLEAR_EXTRACTION_MODEL`. Scored with the same `score` as above:

| 42 dev cases | Stand-in | `openai/gpt-4.1-mini` | `openai/gpt-6-luna` |
|---|---|---|---|
| Ran to a verdict | 42 | 42 | 27 |
| Overall verdict right | 40 / 42 | 37 / 42 | 26 / 42 |
| Row verdicts right | 89 / 94 | 88 / 93 | 20 / 20 (finished cases) |
| Payable · disputable within ₹1 | 28 / 31 · 37 / 40 | 27 / 31 · 35 / 39 | 17 / 18 · 26 / 27 (finished cases) |
| Reading fully right | – | 37 / 42 | 27 / 42 |
| Cost of the run | free | $0.21 | $0.10 |

`gpt-4.1-mini` loses three cases to misreading (a bill total and line count, letter rows and the policy number,
one case left "can't be checked"). `gpt-6-luna` produced impossible values on 15 cases (negative amounts, empty
or malformed line IDs, "inclusive" as a GST rate); the engine's input schemas refused them, so those reviews
stopped rather than computing a wrong figure. The reader stays on `gpt-4.1-mini`.

## Held-out cases

The 53 held-out cases (40 gen-data, 13 synthetic) were run once on 30 November through the same steps.
Their misses led to fixes from the wording, the IRDAI list or documents that contradict themselves
(cumulative bonus, the modern-treatment sub-limit, conditionally payable items, a letter admission date
that differs from the bill's, an unexplained bill-total gap, other charges dated outside the stay), each
checked on the dev cases first.

| Run | Overall verdict right | Row verdicts right | Payable right (±₹1) | Disputable right (±₹1) | False disputes |
|---|---|---|---|---|---|
| first run | 30/53 (56.6%) | 116/165 (70.3%) | 18/40 | 24/45 | 9/116 |
| after the first batch of fixes | 34/53 | 122/165 (73.9%) | 20/40 | 28/45 | 7/116 |
| after the second batch | 38/53 (71.7%) | 126/165 (76.4%) | 23/40 | 30/45 | 7/116 (6.0%) |
| answer keys follow the IRDAI 2020 rule (1 December) | **40/53 (75.5%)** | **136/164 (82.9%)** | **34/40** | **42/45** | **0/118** |

The graph gives the same results as C0 on 53/53. From the first run to today: overall 30 → 40 of 53,
rows 70.3% → 82.9%, false disputes 9 → 0. Of the 13 still wrong, 8 are by design (mostly questions nobody
answers in an unattended run) and 5 are gaps; the two IRDAI 2020 decisions became right once the answer keys
followed the same rule (no engine change). Because the
fixes came from these cases, the 53 are now seen and **not an unbiased score**.

The unbiased number will come from the 17 new evaluation cases (`CC_EVAL_054`–`CC_EVAL_070` in
`Complete_Dataset/Golden_Evaluation`, which holds the 53 held-out cases plus these 17). They have not
been run, so they stay unbiased for Member 1's final run on the frozen system.

An uploaded policy wording works for reading, search, citations and the "not reviewed" warning, but
verdicts still use the standard Arogya Sanjeevani limits (the settlement engine gives an `upload:` wording
the default limits and says so in its warnings). That is deliberate; the fix is a reviewed rules file per wording.

Improve the engine on the dev cases; never run the 17 new evaluation cases while doing it.
