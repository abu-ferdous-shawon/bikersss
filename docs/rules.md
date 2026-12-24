# Business defaults and rules

## Business defaults (not confirmed by the client)
Keep each one configurable and list them in `docs/open_questions.md`.
- VAT available but off.
- bKash and Nagad recorded manually, no API.
- Returns over BDT 5,000 or older than 7 days need manager approval.
- Credit sales for registered customers only.
- Standard double-entry accounting.
- Negative stock off unless the Administrator enables it.
- One shop, about 5 users, designed so branches can be added later.
- Online only, cloud VM. No warranty handling.

## Business rules
- Finalised invoices are never edited. Correct them by return or cancellation with a reason.
- Every sale, return and receipt creates a stock movement.
- Wholesale price applies for wholesale customers or when selected at checkout.
- Records with history are disabled or archived, not erased.
- No partial saves. Track who changed what and when.
- Product search returns in under 1 second. Secure login, password policy and session timeout.

## Not available yet
No real client data, production VM or domain. Build templates, clearly fake seed data, deployment scripts and a runbook. Mark real import and live deployment as **pending**, never as done.