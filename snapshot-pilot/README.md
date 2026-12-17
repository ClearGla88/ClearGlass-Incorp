# Snapshot pilot: one offer, three paying clients

Status: DRAFT, prepared 2026-12-17. Nothing has been sent, posted, published or charged. No owner decision below is recorded as made.

This folder turns the Phase III directive of 2026-12-17 into the assets its seven-day plan calls for. It reuses what already exists instead of adding another offer.

| File | Use it for |
|---|---|
| `01_CLIENT_TERMS_AND_INTAKE.md` | What a pilot client reads, signs and fills in before the call |
| `02_REPORT_TEMPLATE.md` | The five-page report, with evidence labels and a QA check |
| `03_LAUNCH_COPY.md` | Mission, LinkedIn and X profiles, three posts, three warm messages |

## What the repositories and the live site showed on 2026-12-17

| Finding | Evidence |
|---|---|
| A CAD 249 "Security Quick-Audit" is already on sale, with a working Stripe Payment Link and its own offer page. No capacity limit is published | Live `pricing.html` (5 Stripe links), `store.html` (4) and `offers/security-quick-audit.html`, fetched 2026-12-17 |
| That live offer page promises a report within 3 business days, a Microsoft 365 / Entra ID review using read-only access to the client's tenant, the top 10 findings, an optional 15-minute walkthrough, and the Hardening Sprint (from CAD 2,500) as the upgrade. Its methodology and sample-report pages return 404 | Live `offers/security-quick-audit.html` and its two companion pages, fetched 2026-12-17 |
| A second "Snapshot" already exists: the AI and Cyber Risk Snapshot, CAD 3,500, 10 business days | `CLEARGLASS_SALES_KICKOFF_KIT.md` (2026-11-08, ready for review, nothing sent) |
| The live store sells five priced offers, from the CAD 249 audit to a CAD 1,499 Critical Minerals Compliance Strategy | Live `store.html`, fetched 2026-12-17 |
| A digital product went live today: the Holiday Heist Defense Kit, CAD 24 on Gumroad, with eight more titles listed as in development | `holiday-heist/index.html`, commit of 2026-12-17 |
| A smart-glass maintenance and retrofit plan is still pending. Its decision deadline was 2026-12-06 | `clearglass-agent-office/plans/revenue/clearglassinc-plan-first.json` |
| ClearGlass is recorded as an unincorporated sole proprietor (marked as an assumption), with a rule not to use "Inc." in outreach until an incorporation number is supplied | `agent_office/01_audit_and_defaults.md`, rows 1 and 1a |
| "ClearGlass Inc" appears 33 times across the live homepage, pricing and store pages | Live pages, fetched 2026-12-17 |
| "See Through Everything." is the tagline in the homepage source and the content standard. The live homepage is an older build and does not show it | `website/site_config.py`; `BURLINGTON_CONTENT_CALENDAR_30DAYS.md`; live homepage, fetched 2026-12-17 |
| Mail sent to @clearglassinc.com is delivered | Security Drift run of 2026-12-15, job "Inbound mail DNS": success |
| Mail cannot be sent from @clearglassinc.com until Phase 2 (Microsoft 365) | `CLEARGLASSINC_EMAIL_SETUP.md` section 0, in ClearGlass-Inc. |
| The live homepage and pricing page list a personal inbox as the contact address | Live pages, fetched 2026-12-17 |
| One live page is broken: `/data-fabric.html` returns 404. The certificate is valid until 2027-02-08 | Security Drift run of 2026-12-15, job "Live site health" |

## Decisions for the owner

