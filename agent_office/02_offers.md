# Offers: two services, one digital product

Prepared 2026-11-30 by the Offer agent, checked by Compliance. Prices are in CAD. Add HST once ClearGlass registers for GST/HST, which is required after $30,000 of taxable sales over four consecutive calendar quarters ([CRA](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/when-register-charge)).

## How these were chosen

Rule: highest expected profit per hour at the lowest risk, given what can be proven today.

What can be proven today: nothing about SIR's past clients or credentials (UNKNOWN; no evidence on file). So each offer has to prove itself with its deliverable, not a title.

| Option | Decision | Reason |
|---|---|---|
| Email spoofing fix (DMARC/SPF/DKIM) | **Offer 1** | The problem is visible in public DNS before first contact, so outreach can carry a true, specific finding. The work is small and fixed. No credential handover and no intrusive testing. |
| Baseline security review against the Canadian government's SMB controls | **Offer 2** | A public, government-published standard to review against, so the work doesn't rest on the reviewer's title. Higher ticket. Natural next step after Offer 1. |
| DMARC playbook | **Digital product** | Built from Offer 1's delivery process, so most of the cost is already being spent. |
| AI automation builds | Deferred | Touches client systems and data, which means higher liability and a longer sale. Revisit after three paid engagements and testimonials. |
| Architecture consulting | Deferred | Buyers pay for verified seniority. Nothing on file proves it yet. |
| Free "assessment" alone | Rejected | TELUS offers small businesses an external cyber risk assessment at no charge and values it at $400 ([TELUS](https://www.telus.com/en/blog/business/external-cybersecurity-risk-assessment)). Charging for a report alone means competing with free. Charging to fix doesn't. |

## Market evidence

| Fact | Label | Source |
|---|---|---|
| 16% of Canadian businesses were affected by cyber security incidents in 2023, down from 18% in 2021 | VERIFIED | [Statistics Canada, The Daily, 2024-10-21](https://www150.statcan.gc.ca/n1/daily-quotidien/241021/dq241021a-eng.htm) |
| Among affected businesses, 50% were hit by scams and fraud and 31% by identity theft in 2023 | VERIFIED | Same release |
| The rate held at 16% in 2025 | VERIFIED (headline only) | [Statistics Canada, 2026-10-21](https://www150.statcan.gc.ca/n1/daily-quotidien/261021/dq261021b-eng.htm) |
| Outlook.com has required SPF, DKIM and DMARC (at least p=none) from domains sending more than 5,000 messages a day since 2025-05-05 | VERIFIED | [Microsoft](https://techcommunity.microsoft.com/blog/outlook/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730) |
| Gmail and Yahoo set similar rules for bulk senders from February 2024 | VERIFIED (via vendor summaries) | [Proofpoint](https://www.proofpoint.com/us/blog/email-and-cloud-threats/google-and-yahoo-set-new-email-authentication-requirements) |
| A Canadian SMB security firm lists a Microsoft 365 assessment at USD 3,500 and a cloud assessment at USD 4,500 | UNVERIFIED (third-party listing) | [Clutch profile](https://clutch.co/profile/protectyr-security) |
| The Canadian Centre for Cyber Security publishes baseline controls for organizations under about 500 staff, in 13 control categories | VERIFIED | [Cyber Centre](https://cyber.gc.ca/en/guidance/baseline-cyber-security-controls-small-and-medium-organizations) |
| CyberSecure Canada certification audits are done by bodies accredited by the Standards Council of Canada, against CAN/DGSI 104 | VERIFIED | [ISED](https://ised-isde.canada.ca/site/cybersecure-canada/en) |

**Honesty limit on the sender rules:** small offices sending fewer than 5,000 emails a day are not covered by them. Outreach must not say "you are required to". The selling point is narrower and true: without DMARC enforcement, receivers aren't told to reject mail that fakes your exact domain. DMARC doesn't stop look-alike domains, and the offer says so.

## Offer 1: Email Spoofing Lockdown

**Price:** $495 flat, one domain.

**Free entry step:** a 15-minute check of the prospect's public SPF and DMARC records with `tools/mail_auth.py`. The result goes out in plain English with no obligation.

**Scope:**
1. Find every service that sends mail as the domain (Microsoft 365 or Google Workspace, website forms, invoicing tools, newsletters).
2. Fix SPF so it's one valid record covering those senders.
3. Turn on DKIM signing in the mail platform.
4. Publish DMARC at p=none with aggregate reporting.
5. Review the reports weekly for 4 weeks.
6. Move to p=quarantine, then p=reject, only after every legitimate sender passes and the client approves each step in writing.
7. Deliver a one-page before-and-after report.

**Method:** the client's admin or IT provider makes each change on a screen-share from written steps. ClearGlass never holds passwords or admin rights.

**Out of scope:** look-alike domains, mailbox security, phishing training, incident response.

**Time and margin:** 5 hours estimated (ASSUMPTION), about $99 an hour. Direct cost $0. Report parsing uses our own tooling.

**Main delivery risk:** moving to reject too early blocks real mail, such as invoices sent by a tool nobody listed. The control is a staged rollout, reports reviewed before each step, and written client approval at each policy change.

## Offer 2: Cyber Baseline Review

**Price:** $1,450 flat, organizations up to 25 staff.

**Scope:**
1. Two 90-minute sessions: an interview, then a walkthrough of the admin consoles that the client drives (MFA, admin accounts, backups, patching, email, devices).
2. Review against the 13 control categories in the Cyber Centre's baseline.
3. A written report with the top 10 fixes ranked by risk reduction and cost.
4. A 30-minute check-in after 30 days.

**What it is not:** not a penetration test, not a vulnerability scan, not a certification. It can be used to prepare for a CyberSecure Canada audit, which only an accredited body can perform.

**Time and margin:** 12 to 14 hours (ASSUMPTION), $104 to $121 an hour.

**Before the first sale (blocking):** an engagement letter covering scope, no guarantee, limitation of liability, confidentiality and how client data is handled, reviewed by licensed counsel. Also an E&O insurance quote. COUNSEL REQUIRED.

## Digital product: "DMARC in 30 Days" playbook

**Price:** $29.

**Contents:**
- Step-by-step setup for Microsoft 365 and Google Workspace
- DNS record templates
- The checker script
- A 30-day rollout calendar
- A message template for asking vendors which servers send as your domain

**Platform:** Lemon Squeezy, reported at 5% plus $0.50 per sale with processing included, or Gumroad, reported at 10% plus $0.50 with conflicting reports on processing ([comparison](https://userjot.com/blog/stripe-polar-lemon-squeezy-gumroad-transaction-fees)). VERIFY on each platform's pricing page before listing. At Lemon Squeezy's reported rate, about $27.05 net per sale.

**Build time:** about 10 hours (ASSUMPTION). At $100 an hour that's 37 sales to cover the time.

**Honest expectation:** with no audience, month-one sales are expected near zero (ASSUMPTION). Its real job is credibility and a reason for people to leave an email address. Listing it needs SIR's approval.

## Path to the $4,000 a month target (ASSUMPTION)

| Item | Count per month | Revenue |
|---|---|---|
| Cyber Baseline Review | 2 | $2,900 |
| Email Spoofing Lockdown | 2 | $990 |
| Playbook | 4 | about $108 net |
| **Total** | | **about $3,998** |

**Hours:** 2 x 13 + 2 x 5 = 36 delivery hours, plus about 25 selling hours, for 61 a month. That fits in the default 20 hours a week (about 86 a month).

**The weak link is volume.** Rough funnel math for the first 50 leads, all ASSUMPTION until measured: if 10% accept the free check (5 firms) and 30% of those buy Offer 1, that's 1 or 2 sales, about $495 to $990. Reaching the target needs about 150 first touches a month or a referral partner. That's why AIM Insurance (which sells cyber cover) and the 17 CPA firms are also approached as referral partners, with no fee either way to keep clear of broker and accountant referral-fee rules.
