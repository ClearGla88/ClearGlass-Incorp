# Compliance notes

DRAFT. Not legal advice. Have an Ontario lawyer who handles US marketing and privacy work review this file and everything in `legal/` before the first send or the first client.

## 1. Commercial email

### CAN-SPAM (US recipients)
Every cold email must:
- Use honest From, To and routing details, and a subject line that matches the message.
- Make clear it is a business message.
- Include a valid physical postal address. The lead engine marks drafts `BLOCKED` until `BRAND_ADDRESS` is set.
- Offer a working opt-out and honor it within 10 business days. Add opt-outs to `suppression.txt` the same day.
- Not be sold or handed off with the opt-out list.

### CASL (sent from Canada)
ClearGlass sends from Ontario, so Canada's Anti-Spam Legislation is in play even for US recipients. The CRTC says CASL applies when a computer system in Canada is used to send the message, and it describes a narrow exemption for messages to certain foreign jurisdictions that comply with that country's anti-spam law.
- ASSUMPTION, lawyer to confirm: a CAN-SPAM-compliant message sent to a US recipient falls within that foreign-jurisdiction exemption.
- Until confirmed, follow the stricter rule anyway: only email addresses the business has published itself, with no "no unsolicited messages" notice, and only about something relevant to their business role. Keep the opt-out working for at least 60 days after sending.

### Sending practice
- Drafts only. A person reads every draft, checks the finding is still true, and sends from their own mailbox.
- Never guess or scrape personal email addresses. Use only addresses the business publishes.
- Keep volume to the plan (20 a day). Warm up a new sending domain first.

## 2. Scan authorization
- Prospects: lead enrichment reads only public DNS, makes one normal page load and one TLS connection. No port scanning, no login attempts, no vulnerability probing.
- Clients: no client report work begins until `legal/authorization-to-scan.md` is signed by someone who controls the domain. `glue.py` records who signed and when, and stores the signed copy in the client folder.
- Anything beyond passive checks (port scans, vulnerability scans, phishing tests) needs a separate written scope. It is not part of any current tier.

## 3. Health and legal-sector clients
- Clinics may be HIPAA covered entities. No automation in Shield+Automate may touch patient records until a business associate agreement is signed and reviewed by counsel.
- Law and accounting firms hold privileged and financial data. Automations use accounts the client controls and can revoke.

## 4. Data retention
| Data | Kept for | Then |
|---|---|---|
| Lead CSVs and unsent drafts | 90 days | delete |
| Suppression list | permanently | never delete (it is the opt-out record) |
| Client scan results and reports | length of contract + 12 months | delete or return |
| Signed authorizations and agreements | length of contract + 7 years (TO BE VERIFIED with counsel) | delete |
Clients can ask for deletion at any time, subject to records the law requires you to keep.

## 5. Secrets
- No client passwords, API keys or tokens are ever stored in this repo or in client folders.
- Your own keys live only in `.env`, which is in `.gitignore`. Use a Stripe restricted key with read access to Events only.
- Reports contain no secrets. If a client sends a password by mistake, delete it and tell them to change it.

## 6. Claims
- No invented clients, testimonials, results, certifications or partnerships anywhere: site, emails or calls.
- The risk score is ClearGlass's own scale. Never present it as an industry grade or certification.
- Never promise that a client will not be breached.
