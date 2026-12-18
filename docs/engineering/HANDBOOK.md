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

---

## Additions, 15 December 2026

Labels: VERIFIED (with source), ASSUMPTION, TO BE VERIFIED. Everything above this line is unchanged from the first version of this file.

### Verification and evidence per policy

All 12 policies are approved requirements [VERIFIED: Sir's decision record, 15 Dec 2026]. None is a verified implemented control yet [TO BE VERIFIED for each row]. A policy moves to Implemented only when its evidence artifact exists and SIR has reviewed it.

Owner model [ASSUMPTION, awaiting SIR's confirmation]: the gate owner role from the table above stays; SIR is accountable for every gate until a person is named for that role, as this file already states.

| Policy ID | Control | Gate owner (role) | Accountable until assigned | Verification method | Evidence artifact | Status |
| --- | --- | --- | --- | --- | --- | --- |
| CGE-ENG-001 | Architecture decision records | Technical lead | SIR | Check that each engagement folder has an ADR before the first commit | ADR file per decision in docs/engineering/DECISIONS.md or the client repo | Approved, not implemented |
| CGE-ENG-002 | Independent code review | Independent reviewer | SIR | Branch protection requires 1 approval; spot-check 5 merged PRs a month | Branch protection settings screenshot; PR review records | Approved, not implemented |
| CGE-ENG-003 | Automated testing | Technical lead | SIR | CI run shows tests passing and the gate marked required | CI run link; coverage report | Approved, not implemented (CI blocked by GitHub billing) |
| CGE-SEC-001 | Threat modelling | Security reviewer | SIR | STRIDE model reviewed at design sign-off | Threat model file in the repo, dated | Approved, not implemented |
| CGE-SEC-002 | SBOM and vulnerability scanning | Security reviewer | SIR | CI generates a CycloneDX or SPDX SBOM and a scan report per release | SBOM file and scan report attached to the release | Approved, not implemented |
| CGE-SEC-003 | Secrets and access management | System owner | SIR | Secret scanning on; monthly access review | Secret-scanning setting; signed monthly access review | Approved, not implemented |
| CGE-SEC-004 | Tenant isolation | Security reviewer | SIR | Automated test proves one tenant cannot read another tenant's data | Test file and passing CI run | Approved, not implemented |
| CGE-AI-001 | Bounded agent autonomy | System owner | SIR | Test shows actions with money, legal or safety effect stop for human approval | Policy config, test run and approval log sample | Approved, not implemented |
| CGE-OPS-001 | Incident response | Operations | SIR | Tabletop exercise once a quarter | Runbook file; tabletop notes with date | Approved, not implemented |
| CGE-FIN-001 | Financial authorisation | Founder | SIR | Every spend has SIR's written approval before it happens | Approval record per spend; monthly ledger reconciliation | Approved, not implemented |
| CGE-COM-001 | Public claims verification | Founder | SIR | Every public statement has an Approved row in CLAIMS-REGISTER.md | Claims register row with evidence link and SIR sign-off | Approved, not implemented |
| CGE-REL-001 | Human release authorisation | Founder | SIR | Production deploys need SIR's recorded approval | Protected environment setting; approval record per release | Approved, not implemented |

### Definition of done

- Acceptance criteria met; tests pass; quality gates green or exception signed; threat model updated; SBOM stored; no open critical or high findings; runbook updated. [ASSUMPTION: draft standard]
