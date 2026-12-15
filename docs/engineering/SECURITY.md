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
