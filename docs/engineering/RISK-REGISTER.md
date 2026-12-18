# Risk register

Internal assessment as of charter adoption. Ratings and treatments are planning judgments. Review weekly; escalate unresolved high risks before the affected milestone.

| ID | Risk | Priority | Owner | Control and closure signal |
| --- | --- | --- | --- | --- |
| R01 | Division name, jurisdiction or contracting authority not settled | High | Founder/legal | Written legal position and approved contracting identity |
| R02 | Unauthorized release, publication or spending | High | Founder | Approval receipts reconciled against action logs; zero exceptions |
| R03 | Customer data spill or cross-tenant access | High | Security reviewer | Approved data map, negative isolation tests and evidence access review |
| R04 | Founder bottleneck or no independent reviewers | High | Founder | Named backup for reversible operations and verified non-author reviews; hold merges otherwise |
| R05 | Pricing and pilot demand untested | Medium | Founder | Written pricing decision and two paid-pilot target reviewed with actual receipts |
| R06 | Unsupported claims or excessive partner disclosure | High | Founder | All published claims match a current, approved evidence register entry |
| R07 | Scope creep or unclear acceptance | Medium | Delivery | Signed scope, exclusions, acceptance criteria and approved change records |
| R08 | Unverified software controls presented as deployed | High | Technical lead | Current evidence linked to exact revisions; unverified controls labeled as requirements |

---

## Additions, 15 December 2026

Labels: VERIFIED (with source), ASSUMPTION, TO BE VERIFIED. Everything above this line is unchanged from the first version of this file.

The detailed register below adds triggers. It overlaps R04 (founder bottleneck), R05 (pricing and demand), R06 (unsupported claims), R07 (scope creep) and R01 (jurisdiction); the R-numbered rows above stay as the summary.

All likelihood and impact ratings are ASSUMPTION, reviewed weekly. Owner for every risk: SIR.

| # | Risk | Likelihood | Impact | Mitigation | Trigger (act when this happens) |
| --- | --- | --- | --- | --- | --- |
| 1 | Founder dependency: SIR is the only person who sells, delivers and approves | High | High | Cap at 2 engagements at once; written runbooks and templates; contractor bench ready if SIR approves | SIR spends over 50 hours in a week, or a deliverable slips by 3 or more days |
| 2 | Legal review delayed, so no contract can be signed | Medium | High | Choose a lawyer this week; send contract templates by 4 Jan 2027; no work without a signed SOW | No lawyer engaged by 8 Jan 2027, or no written review by 29 Jan 2027 |
| 3 | No paying pilot within 90 days | High | High | Warm network first; 40 researched accounts; pilot price for case study permission; weekly pipeline review | Fewer than 4 discovery calls by 12 Feb 2027 |
| 4 | Credibility gap: no public delivery track record; C++, Swift and Node.js skills not yet evidenced | High | High | Claims register before any publication; sample code once approved; client-approved case studies | Any draft page or pitch contains a claim without an Approved register row |
| 5 | CI cannot run because of the GitHub billing block, so quality gates are unproven | High (current) | Medium | Fix billing or spending limit; re-run CI on PR 10 | Any CI job reports it was not started for billing reasons |
| 6 | No professional liability or cyber insurance | Medium | High | Get quotes now; buy before the first pilot, with SIR's spending approval | First SOW ready to sign and no policy in force |
| 7 | Client data mishandled during an assessment | Low | High | Read-only access; client-controlled environments; encrypted storage; delete or return data at close | Any client data found outside the approved location |
| 8 | Pricing wrong, or scope creep on fixed-price work | Medium | Medium | Hours-based model in COMMERCIAL.md; system cap; written change orders | A Focused assessment passes 36 hours (20% over estimate) |
| 9 | Location unclear (Burlington or New York City): tax, contracts, currency, US work status | Medium | Medium | SIR decides this week; lawyer and accountant confirm before any US contract | A US prospect asks for a contract or W-9 before the decision |
| 10 | Governed AI work takes a harmful action or leaks client data to a model provider | Medium | High | Human approval for consequential actions (CGE-AI-001); no-training data agreements; full logging | Any AI action with money, legal or safety effect runs without a logged approval |
