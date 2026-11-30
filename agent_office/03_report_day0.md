# Report: Day 0, 2026-11-30

From the Chief of Staff to SIR. Nothing was sent, bought, listed, signed or traded. No money moved.

## First-7-days tasks

| # | Task | Status | Where |
|---|---|---|---|
| 1 | Audit assets, skills, time, capital | Done on default answers. 7 blocking items need SIR | `01_audit_and_defaults.md` |
| 2 | 2 service offers + 1 digital product, priced | Done | `02_offers.md` |
| 3 | 50 qualified leads + outreach drafts | 50 leads with sources and drafts written. DMARC qualification is blocked (P2). Drafts await approval | `leads/` |
| 4 | Paper trading: written strategy + logging | Done. Engine, ledger, scan log, first scan run, 22 tests passing | `trading/` |
| 5 | KPI report + next steps | This file. Weekly sheet in `kpi_weekly.csv` | — |

## KPIs at baseline

| KPI | Value | Label |
|---|---|---|
| Revenue | $0 | VERIFIED (none recorded) |
| Costs | $0 | VERIFIED |
| Margin | n/a | — |
| Leads in pipeline | 50 (32 Tier A, 13 Tier B, 5 Tier C) | VERIFIED |
| Leads contacted | 0 | VERIFIED |
| Replies / calls / proposals / wins | 0 / 0 / 0 / 0 | VERIFIED |
| Leads with DMARC status known | 0 of 50 | VERIFIED (blocked) |
| Paper equity | 1,000.00 USD | VERIFIED |
| Paper trades | 0 open, 0 closed. Last scan: no signal on BTC or ETH | VERIFIED |
| Paper drawdown | 0% | VERIFIED |
| Gate verdict | NOT YET (day 0 of 30, 0 of 30 trades) | VERIFIED |

## Today's proposals (3 at most)

**P1: Set up a sending identity**
- **Action:** Register a short domain for ClearGlass and one mailbox on it. Publish SPF, turn on DKIM, and set DMARC to enforcement before the first email. Also register "ClearGlass" as a business name ($60).
- **Rationale:** A pitch about email spoofing sent from a personal address fails its own test. It also hurts deliverability.
- **Evidence and sources:** Microsoft, Google and Yahoo require SPF, DKIM and DMARC from high-volume senders ([Microsoft](https://techcommunity.microsoft.com/blog/outlook/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730)). Name registration fee: [ontario.ca](https://ontario.ca/page/cost-time-required-to-register-change-search-for-business-name-corporation-not-for-profit).
- **Cost:** Domain plus mailbox, estimated $20 to $90 for the first 90 days (ASSUMPTION; check registrar and mail-host prices). Name registration $60 (VERIFIED). Total within the $150 budget.
- **Max loss:** $150.
- **Expected return:** No direct revenue. It's what every other line here depends on.
- **Compliance check:** The CASL footer also needs a mailing address that stays valid for 60 days. The "Inc." suffix is not used until incorporation is confirmed.
- **Approve? Y/N**

**P2: Get real DMARC status for the 50 leads**
- **Action:** Choose one option:
  - (a) SIR runs `python3 agent_office/tools/mail_auth.py --leads agent_office/leads/leads.csv --write` on his own computer and commits the result.
  - (b) SIR approves adding `dns.google` to this cloud environment's allowed hosts so the office can run it here.
- **Rationale:** Turns 50 cold names into 50 specific, checkable findings. Only leads with a real gap get email 1B.
- **Evidence and sources:** The tool is tested. This environment's DNS answers "not found" for everything, which was VERIFIED when a lookup of `_dmarc.google.com` came back empty. The tool detects that and refuses to run.
- **Cost:** $0.
- **Max loss:** $0.
- **Expected return:** A higher reply rate than generic email (ASSUMPTION, to be measured).
- **Compliance check:** Reads public DNS records only, the same records every mail server reads. No scanning or probing.
- **Approve? Y/N (a or b)**

**P3: First outreach batch**
- **Action:** Contact 10 Tier A leads (5 accounting, 5 law, Burlington first). Use email 1B where every CASL condition is verified, otherwise the phone script. One message at a time, 10 at most.
- **Rationale:** The fastest test of whether anyone wants Offer 1.
- **Evidence and sources:** `leads/leads.csv` and `leads/outreach_drafts.md`.
- **Cost:** $0, about 3 hours.
- **Max loss:** $0 in cash. Reputational risk if done carelessly, controlled by the send checklist.
- **Expected return:** ASSUMPTION: 1 free-check acceptance and about 0.3 Lockdown sales, an expected value of about $150. Replaced by measured rates after the batch.
- **Compliance check:** The CASL checklist in `leads/README.md`. Needs P1 done and a mailing address.
- **Approve? Y/N**

## Next 6 days, if P1 to P3 are approved

| Day | Work | Owner |
|---|---|---|
| 1 (Dec 1) | SIR answers P1 to P3 and corrects any defaults. Office records the changes in the audit log | SIR, Chief of Staff |
| 2 | Domain and mailbox live. DMARC run on the 50 leads. Contact routes verified for the first 10 | Sales, Research |
| 3 | First 10 contacts. Paper scan | Sales, Trading Analyst |
| 4 | Draft the playbook outline (approval before listing). 10 more contacts | Offer, Sales |
| 5 | Day-5 follow-ups. Partner notes to AIM Insurance and 3 CPA firms | Sales |
| 6 | Engagement letter draft for counsel review. E&O quote request drafted | Compliance |
| 7 | Weekly report: KPI sheet, kill/keep/scale decision for each stream | Finance/Risk, Chief of Staff |

A paper scan runs every day, and trading never takes priority over the revenue work.

## Weekly kill / keep / scale rules

| Stream | Kill if | Scale if |
|---|---|---|
| A. Services | Fewer than 2 replies from the first 50 contacts. Then change the offer or sector before sending more | 2 or more paid engagements in 30 days |
| B. Digital product | Not built until Offer 1 has 2 deliveries | 10 or more sales in 30 days |
| C. Resale | Not started. Needs verified margin data first | — |
| D. Trading | Gate FAIL, or any rule breach | Never scaled before PASS plus SIR's written approval |
