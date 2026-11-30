# "Work with ClearGlass" page: spec and copy

## Spec

| Item | Requirement |
|---|---|
| URL | `https://www.clearglassinc.com/work-with-clearglass` (one canonical URL; every README and article links here) |
| Reader | A CISO, CTO, head of engineering or legal/risk lead who has just read a flagship README or article and wants to know whether ClearGlass can do the same work for them |
| Job of the page | Turn "this code is credible" into a booked discovery call, without overstating anything the code does not show |
| Sections, in order | 1. One-line promise. 2. The three engagements, each tied to one public repository. 3. How we work (authorization, least access, data handling, verified/not-verified in every deliverable). 4. Proof: repository links, then case studies only once a client has approved one. 5. One call to action |
| Call to action | One primary button: book a 30-minute discovery call. One secondary: email. No forms longer than name, company, email, team size and "what system is this about" |
| Tracking | Booking link carries `utm_source` and `utm_campaign`; each repository README uses `utm_source=github&utm_campaign=<repo-name>`. Add a required "How did you find us?" field to the booking form |
| Structured data | `discoverability/schema-org.html` in the page head |
| Must not | Name a client, show a logo, quote a client or publish a result without written approval. Use "enterprise-grade", "military-grade", "audited" or "certified" without a document that proves it. Use countdown timers or invented scarcity |
| Done when | The page is live; every link resolves; schema.org validator passes; a test booking arrives with its UTM values recorded; each flagship README links here |

## Copy

### Security and automation you can verify

ClearGlass builds and reviews security systems for teams that need evidence, not slides. Our open-source tools are public, tested, and documented with their limits. Our engagements follow the same rule: every finding has a source, every recommendation has a reason, and nothing changes in your environment without your approval.

### Engagements

**Security architecture review**
For teams shipping automated or agentic systems. We map trust boundaries, approval points and audit evidence, and return a prioritized findings report with the exact control for each finding. Built on the threat-model discipline in [ClearShield](https://github.com/[INPUT NEEDED: GitHub owner]/clearshield).
Length: [INPUT NEEDED: typical weeks]. Fee: [INPUT NEEDED: fixed fee or "on request"].

**Governed AI and security automation**
We automate one workflow end to end with human approval gates, hash-chained records and an emergency stop, using the patterns in [ClearGlass Active Defense](https://github.com/[INPUT NEEDED: GitHub owner]/clearglass-active-defense).
Length: [INPUT NEEDED: typical weeks]. Fee: [INPUT NEEDED: fixed fee or "on request"].

**AI agent and plugin supply-chain review**
We inventory the agents, plugins and integrations your teams use, rank them by provenance and reach, and give you an approval policy. Built on [ClearGlass Plugin Watch](https://github.com/[INPUT NEEDED: GitHub owner]/clearglass-plugin-watch).
Length: [INPUT NEEDED: typical weeks]. Fee: [INPUT NEEDED: fixed fee or "on request"].

[INPUT NEEDED: confirm these three offers match what you will sell this quarter; delete any you will not deliver.]

### How we work

- Written scope and authorization before any work starts.
- Least access: read-only first; write access only for agreed changes.
- Your data stays in your environment unless the contract says otherwise.
- Every deliverable says what was verified and what was not.

### Proof

- Open-source code: [github.com/[INPUT NEEDED: GitHub owner]](https://github.com/[INPUT NEEDED: GitHub owner])
- Case studies: [INPUT NEEDED: add only after a client approves the text in writing]

### Start

Book a 30-minute discovery call: [INPUT NEEDED: booking link]
Or email [INPUT NEEDED: business email you monitor] with your team size, the system in question and your timeline.

CLEARGLASS: See Through Everything.