| ID | Decision | Recommendation | Needed before |
|---|---|---|---|
| D1 | One entry offer | Turn the live CAD 249 Security Quick-Audit into the 48-Hour Risk & Transparency Snapshot, at the same price and through the same Stripe link. Details below the table | Post 3, Tue Dec 22 |
| D2 | Legal form | Confirm whether ClearGlass is incorporated. If it is not: use no "Inc." in anything new (this pack already complies), register "ClearGlass" as a business name before taking pilot money (row 1b of the audit file records the fee), and have the live site's "ClearGlass Inc" wording reviewed. If it is: put the exact corporate name on terms and invoices. LEGAL VERIFICATION REQUIRED | The first payment |
| D3 | Tagline | Keep "CLEARGLASS: See Through Everything." Do not adopt "Transparency Is Infrastructure." or "See clearly. Operate securely." Your own plan says to use the same slogan everywhere | Today |
| D4 | Mission, locked 2026-12-17 to 2027-02-15 (60 days) | The sentence in `03_LAUNCH_COPY.md`, section 1 | Today |
| D5 | Stop list | Park, don't delete: the eight unbuilt Gumroad titles, the smart-glass retrofit plan, and the Critical Minerals offer (take it off the store). Leave the CAD 24 Holiday Heist kit live and record its sales count on Jan 4 | This week |
| D6 | Pilot terms | Delete working notes 90 days after delivery. Give a full refund on request if the report is late. Confirm HST status. Get a lawyer to review the liability clause before any price above the pilot | The first pilot call |
| D7 | Business contact address | From an outside account, send a test message to contact@ and desmond@clearglassinc.com. If both arrive, use one of them on profiles, terms and the site in place of the personal inbox. Replies still go out from the personal inbox until Phase 2 | Post 3 |

**D1 in detail.** The Snapshot and the live Quick-Audit differ in three promises:

| | Live Quick-Audit page | Snapshot (this folder) |
|---|---|---|
| Report | Within 3 business days | Within 48 hours of the call, weekends excluded |
| Microsoft 365 review | Read-only access to the client's tenant | Screen share; the client stays in control and no access is granted |
| Walkthrough | Optional, 15 minutes | 30 minutes |

Screen shares keep you from holding access to a client's tenant during the pilot. If you merge the offers, change the live offer page to match the Snapshot, and rename the Stripe product. The live homepage is not the one generated from `website/site_config.py`, and "Repository status" in the top-level README records that on 2026-11-21 the live site was not being built from this tree. Make the edit wherever the site is actually published from. Keep the follow-on the live page already names, the Hardening Sprint. Park the CAD 3,500 kit offer, and rename it if you revive it, so that only one offer is called a Snapshot. Until the live page changes, close pilots by direct message, not with a site link.

## Seven days: Thu Dec 17 to Wed Dec 23

Every item in the directive's week is preparation. Its first contact with a person is "qualify three warm prospects" on Dec 23, the day before the holiday break. This pack finishes the preparation today, so the week can go to sending.

| Date | Do | Done when |
|---|---|---|
| Thu Dec 17 | Decide D2, D3 and D4. Paste the LinkedIn and X profile copy | Both profiles show the new copy |
| Fri Dec 18 | Publish Post 1. Send the warm messages to three people | Three messages sent |
| Mon Dec 21 | Publish Post 2. Answer every comment and message the same day | No unanswered replies |
| Tue Dec 22 | Decide D1 and D7, then publish Post 3 | Post 3 is live |
| Wed Dec 23 | For each yes: send the pilot terms, the authorization, the intake form and the payment method, and book the call between Jan 4 and Jan 15 | Calls booked; each payment recorded with a provider reference |
| Dec 24 to Jan 3 | No new outreach. Answer replies only | |
| Mon Jan 4 | One follow-up to anyone who did not reply, then stop. Record the Holiday Heist sales count. First pilot call | |

## The revenue targets, computed

The directive sets CAD 10,000 a month. Hours per Snapshot are unknown until the pilots are logged, so 6, 8 and 10 hours below are test values, not estimates.

| Price (CAD) | Sales needed for 10,000 a month | Delivery hours at 6 / 8 / 10 h each |
|---|---|---|
| 249 | 41 | 246 / 328 / 410 |
| 497 | 21 | 126 / 168 / 210 |
| 997 | 11 | 66 / 88 / 110 |
| 2,500 (Hardening Sprint, the live follow-on) | 4 | not comparable; each sprint runs 1 to 2 weeks |

