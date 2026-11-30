# Outreach drafts

Status: **DRAFT. Not sent. Each batch needs SIR's written approval.**

Drafted 2026-11-30 by the Sales agent and checked by Compliance against `README.md` in this folder.

All drafts are plain text, with no images, logos or symbols. Text in braces is filled at send time: lead fields from `leads.csv`, plus `{phone}` and `{mailing address}` for the sender. Both sender fields must be real before anything goes out.

The only statistic used is from Statistics Canada ([The Daily, 2024-10-21](https://www150.statcan.gc.ca/n1/daily-quotidien/241021/dq241021a-eng.htm)). No title is claimed for the sender.

---

## Email 1A: first touch, before the DNS check has run

Use only until P2 is done. After that, use 1B.

Subject: {Firm} and emails that only look like they came from you

Hello {Firm} team,

My name is Desmond Otieno and I run ClearGlass, a small security practice in Burlington.

{Sector line}

Whether an outsider can send mail that passes as {domain} shows up in your public DNS settings. I can check it in about fifteen minutes and send you the result in plain English. The check is free and you're under no obligation after it.

If something needs fixing, I do that for a flat $495, working with your IT person or provider. Nobody gives me a password.

Would you like the result for {domain}?

Desmond Otieno
ClearGlass
{mailing address}
{phone}

You're getting this because {Firm} lists this address on its website for business inquiries. Reply "remove" and I won't write again.

---

## Email 1B: first touch with a verified finding

Use only when `dmarc_status` in `leads.csv` was filled by `mail_auth.py` on a trusted resolver, and only if the status is NO_DMARC, MONITOR_ONLY or PARTIAL_ENFORCEMENT.

Subject: A quick finding about {domain}

Hello {Firm} team,

My name is Desmond Otieno and I run ClearGlass, a small security practice in Burlington.

I looked at the public email settings for {domain}. {dmarc_finding} In practice, a message that fakes your exact address has a better chance of reaching a client's inbox than it should.

{Sector line}

The fix is a few DNS changes plus a few weeks of watching reports, so nothing you rely on gets blocked by mistake. I do it for a flat $495 with your IT person or provider, and nobody gives me a password.

If it's useful, I can send the full result and the exact records I'd change. No charge for that part.

Desmond Otieno
ClearGlass
{mailing address}
{phone}

You're getting this because {Firm} lists this address on its website for business inquiries. Reply "remove" and I won't write again.

---

## Sector lines

| Sector | Line |
|---|---|
| Accounting | Clients expect tax documents and payment requests from your address, which is what makes it worth imitating. Statistics Canada found that half of the businesses hit by a cyber incident in 2023 were hit by scams or fraud. |
| Law | Real estate and estate files move money and identity documents by email, which makes a law firm's address worth imitating. |
| Mortgage | Mortgage files carry income documents and banking details, and clients are used to sending them when your office asks. |
| Insurance | Clients expect renewal notices and payment requests from your address, which is what makes it worth imitating. |
| Property management | Tenants and owners are used to receiving rent and payment instructions from your address. |
| Dental | Patients get reminders and billing emails from your address, so a fake one is easy to believe. |

---

## Follow-up: day 5, same thread

Subject: Re: {original subject}

Hello again,

Following up once. The offer stands: a free check of {domain}, a plain-English result, and no sales pitch unless you ask for one. If someone outside the office looks after your email, I'm glad to send it to them directly.

Desmond Otieno
ClearGlass
{mailing address}
{phone}

Reply "remove" and I won't write again.

---

## Last note: day 12, same thread

Subject: Re: {original subject}

Last note from me on this. If you'd ever like the check, reply any time and I'll run it that day.

Desmond Otieno
ClearGlass
{mailing address}
{phone}

Reply "remove" and I won't write again.

---

## Phone script: business line, business hours only

"Hi, this is Desmond Otieno from ClearGlass here in Burlington. I'll be quick. I check whether a firm's email address can be faked by outsiders. It uses public settings only, and the first check is free. Who looks after email or IT for the office?"

- If they give a name: "Could I send them the result by email? What's the best address?" An address given on a call is express consent for that purpose. Log who gave it and when.
- If they say no: "No problem, thanks for your time." Mark the lead Do not contact.
- Never claim to have found a problem unless `mail_auth.py` confirmed it on a trusted resolver.

---

## Walk-in: Burlington offices, front desk

"Hi, I'm Desmond from ClearGlass, a security practice here in Burlington. I don't need anyone's time today. I do a free check on whether a firm's email can be faked, and I wondered who handles that here." Leave a one-page plain-text sheet with the offer, the price and contact details. No follow-up email unless they give an address.

---

## Partner note: insurance broker or accounting firm

Subject: Clients stuck on email and security questions

Hello {Firm} team,

My name is Desmond Otieno and I run ClearGlass, a small security practice in Burlington.

Do any of your small business clients get stuck on the security questions in insurance applications, or on email problems like spoofed invoices? I fix the email side for a flat $495, and I do a baseline security review against the Canadian Centre for Cyber Security's small business controls for $1,450.

I'm not asking for a referral fee, and I'm not offering one. If it's useful to have someone local you can point clients to, I'm glad to meet for coffee and show you exactly what I check.

Desmond Otieno
ClearGlass
{mailing address}
{phone}

You're getting this because {Firm} lists this address on its website for business inquiries. Reply "remove" and I won't write again.
