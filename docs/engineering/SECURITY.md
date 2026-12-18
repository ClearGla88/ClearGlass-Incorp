# Security and release controls

**Control requirements only; implementation and effectiveness must be verified.**

- Threat-model trust boundaries and agree scope before handling a client system. Default to read-only, synthetic samples and isolated environments. Never access a tenant or endpoint outside the owner's authorization.
- Use least privilege, short-lived credentials, protected secrets storage and separate development, test and production accounts. Minimize and classify data; agree retention, deletion and access logging before intake.
- Prove tenant isolation by negative tests. Redact evidence and keep sensitive records outside broad Slack channels and source control.
- Treat web, mail and documents as untrusted input. Disable tools by default. Validate tool arguments and results, require a human decision for consequential effects, and test rejection, replay prevention and emergency stop.
- Keep pinned dependencies, an artifact-specific SBOM and scan results. Separate documented exceptions from accepted risks; name the owner, expiry and compensating control.
- Preserve hashes and access records for evidence. A hash establishes integrity relative to the captured artifact, not truth or origin by itself.

## Release and incident checks
Release evidence: exact artifact/commit, CI and security results, independent review, restore/rollback test, monitoring owner and explicit founder approval. Any missing item is HOLD. No manual bypass.

For a suspected incident: stop affected work, notify the incident owner privately, preserve redacted evidence, contain only within authority, and record impact and recovery. Counsel determines legal notifications. Escalate unauthorized data access or spending immediately; do not make unsupported external statements.

---

## Additions, 15 December 2026

Labels: VERIFIED (with source), ASSUMPTION, TO BE VERIFIED. Everything above this line is unchanged from the first version of this file.

Status: requirements only. No control below is implemented or tested yet. [TO BE VERIFIED]

### Frameworks referenced
| Framework | Version | Label |
| --- | --- | --- |
| NIST SP 800-218 SSDF | v1.1 final; v1.2 draft released 17 Dec 2025 | VERIFIED (csrc.nist.gov SSDF v1.2 draft news) |
| OWASP ASVS | 5.0.0, published 30 May 2025 | VERIFIED (asvs.owasp.org) |
| SLSA | v1.2, Build and Source tracks | VERIFIED (slsa.dev/spec/v1.2) |
| CycloneDX | 1.7, released 21 Oct 2025 | VERIFIED (cyclonedx.org) |
| NIST SP 800-61 | Rev. 3, final April 2025 | VERIFIED (csrc.nist.gov) |
| OWASP Top 10 for LLM Applications | 2025 edition | VERIFIED (genai.owasp.org) |

### Release gates (block release until met)
| Gate | Threshold | Label |
| --- | --- | --- |
| Tests | All pass; 80% line coverage on changed code | ASSUMPTION |
| SAST | No new high or critical finding | ASSUMPTION |
| Dependency scan | No known critical or high CVE without a signed exception | ASSUMPTION |
| Secrets scan | Zero secrets | ASSUMPTION |
| SBOM | Generated and stored per release | ASSUMPTION |
| Signing | Release artifacts signed; SLSA Build Level 2 target | ASSUMPTION |
| Human approval | SIR approves every production release (CGE-REL-001) | VERIFIED (approved policy) |

### Fix deadlines
Critical 7 days, high 30 days, medium 90 days. [ASSUMPTION]

### Incident response
- Severity levels SEV1 to SEV3; first response 1 hour, 4 hours, 1 business day. [ASSUMPTION]
- Preserve evidence; never delete or alter records. [VERIFIED: Sir's governance rules]
- No contact with regulators, police, insurers or affected people without SIR's approval and the client's agreement. [VERIFIED: Sir's rules]
- PIPEDA breach reporting duties apply where there is a real risk of significant harm. [TO BE VERIFIED: legal review]

### Known gap
CI jobs in this repository did not start on 15 Dec 2026 because of a GitHub billing block. [VERIFIED: PR 10 check-run annotation]
