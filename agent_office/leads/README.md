# Lead list: criteria, sources and send rules

The list is kept outside this repository. To use the commands below, put your own copy at `agent_office/leads/leads.csv`; git ignores it.

`leads.csv` holds 50 businesses in Halton Region, Ontario. It was built 2026-11-30 by the Research agent from web search results that point to each business's own website. Directory sites (Yelp, YellowPages, LinkedIn, lawyer and CPA directories) were excluded.

## Qualification criteria

| Criterion | Rule | Status in the file |
|---|---|---|
| Location | Office in Burlington, Oakville, Milton or Halton Hills | Met for 49. L003's office city is unconfirmed (marked "verify") |
| Sector | Handles client money or sensitive personal data: law, accounting, mortgage, insurance, property management, dental | Met for all 50 |
| Own domain | Business runs its own website domain, so it probably sends mail from it | Met for all 50 |
| Email-authentication gap | Domain has no DMARC, or DMARC at p=none | **UNKNOWN for all 50.** DNS lookups are blocked in the office's cloud environment. See proposal P2 |
| Size (25 staff or fewer for Offer 2) | Not visible from public pages | UNKNOWN; ask on the first call |

## Tiers

| Tier | Count | Who | Why this order |
|---|---|---|---|
| A | 32 | Law (15) and accounting (17) | Move client money and identity documents by email. Decision-maker is usually a partner who is also the buyer |
| B | 13 | Mortgage (5), insurance (4), property management (4) | Same risk, but the brokerage or head office often controls IT |
| C | 5 | Dental | Patient data, but IT is often run by a dental software vendor and owners are hard to reach |

L038, AIM Insurance, is marked PARTNER. It sells cyber liability insurance, so it's approached for referrals, not as a buyer.

## Columns

`lead_id, tier, role, sector, business, city, domain, source_url, public_evidence, phone_per_source, dmarc_status, spf_status, checked_at, dmarc_finding, contact_route, casl_basis, stage, last_touch, next_action`

- `public_evidence` and `phone_per_source` come from search summaries of each firm's own site. Confirm before use.
- `stage` values: Not contacted, Contacted, Replied, Check sent, Call booked, Proposal sent, Won, Lost, Do not contact.

## Refreshing DMARC status

```bash
python3 agent_office/tools/mail_auth.py --leads agent_office/leads/leads.csv --write
```

Run it on a computer with normal DNS. It first looks up a control record (`_dmarc.google.com`, which is known to be p=reject). If that lookup comes back wrong, it stops and writes nothing. In this cloud environment it stops, because the DNS here answers "not found" for every name.

## Email send rules (CASL), checked for every message

CASL allows email without express consent under "conspicuous publication" only when all three conditions hold. The address was published by the business or at its direction. The publication has no statement refusing unsolicited messages. The message is relevant to the recipient's business role. The sender carries the burden of proof. Addresses harvested from third-party directories don't qualify ([CRTC guidance](https://crtc.gc.ca/eng/com500/guide.htm); [Federal Court of Appeal in CompuFinder, per Torys](https://www.torys.com/insights/publications/2020/06/fca-confirms-casl-is-constitutional-but-limits-business-communications-exemption)).

Before each send:

1. The address is on the firm's own website. Save the URL, the date and a screenshot in the lead's notes.
2. That page has no "no unsolicited email" notice.
3. The message is about the firm's own email domain, which is relevant to a general office or managing partner address.
4. The footer has: sender name, business name, a mailing address valid for at least 60 days, and a phone number or email ([ISED](https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en/node/7)).
5. The unsubscribe line works. Honour any request within 10 business days, and add the lead to Do not contact.
6. One message, written to one firm. No bulk tools. At most 10 a day at first.
7. `stage` and `last_touch` are updated in `leads.csv`.
8. SIR has approved this exact batch in writing.

If any item fails, use the phone or a visit instead of email. CASL covers electronic messages, not voice calls. Whether B2B calls are exempt from the CRTC's telemarketing rules: LEGAL VERIFICATION REQUIRED before calling at volume.
