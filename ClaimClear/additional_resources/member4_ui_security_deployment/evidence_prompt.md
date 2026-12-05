# Prompt: create or update your evidence

Copy everything below the line into your coding agent (Claude Code, Codex, Cursor), run from the repository root.
Replace the three values in angle brackets first.

---

I am **<Team Member N: Full Name>**, owner of **<your layer, e.g. evaluation and the golden dataset>** in ClaimClear
(IITB GenAI capstone). My folder is `<ClaimClear/additional_resources/memberN_...>`. Help me create or update my
evidence for the final submission. Work in small steps and show me each change before committing. Do not push.

**What the team already has (follow the same pattern):**

1. `README.md` → **Final project report**: submission links (Drive folder, slides, contribution log, demo video,
   source code with CI, live deployment). Do not change this part.
2. `README.md` → **## 7. Evidences**: one `### Team Member N: Name` subsection per member, each with one line saying
   what the member owns, a link to their full evidence page, and a short table `Area | Item | Evidence`. Areas are
   the member's 3–4 main areas in bold; each item is one line with a number where one exists (e.g. "attacks flagged
   1/30 → 21/29"); evidence cells are short links (`[doc](…)`, `[code](…)`, `[📸](…)`). Team Member 4's subsection
   is the model.
3. A full evidence page in the member's own folder (Team Member 4:
   `ClaimClear/additional_resources/member4_ui_security_deployment/evidences.md`): a links table, an overview
   table, one numbered section per area (1.1, 1.2, …), screenshots in an `evidence/` subfolder named after their
   section (`2_1_guardrail_demo.jpg`), and a short "Known gaps" list.
4. The team contribution log (Google Sheet): one cell per meeting row in the member's column, a few lines, each line
   ending with its links (commit, code, 📸, doc). Links there must be full GitHub URLs
   (`https://github.com/ankitacoder3/ClaimClear_GenAI/blob/MAIN/...`, commits as `/commit/<sha>`).

**Do this:**

1. Find my work: `git log --author="<my git name>"` (I may have more than one author name), my folder, and the
   README layer/owner table. List what I built, grouped into 3–4 areas, with the date of each piece.
2. Update my subsection in README section 7 (create it if missing, in member order) in the pattern above.
3. Create or update my full evidence page in my folder. Take screenshots only of things that exist (a running page,
   a CI run, a results table); never mock one up.
4. Write my contribution-log column as an HTML table (one row per meeting row of the sheet, blank rows where the
   sheet has spacer rows) so I can copy it and paste it into the Google Sheet with the links intact.
5. Check that every relative link in what you wrote points to a file that exists, and every commit link is on
   `origin/MAIN`.

**Rules:**

- Only claim what a file, commit or run shows. If something has no evidence, say so or leave it out.
- Keep it short: tables and one-line items, no essays, no line-by-line list of files.
- Don't change other members' sections or files.
- Don't compute rupee amounts yourself; quote them from the files.
- Commit locally with a one-line title (e.g. "Evidence: Team Member N"), show me the diff, and wait for my OK
  before pushing.
