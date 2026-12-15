# Engineering handbook

**Internal requirements, not evidence of implementation.** Applies to work proposed under the charter. Assignment of a role here does not grant access or authority.

## Delivery workflow
1. Intake: document owner, service boundaries, authorized assets, data classification, acceptance tests and exclusions.
2. Design: record alternatives, failure modes, tradeoffs, reviewers and rollback in an ADR. Threat-model data flows and trust boundaries before implementation.
3. Build: small branches and reviewable diffs; pin dependencies; write focused regression tests; keep credentials, customer records and production dumps out of code and logs.
4. Verify: CI, independent review, and scoped acceptance evidence tied to the exact commit or artifact. Record skipped or blocked checks explicitly; do not substitute narrative for results.
5. Release: confirm the change window, backup and rollback procedure, on-call contact and founder authorization. Stop if any required evidence or approval is missing.
6. Operate: set measurable health indicators, document incident escalation and review incidents without blame. Track corrective actions to verified closure.

| Policy | Required evidence | Gate owner |
| --- | --- | --- |
| CGE-ENG-001 Architecture decisions | ADR with alternatives, risks and rollback before implementation | Technical lead |
| CGE-ENG-002 Independent review | Non-author approval on exact change before merge | Independent reviewer |
| CGE-ENG-003 Automated testing | Required CI status and relevant logs | Technical lead |
| CGE-SEC-001 Threat modeling | Reviewed threats and mitigations before implementation | Security reviewer |
| CGE-SEC-002 Supply chain | Artifact-linked SBOM and dependency scan before release | Security reviewer |
| CGE-SEC-003 Secrets/access | Access review, least privilege and rotation plan | System owner |
| CGE-SEC-004 Tenant isolation | Negative cross-tenant access tests | Security reviewer |
| CGE-AI-001 Bounded autonomy | Deny-by-default tools, exact-payload approval and stop tests | System owner |
| CGE-OPS-001 Incident response | Runbook, contact owner and exercise evidence | Operations |
| CGE-FIN-001 Financial authorization | Written owner approval for commitments | Founder |
| CGE-COM-001 Claims verification | Source, reviewer and approval per claim | Founder |
| CGE-REL-001 Human release approval | Artifact digest, rollback and recorded release authorization | Founder |

Until assigned, operational ownership remains with the founder; independent review stays unfilled, not waived. See [Security](SECURITY.md).
