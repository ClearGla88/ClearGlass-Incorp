# Architecture

```
                 LEADS (draft-only)                                CLIENTS (paid)
 ┌──────────────────────────────────────┐    ┌────────────────────────────────────────────────────────┐
 │ OpenStreetMap / your CSV             │    │ site/index.html ──► Stripe Payment Link ──► payment    │
 │        │                             │    │                                              │         │
 │        ▼                             │    │                          glue.py poll (read-only key)  │
 │ leads.py ──► scanner.collect(light)  │    │                                              ▼         │
 │        │        (DNS, 1 page, TLS)   │    │  clients/<domain>/client.json + onboarding email ─► outbox/
 │        ▼                             │    │                                              │         │
 │ scanner.analyze ──► score            │    │      signed authorization ─► glue.py authorize         │
 │        │                             │    │                                              ▼         │
 │        ▼                             │    │  scanner.run: collect ─► analyze ─► report.md.j2 ─► PDF │
 │ leads/*.csv + drafts/*.eml           │    │                                              │         │
 │        │                             │    │                        report email ─────────► outbox/ │
 │   HUMAN reviews and sends            │    │  cron monthly: glue.py monthly ─► rescan ─► diff ─► PDF │
 └──────────────────────────────────────┘    │                                              │         │
                                             │   HUMAN runs glue.py send --approve ─► SMTP ─► client  │
 common.py: .env config, logging,            └────────────────────────────────────────────────────────┘
 rate limits + retries on every
 HTTP/DNS/TLS call                   External: DNS, client website, HIBP (free + optional paid),
                                     Shodan (optional, paid), Overpass, Stripe Events API, SMTP
```
