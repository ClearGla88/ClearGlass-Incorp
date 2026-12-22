# ClearGlass Shield: Security Posture Report

**Prepared for:** SAMPLE DATA - not a real client

**Domain checked:** example.com

**Date of checks (UTC):** 2026-12-17T14:00:00+00:00

**Prepared by:** ClearGlass Inc.

This report uses passive, public checks only. Nothing was logged into, attacked or scanned for open ports by us.

<!-- pagebreak -->
## Summary

| Risk score (100 = no issues found) | Grade | Findings |
|---|---|---|
| 46 / 100 | F | 9 |

| Critical | High | Medium | Low |
|---|---|---|---|
| 0 | 1 | 3 | 5 |

The score starts at 100 and drops for each finding (critical 25, high 15, medium 8, low 3). It is our own scale for tracking progress month to month, not an industry certification.

<!-- pagebreak -->
## Top 5 fixes, in plain English

### 1. No DMARC policy (high)

Publish a DMARC record (start with p=none and a report address).

### 2. Certificate expires in 21 days (medium)

Renew the certificate and turn on automatic renewal.

### 3. Site does not force HTTPS (medium)

Redirect every http:// address to https://.

### 4. Missing strict-transport-security header (medium)

Add HSTS so browsers always use the encrypted version of the site.

### 5. Missing content-security-policy header (low)

Add a Content-Security-Policy to limit what scripts the site may load.

<!-- pagebreak -->
## Email security (SPF, DKIM, DMARC)

These records stop criminals from sending email that looks like it came from you.

- **SPF:** v=spf1 -all
- **DMARC:** not found
- **DKIM selectors found:** none among common selectors
- **Mail servers (MX):** 0 .


| Severity | Finding | What to do |
|---|---|---|
| HIGH | No DMARC policy | Publish a DMARC record (start with p=none and a report address). |

<!-- pagebreak -->
## Website and encryption

- **TLS version:** TLSv1.3
- **Certificate issuer:** Sample CA
- **Days until certificate expires:** 21
- **http:// redirects to https://:** no



| Severity | Finding | What to do |
|---|---|---|
| MEDIUM | Certificate expires in 21 days | Renew the certificate and turn on automatic renewal. |
| MEDIUM | Site does not force HTTPS | Redirect every http:// address to https://. |
| MEDIUM | Missing strict-transport-security header | Add HSTS so browsers always use the encrypted version of the site. |
| LOW | Missing content-security-policy header | Add a Content-Security-Policy to limit what scripts the site may load. |
| LOW | Missing x-content-type-options header | Add 'X-Content-Type-Options: nosniff' (one line in the web server config). |
| LOW | Missing referrer-policy header | Add a Referrer-Policy so page addresses don't leak to other sites. |
| LOW | Server software version is published | Hide version numbers in Server/X-Powered-By headers. |

<!-- pagebreak -->
## DNS

- **Web addresses (A):** 93.184.215.14
- **CAA records:** none


| Severity | Finding | What to do |
|---|---|---|
| LOW | No CAA record | Add a CAA record naming the certificate authority you use. |

<!-- pagebreak -->
## Internet exposure and breach data

- **Open ports (licensed public data):** SHODAN_API_KEY not set
- **Site listed in public breach data:** no listing found
- **Company accounts in breaches:** not checked (needs a verified domain)


No issues found in this area by the checks we ran.

<!-- pagebreak -->
## All findings

| Severity | Area | Finding |
|---|---|---|
| HIGH | Email | No DMARC policy |
| MEDIUM | Web | Certificate expires in 21 days |
| MEDIUM | Web | Site does not force HTTPS |
| MEDIUM | Web | Missing strict-transport-security header |
| LOW | Web | Missing content-security-policy header |
| LOW | Web | Missing x-content-type-options header |
| LOW | Web | Missing referrer-policy header |
| LOW | Web | Server software version is published |
| LOW | DNS | No CAA record |

<!-- pagebreak -->
## How we checked, and the limits

- Public DNS lookups for SPF, DKIM (common selectors only), DMARC, MX, CAA and A records.
- One normal visit to the home page to read its security headers, and one encrypted connection to read the certificate.
- Open-port and breach data come from third-party sources, only where licensed and configured.
- These checks cannot see inside your network, laptops or cloud accounts. A clean result is not a guarantee against a breach.
- Results reflect the date above. Records and sites change.

<!-- pagebreak -->
## Next steps

- Fix the top items above, or ask us to walk your IT provider through them.
- **Shield** keeps watch every month: rescans, alerts, a patch and settings checklist, and a 30-minute review call.
- **Book a call:** https://calendly.com/REPLACE-ME/15min

ClearGlass Inc. | hello@example.com | https://example.com

[SET BRAND_ADDRESS IN .env]