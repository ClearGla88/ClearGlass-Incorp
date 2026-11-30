# Security policy

## Reporting a vulnerability

Report privately. Do not open a public issue, discussion or pull request for a suspected vulnerability, exposed secret or exploit detail.

1. **Preferred:** GitHub private vulnerability reporting for this repository: the "Report a vulnerability" button under the Security tab, or https://github.com/[INPUT NEEDED: GitHub owner]/<REPO>/security/advisories/new
2. **If that is unavailable:** email security@clearglassinc.com with the subject `[SECURITY] <REPO>`. [INPUT NEEDED: confirm this mailbox receives mail and is monitored]

Include what you can:

- the affected version, commit or file;
- steps to reproduce;
- the impact you expect and the conditions it needs;
- a proof of concept, if you can share one safely and lawfully.

## What to expect

| Step | Target |
|---|---|
| Acknowledgement | within 3 business days |
| Initial assessment and severity (CVSS v4.0) | within 10 business days |
| Status updates | at least every 10 business days until closed |
| Fix and advisory | coordinated with you; a GitHub Security Advisory with a CVE where one applies |

These are targets for a small team, not guarantees. [INPUT NEEDED: confirm these targets; do not promise faster than you can answer.]

## Supported versions

| Version | Supported |
|---|---|
| Latest release | Yes |
| `main` | Best effort |
| Older releases | No |

## Scope

In scope: the code in this repository and the release artifacts published from it.

Out of scope: clearglassinc.com and other ClearGlass services (report those to the email above, separately), third-party dependencies (report upstream; tell us if our use makes it exploitable), and findings that need a compromised host or stolen key that this project's threat model already lists as out of reach.

## Good-faith research

[INPUT NEEDED: counsel review of this section before publishing.] We will not pursue action against research that stays within this policy: it tests only your own installation, avoids privacy violations, data destruction and service disruption, does not use social engineering or physical access, and gives us reasonable time to fix before disclosure.

## Credit

With your permission, we credit reporters in the advisory and in `CHANGELOG.md`.
