# [Organization]: Risk & Transparency Snapshot

Prepared for: [organization]
Prepared by: [provider legal name]
Call date: [YYYY-MM-DD]   Report date: [YYYY-MM-DD]   Version: 1.0

Evidence labels used throughout:
VERIFIED: observed by us; the date and method are given.
CLIENT-REPORTED: from you; not independently checked.
NOT ASSESSED: outside this Snapshot, or no information.

---

## Page 1. Executive risk summary

**In short:** [Three sentences at most: what is most likely to hurt this business in the next 12 months, and the single most useful thing to do about it.]

**Risk count:** [n] critical, [n] high, [n] medium, [n] low. Scoring is on page 4.

**Top three risks**

| # | Risk, in plain language | What it would cost you | Evidence |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

**Do this week:** [one action, one named owner]

**What you can tell your team, clients or insurer:** [Two or three sentences the owner can say out loud: what was checked, what was found, what is being fixed and by when.]

---

## Page 2. Security basics

Checked against the 13 baseline controls that the Canadian Centre for Cyber Security publishes for organizations with fewer than 500 employees.

Status: In place / Partial / Not in place / Unknown

| # | Baseline control | Status | Evidence | Note |
|---|---|---|---|---|
| 1 | Incident response plan | | | |
| 2 | Automatic patching of operating systems and applications | | | |
| 3 | Security software enabled | | | |
| 4 | Securely configured devices | | | |
| 5 | Strong user authentication | | | |
| 6 | Employee awareness training | | | |
| 7 | Backed-up and encrypted data | | | |
| 8 | Secure mobile devices | | | |
| 9 | Basic perimeter defences | | | |
| 10 | Secure cloud and outsourced IT services | | | |
| 11 | Secure websites | | | |
| 12 | Access control and authorization | | | |
| 13 | Secure portable media | | | |

**Public checks.** VERIFIED. Run on [date]; authorized in writing on [date].

| Check | Result | Method |
|---|---|---|
| Mail delivery (MX) | | DNS lookup; records quoted |
| SPF | | DNS TXT lookup; record quoted |
| DMARC | Policy: none / quarantine / reject / missing | DNS TXT lookup of `_dmarc` |
| DKIM | Pass / fail / not checked | Headers of a test message the client sent us |
| Website certificate | Valid until [date] | TLS connection |
| HTTP to HTTPS redirect | | Request to the `http://` address |

**NIST Cybersecurity Framework 2.0 view** (one line each)

| Function | Where you stand |
|---|---|
| Govern | |
| Identify | |
| Protect | |
| Detect | |
| Respond | |
| Recover | |

---

## Page 3. AI governance and data exposure

| AI tool | Who uses it | Account (personal free or business) | Information that goes in | Risk | Evidence |
|---|---|---|---|---|---|
| | | | | | |

**Rules in place:** [Is there a written rule on what information may go into AI tools? Who approved the tools in use?]

**Vendor terms to check:** for each tool that receives client or employee information, record whether the account's current terms let the vendor use inputs to train its models, and how long inputs are kept. Write down the date you checked.

**Points to confirm with counsel** (not legal advice):

- AI in hiring: since January 1, 2026, an Ontario employer with 25 or more employees on the day a job is publicly advertised must say in the posting if AI is used to screen, assess or select applicants. Applies here: [yes / no / not sure]
- Personal information sent to an AI vendor has been transferred to a third party for processing. Under PIPEDA, the organization remains responsible for it and must use contractual or other means to protect it to a comparable level (Schedule 1, principle 4.1.3).

---

## Page 4. Risk heat map and control gaps

**Likelihood over the next 12 months:** 1 rare, 2 unlikely, 3 possible, 4 likely, 5 almost certain.

**Impact:** 1 minor (hours of disruption, no data lost); 2 moderate (about a day of disruption); 3 significant (several days, or limited exposure of client data); 4 major (a week or more, or a breach you would have to report); 5 severe (threatens the business). Agree the dollar range for each level with the client on the call.

**Score** = likelihood x impact. 1 to 4 low; 5 to 9 medium; 10 to 16 high; 20 to 25 critical.

| Likelihood \ Impact | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 5 | | | | | |
| 4 | | | | | |
| 3 | | | | | |
| 2 | | | | | |
| 1 | | | | | |

Place risk IDs (R1, R2 and so on) in the cells.

| ID | Risk | Control gap (page 2, #) | L | I | Score | Level | Owner | Evidence |
|---|---|---|---|---|---|---|---|---|
| R1 | | | | | | | | |
| R2 | | | | | | | | |

---

## Page 5. Prioritized 30/60/90-day plan

| When | Action | Owner | Effort (hours) | Cost (none / under 500 / over 500) | Closes |
|---|---|---|---|---|---|
| Days 1 to 30 | | | | | R |
| Days 31 to 60 | | | | | R |
| Days 61 to 90 | | | | | R |

**Obligations to confirm with counsel** (include only those that may apply; not legal advice):

- 25 or more employees in Ontario on January 1: a written electronic monitoring policy must be in place before March 1, and each employee gets a copy within 30 days. Part-time and casual staff count, and all Ontario locations are added together.
- Privacy breaches under PIPEDA: keep a record of every breach of security safeguards involving personal information for 24 months, including breaches that do not have to be reported. The Privacy Commissioner can ask to see it.

**Scope and limits**

- Sources: intake form ([date]), call ([date]), screen share ([yes/no]), public checks ([date]).
- Not done: scanning, penetration testing, phishing tests, log review, or configuration review of systems we were not shown.
- This report is a point-in-time view based on the evidence labelled above. It is not a certification, an audit opinion or legal advice.

**Next step, if you want help with the plan:** [one sentence, optional]

---

## Internal: QA before sending (delete this section)

- [ ] Every finding has an evidence label, and every VERIFIED item has a date and a method.
- [ ] No client-reported statement is written as if we checked it.
- [ ] Every score follows the scale, and the heat map matches the register.
- [ ] The top three risks on page 1 are the three highest scores on page 4.
- [ ] Every 30-day action has a named owner.
- [ ] No passwords, customer records, or personal details beyond business contacts.
- [ ] The organization's name, dates and domains are spelled exactly.
- [ ] Hours for this pilot are logged in `README.md`.

Sources for the rules on pages 2 to 5: `README.md`, section "Sources".
