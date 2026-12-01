# Resilience baseline

`baseline.py` takes a read-only snapshot of one domain ClearGlass owns and turns it into evidence: DNS and DNSSEC, mail authentication (MX, SPF, DMARC, DKIM), CAA, IPv6, the TLS certificate, and the publishing surface (homepage, robots.txt, sitemap, feed, security.txt). It is the "capture the baseline" step of the ClearGlass Visibility and Network Resilience Plan.

Standard library only (Python 3.10+). DNS goes over DNS-over-HTTPS to `dns.google`; web checks are plain HTTPS GETs through the configured proxy, if any. It changes nothing. One run sends 22 DNS queries and 6 HTTPS requests. Run it only against domains we own, no more often than every 5 minutes.

## Run it

```bash
python3 -I resilience/baseline.py \
  --domain clearglassinc.com \
  --expect-ns becky.ns.cloudflare.com --expect-ns jarred.ns.cloudflare.com \
  --vantage "office line" \
  --out resilience/evidence/clearglassinc.com
```

It prints a findings table and, with `--out`, writes `<out>/<UTC timestamp>/baseline.json` plus a `SHA256SUMS` manifest. Email local parts are redacted (`***@gmail.com`) unless `--no-redact` is passed.

| Exit code | Meaning |
| --- | --- |
| 0 | Every availability check passed. Posture warnings may still be listed. |
| 1 | An availability check failed: no NS, nameserver drift from `--expect-ns`, SERVFAIL or unvalidated DNSSEC, apex or www not resolving, homepage not HTTP 200, or a certificate under 14 days from expiry. |

Posture warnings (single DNS provider, missing MX, DMARC `p=none`, no DKIM, no CAA, no IPv6 at the apex, no feed autodiscovery, security.txt near expiry) never fail a run. That keeps the scheduled monitor quiet until something breaks.

## Scheduled monitor

`.github/workflows/resilience-monitor.yml` runs the baseline every hour at minute 17 and on demand, and keeps each run's evidence as a 90-day artifact. A failed availability check fails the run, and GitHub emails the account that last changed the schedule. Scheduled workflows run only from the default branch, so the monitor starts once this is merged. An hourly one-minute job uses about 720 Actions minutes a month; check that against the account's plan.

Limits: GitHub-hosted runners sit in data centres, mostly in the US. They catch outages, DNS and certificate failures, and nameserver drift. They cannot see blocking on residential or mobile networks in other countries; the plan's section 2 covers that.

## Evidence

`evidence/clearglassinc.com/2026-12-01T141222Z/` is the first baseline, taken on 1 Dec 2026 from a cloud session in a US data centre. Availability: all checks passed. Posture warnings: single DNS provider (Cloudflare), no MX record, DMARC `p=none`, no DKIM key at common selectors, no CAA, no IPv6 at the apex, no feed autodiscovery link. The plan doc lists the fix for each.

To verify a stored file has not changed: `(cd resilience/evidence/clearglassinc.com/<stamp> && sha256sum -c SHA256SUMS)`.

## Tests

`test_resilience_baseline.py` at the repository root (12 tests, no network):

```bash
python3 -m pytest -q -p no:cacheprovider test_resilience_baseline.py
```
