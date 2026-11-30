# Asset audit and default answers

Prepared 2026-11-30 by the Chief of Staff. Every row is labelled VERIFIED, ASSUMPTION or UNKNOWN. SIR told the office to proceed on default answers, so each ASSUMPTION below is a default that SIR should correct. Correcting any one of them changes the plan, and the audit log records each change.

## 1. Default answers to the intake questions

| # | Question | Default used | Label | Basis |
|---|---|---|---|---|
| 1 | Location and entity | Burlington, Halton Region, Ontario, Canada. Unincorporated sole proprietor trading as "ClearGlass". Not registered for GST/HST. | ASSUMPTION | SIR's saved profile, the 289 phone area code, and repo test names (`test_burlington_exposure.py`, `test_local_growth_planner.py`). The brief says New York, but nothing on file supports that. |
| 1a | Use of "Inc." | Not used in any outreach until SIR supplies an incorporation number. | Rule 1 | Corporate words like "Incorporated" are restricted to corporations, and Ontario's business-name rules bar restricted words unless the registrant qualifies ([O. Reg. 399/21](https://www.ontario.ca/laws/regulation/r21399)). LEGAL VERIFICATION REQUIRED on the exact section. |
| 1b | Business name registration | Register "ClearGlass" as a sole proprietorship name: $60, valid 5 years. | VERIFIED fee | [ontario.ca fees page](https://ontario.ca/page/cost-time-required-to-register-change-search-for-business-name-corporation-not-for-profit). Needed when trading under a name other than your own legal name. |
| 2 | Capital | Business spend: $150 CAD over 90 days. Trading: $0 real money; paper account of 1,000 USD notional. Personal runway: unknown, so the plan favours the fastest path to cash. | ASSUMPTION | The most conservative figures consistent with the brief. |
| 3 | Time | 20 hours a week, weekdays, available for calls 9 to 5. | ASSUMPTION | — |
| 4 | Income | Floor $1,500/month by 2027-01-31. Target $4,000/month by 2027-02-28. | ASSUMPTION | The $4,000 figure is the monthly goal SIR set earlier for the business blueprint. |
| 5 | Proof a buyer can check | None on file: 0 paid clients, 0 certifications, no E&O insurance. | UNKNOWN, treated as none | No evidence supplied. |
| 6 | Accounts | GitHub: VERIFIED (this repo). Phone and personal email: on file from SIR's profile. Website, domain, business email, Stripe, PayPal, LinkedIn, X, marketplaces, brokerage: UNKNOWN. Connectors (Gmail, Drive, Notion, Stripe, Upwork) are available but were not read. | Mixed | Reading SIR's accounts needs SIR's say-so. |
| 7 | Risk limits | Whole-office monthly loss cap: $150. Channels: email (only where CASL conditions are met), phone, walk-in, and LinkedIn messages under the same CASL rules. Off-limits: testing any system without signed authorization, investment advice to others, access to patient or health records, any claim of certification authority. | ASSUMPTION | — |

## 2. Assets

| Asset | Status | Label |
|---|---|---|
| Repository ClearGla88/CG | 134 test files from the ClearGlass monorepo plus two standalone pages. Per its README, only 17 tests (3 modules) pass against code that exists. | VERIFIED |
| Revenue tooling already designed | Test names include `cashpulse_revenue_bot`, `quick_audit_funnel`, `smb_cyber_trust_kit_bot`, `email_dns_verifier`, `cpa_partner_outreach_bot`, `stripe_account_preflight`. | VERIFIED that the tests exist. UNKNOWN whether the code runs. |
| Revenue to date | No invoice, payment or client record found. | UNKNOWN |
| Working tools built today | `tools/mail_auth.py` (SPF/DMARC checker with a resolver safety check) and `trading/paper_engine.py` (paper ledger with risk rules enforced). 22 tests pass. | VERIFIED |
| Lead list | 50 Halton businesses, each with its source URL. | VERIFIED (businesses and sites, from search) |
| Sending identity | Personal iCloud address and mobile number. No business domain email found. | ASSUMPTION from the profile |
| Mailing address for the CASL footer | None on file. | UNKNOWN, and it blocks email |

## 3. What is holding revenue back

Plain version, as requested.

1. **Building instead of selling.** 134 test files for bots, most of whose code isn't here, and no evidence of a single invoice. Another system won't produce the first sale. A conversation will. This week is weighted toward outreach.
2. **Branding that costs trust locally.** Names like "Quantum-Neural Smart Glass", "System 2040 Dominance" and "Xenolith" may suit a long-range vision deck. To a Burlington law partner they read as risk. Client-facing material stays plain: what's checked, what's fixed, what it costs.
3. **The credential gap.** The brief's "Software Architect, COO, New York" isn't backed by anything on file. The offers are built so the deliverable proves itself (a check result anyone can confirm), and outreach claims no title.
4. **The sending identity fails its own test.** A pitch about email spoofing sent from a personal iCloud address invites the obvious question. A domain with SPF, DKIM and DMARC at enforcement comes first (proposal P1).
5. **Trading as income.** It isn't one, and the gate in `trading/STRATEGY.md` makes that explicit. Fees alone take about a quarter of each trade's risk at entry-tier rates.

## 4. What only SIR can supply (blocking items)

| Item | Blocks | Needed by |
|---|---|---|
| Mailing address for message footers (a mailbox service or PO box keeps the home address private) | Any email outreach (CASL identification) | Before the first email |
| Confirm the entity: incorporated or not, and where | The name used in contracts and invoices | Before the first invoice |
| Domain and mailbox decision (P1) | Credible outreach | Day 2 |
| DNS check run (P2) | Personalized outreach | Day 2 |
| Engagement letter reviewed by licensed counsel | Selling Offer 2 | Before the first Offer 2 proposal |
| E&O insurance quote | Selling Offer 2 | Before the first Offer 2 proposal |
| How invoices will be paid (Interac e-Transfer, Stripe, other) | Getting paid | Before the first invoice |
