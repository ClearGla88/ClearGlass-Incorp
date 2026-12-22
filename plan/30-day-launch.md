# 30-day launch plan

Daily quota from Day 8: **20 personalized emails** and **10 LinkedIn messages**. Every email is a reviewed draft with a real finding.

## Week 1: get ready to sell (no outreach yet)
- [ ] Day 1: Lawyer booked for the agreement, authorization form and COMPLIANCE.md. Postal address chosen for emails. Decide USD pricing vs. the existing CAD offers.
- [ ] Day 2: Repo set up, `.env` filled, tests pass, first real scan of clearglassinc.com, read every finding and confirm it by hand.
- [ ] Day 3: Stripe in test mode: three Payment Links with the `domain` field; run a test purchase end to end through `glue.py poll` and `authorize`.
- [ ] Day 4: Landing page live on your domain with real links, address and Calendly. Separate sending domain or mailbox set up and warming.
- [ ] Day 5: Pick one niche and three US cities. Run `leads.py` and hand-check the first 30 leads (right business, published email, finding still true).
- [ ] Day 6: Practice the call script twice. Fill the objections sheet with your own words.
- [ ] Day 7: Lawyer comments in. Stripe switched to live mode only after the legal drafts are final.

## Week 2: start outreach
- [ ] Days 8 to 12: 20 emails + 10 LinkedIn messages a day. Log every send.
- [ ] Day 10: Follow-up 1 to Day 8 sends.
- [ ] Day 12: Review: reply rate so far, which finding got replies. Drop what doesn't.
- [ ] Days 13 to 14: Rest or catch up on replies. No new sends.

## Week 3: tighten
- [ ] Days 15 to 19: 20 + 10 a day. Follow-up 2 to Week 2 sends.
- [ ] Every call: offer the Audit first unless they ask for ongoing help.
- [ ] Day 19: Second niche only if the first is under a 2% reply rate after 100 sends.
- [ ] Days 20 to 21: Deliver any Audits sold; ask each buyer for permission to use their feedback.

## Week 4: convert
- [ ] Days 22 to 26: 20 + 10 a day. Offer every Audit client Shield on their review call.
- [ ] Day 27: Run `glue.py monthly` on a test client to confirm the monthly flow.
- [ ] Day 28: Count results against the KPIs below.
- [ ] Days 29 to 30: Decide: keep, change niche, or change offer. Write down why.

## KPIs (track weekly)
| Metric | How to count | Starting target (ASSUMPTION, adjust after week 2) |
|---|---|---|
| Emails sent | drafts approved and sent | 100 per week |
| Reply rate | replies / emails sent | 3% or more |
| Calls booked | discovery calls on the calendar | 3 per week |
| Close rate | paid / calls held | 25% |
| Audits sold | Stripe one-time payments | 2 in 30 days |
| MRR | sum of active monthly plans | USD 2,000 = 4 retainers (goal); USD 4,000 = 8 (stretch) |

The targets are planning guesses, not results anyone has achieved with this offer. Replace them with your own numbers after the first 200 sends.