At CAD 497, the target takes 21 Snapshots a month before an hour of selling. The Snapshot can open doors and pay for itself. The CAD 10,000 has to come from follow-on work, and whether one person can deliver that volume is unknown until hours are logged.

Month-one target: three paid pilots, three written feedback notes, logged hours, and one follow-on conversation.

At the pilot price, a 6-hour Snapshot earns CAD 41.50 an hour and a 10-hour Snapshot CAD 24.90. Set the standard price after pilot 3, from the logged hours.

## Gates

- Standard price: decided after pilot 3, from logged hours.
- Any new digital product: only after five delivered Snapshots with written feedback. The directive's own gate is 5 to 10.
- Mission and tagline: unchanged until 2027-02-15.

## Pilot log

Keep client names and contact details out of this repository. Use pilot IDs here and keep names elsewhere.

| Pilot | Paid (provider, reference) | Intake complete | Call | Report sent | Hours: intake / checks / call / writing / QA / walkthrough | Feedback received | Testimonial permission | Follow-on asked |
|---|---|---|---|---|---|---|---|---|
| P1 | | | | | | | | |
| P2 | | | | | | | | |
| P3 | | | | | | | | |

Money counts as received only when a provider record exists: a Stripe receipt, an e-Transfer reference or a paid invoice.

## Sources

Rules and figures used in this folder:

- Canadian Anti-Fraud Centre, [Fraud Trends: First 6 Months of 2026](https://antifraudcentre-centreantifraude.ca/features-vedette/2026/08/fraud-trends-tendances-matiere-fraude-eng.htm) (modified 2026-08-25) and [Top 10 frauds in 2025](https://antifraudcentre-centreantifraude.ca/features-vedette/2026/02/top-fraud-2025-fraudes-plus-courantes-eng.htm) (modified 2026-02-25)
- The Canadian Press, [Fewer break-ins, more con jobs](https://www.bnnbloomberg.ca/business/2026/12/03/fewer-break-ins-more-con-jobs-new-wave-of-cybercrime-dupes-small-businesses/), 2026-12-03
- Government of Ontario, Your guide to the Employment Standards Act: [Written policy on electronic monitoring of employees](https://www.ontario.ca/document/your-guide-employment-standards-act-0/written-policy-electronic-monitoring-employees) and [Requirements related to publicly advertised job postings](https://www.ontario.ca/document/your-guide-employment-standards-act-0/requirements-related-publicly-advertised-job); [Employment Standards Act, 2000](https://www.ontario.ca/laws/statute/00e41), ss. 8.4(1) and 41.1.1; [O. Reg. 476/24](https://www.ontario.ca/laws/regulation/r24476)
- [Breach of Security Safeguards Regulations, SOR/2018-64](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2018-64/page-1.html), s. 6; Office of the Privacy Commissioner, [Keeping records](https://priv.gc.ca/en/privacy-topics/business-privacy/breaches-and-safeguards/privacy-breaches-at-your-business/breach_101/breach_records)
- [PIPEDA](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html), Schedule 1, principle 4.1.3
- Canadian Centre for Cyber Security, [Introduction to the baseline controls](https://www.cyber.gc.ca/en/guidance/introduction-baseline-controls)
- NIST, [Cybersecurity Framework 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) (CSWP 29)
- [Electronic Commerce Protection Regulations, SOR/2013-221](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2013-221/section-2.html), s. 2 (CASL personal relationship)
- [Business Names Act](https://www.ontario.ca/laws/statute/90b17), s. 2; [O. Reg. 399/21](https://www.ontario.ca/laws/regulation/r21399), s. 7
- Character limits: X, [How to customize your profile](https://help.x.com/en/managing-your-account/how-to-customize-your-profile) (bio, 160) and [Counting characters](https://docs.x.com/fundamentals/counting-characters) (post, 280); LinkedIn, [Talent Blog](https://www.linkedin.com/business/talent/blog/product-tips/linkedin-profile-summaries-that-we-love-and-how-to-boost-your-own) (About, 2,600). The 220-character headline limit comes from third-party guides; LinkedIn's Help Center page was not found
