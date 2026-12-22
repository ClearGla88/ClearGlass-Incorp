# ClearGlass Shield

A productized security service for US small businesses (5 to 50 people): a one-time Audit and two monthly retainers. This repo holds everything needed to find leads, run passive checks, produce the PDF report, take payment, onboard clients and run the monthly rescans.

Nothing in this repo sends email, charges cards or publishes anything on its own. Cold emails are saved as drafts. Client emails wait in `outbox/` until you run `glue.py send --approve`.

## 10-minute setup

1. Python 3.10 or newer.
2. Install:
   ```
   python3 -m pip install -r requirements.txt
   ```
3. Configure:
   ```
   cp .env.example .env
   ```
   Fill in at least `BRAND_ADDRESS` (a real postal address; cold-email drafts are marked BLOCKED without it), `BRAND_EMAIL`, `BRAND_BOOKING` and `SENDER_NAME`.
4. Check that everything works offline:
   ```
   python3 -m pytest -q
   ```
5. Run your first real scan on your own domain:
   ```
   python3 scanner.py yourdomain.com --out reports
   ```
6. Stripe (test mode first): create three Payment Links (Audit $497 one time, Shield $500/month, Shield+Automate $1,000/month). Add a custom text field with key `domain` to each. Put the `plink_...` ids in `.env`, and the link URLs in the `CONFIG` block at the top of `site/index.html`. Create a restricted Stripe key with read access to Events only and put it in `STRIPE_SECRET_KEY`.
7. Booking: create a free Calendly 15-minute event and put its URL in `.env` and in `site/index.html`.
8. Landing page: replace `https://example.com` in `site/index.html`, `site/llms.txt`, `site/sitemap.xml` and `site/robots.txt` with your real address, set the mailing address in the footer, then host the `site/` folder on any static host.

## Daily use

| Job | Command |
|---|---|
| Find and score leads | `python3 leads.py --niche law --city "Buffalo"` |
| Leads from your own list | `python3 leads.py --input my-list.csv` (columns: name,domain,email) |
| Scan one domain | `python3 scanner.py client.com --out reports` |
| Pick up new payments | `python3 glue.py poll` |
| Record a signed authorization, then scan and queue the report | `python3 glue.py authorize client.com --by "Jane Owner" --form signed.pdf` |
| Monthly rescans | `python3 glue.py monthly` |
| Review queued client emails | `python3 glue.py send` |
| Send them | `python3 glue.py send --approve` |

Niches: `law`, `clinic`, `accounting`, `agency`, `contractor`. If a city name is ambiguous, look up its Overpass area id and pass `--area-id`.

Opt-outs: add the email address or domain to `suppression.txt`, one per line. The lead engine skips them.

## Scheduling

```
# crontab -e
*/15 * * * * cd /path/to/clearglass-shield && python3 glue.py poll >> logs.txt 2>&1
0 9 1 * *   cd /path/to/clearglass-shield && python3 glue.py monthly >> logs.txt 2>&1
```

## Layout

```
common.py      config, logging, rate limits, HTTP and DNS helpers
scanner.py     passive checks, scoring, Markdown -> PDF report
leads.py       OpenStreetMap leads -> enrichment -> score -> draft emails
glue.py        Stripe -> client folder -> onboarding -> authorization -> scan -> report; monthly diff
templates/     report.md.j2 (the client report, Markdown rendered to PDF)
site/          index.html, llms.txt, sitemap.xml, robots.txt
sales/         cold emails, follow-ups, LinkedIn DM, call script, objections
legal/         service agreement and authorization-to-scan DRAFTS (lawyer review required)
plan/          30-day launch plan and KPIs
tests/         offline tests (no network)
fixtures/      hand-written sample scan data for tests, not real results
COMPLIANCE.md  email law, scan authorization, data retention, secrets
```

## Data sources and their terms

- OpenStreetMap via Overpass: open data under ODbL. Credit "© OpenStreetMap contributors" wherever you show the data, and keep request volume low (the script waits 5 seconds between calls).
- Have I Been Pwned: the site-breach list is free. Breached-account counts need a paid key and work only for domains verified in your HIBP dashboard, so in practice only for clients who complete verification.
- Shodan: the free InternetDB service is for non-commercial use only, so this repo does not use it. The open-port section runs only with a paid `SHODAN_API_KEY`. Confirm Shodan's license covers paid client reports before turning it on.
