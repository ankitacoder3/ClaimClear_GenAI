# ClaimClear

Checks your health-insurance settlement letter against your policy, compares your hospital bill row by row, explains every deduction in plain language with the clause behind it, and drafts a grievance only if you approve.

### Policy Wording Default
- **Default Policy Wording:** If you do not upload a policy wording document, ClaimClear automatically checks your claim against **Go Digit General Insurance Limited — Arogya Sanjeevani Policy (`GODHLIP24179V022324`)**.
- **Other Insurers / Policies:** If your policy is from another insurer or product, upload your own **policy wording PDF** alongside your hospital bill, settlement letter, and policy schedule.

### How the Agents Work
1. **Supervisor** — Plans and coordinates the review workflow.
2. **Document Reader** — Extracts bill line items, settlement deductions, dates, and diagnosis from your PDFs/scans.
3. **Policy Analyst** — Retrieves your policy terms and relevant wording clauses (BM25 + vector search + reranking).
4. **Settlement Auditor** — Runs deterministic `Decimal` calculations across 51 methods to check every deduction.
5. **Critic** — Independently re-verifies every figure, verdict, and clause citation.
6. **Explainer** — Generates a plain-language, row-by-row guide (including proportionate deduction, sub-limit, and co-pay).
7. **Grievance Agent** — Drafts a dispute letter only for disputable rows and waits for your approval before filing.

Synthetic demo data only. Guidance, not legal or medical advice.
