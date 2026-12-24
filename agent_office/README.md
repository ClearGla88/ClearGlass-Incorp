# Agent Office

The working files for ClearGlass's revenue office: offers, leads, outreach drafts, a paper-trading research track, KPIs and an audit trail. SIR is the only approver. Nothing in this folder sends a message, moves money or places an order.

Every claim is labelled VERIFIED, ASSUMPTION or UNKNOWN. Sources are linked where used.

## Start here

| File | What it is |
|---|---|
| `03_report_day0.md` | Latest report: status, KPIs, and the proposals waiting for a Y/N |
| `01_audit_and_defaults.md` | Default answers in use, the asset audit, and what only SIR can supply |
| `02_offers.md` | Two services and one digital product, with pricing and evidence |
| `leads/leads.csv` | 50 Halton prospects with sources and pipeline stage. Kept outside this repository; git ignores a local copy |
| `leads/README.md` | Qualification rules and the CASL send checklist |
| `leads/outreach_drafts.md` | Email, phone, walk-in and partner drafts (not sent) |
| `trading/STRATEGY.md` | Paper strategy, risk rules, cost math, go/no-go gate |
| `kpi_weekly.csv` | Weekly KPI sheet |
| `audit_log.csv` | Every decision, number and source |

## Tools

```bash
# Public-DNS SPF/DMARC check. Stops if the resolver is filtering records.
python3 agent_office/tools/mail_auth.py example.ca
python3 agent_office/tools/mail_auth.py --leads agent_office/leads/leads.csv --write

# Paper trading (paper only)
cd agent_office/trading
python3 paper_engine.py scan --now 2026-12-01T12:05:00Z
python3 paper_engine.py open --instrument BTC_USD --entry 61000 --stop 59300 --target 64400 --thesis "scan line" --now 2026-12-01T12:05:00Z
python3 paper_engine.py close --trade-id P0001 --exit 64400 --reason target --now 2026-12-03T08:00:00Z
python3 paper_engine.py report --started-at 2026-11-30T08:17:14Z --now 2026-12-01T12:05:00Z
```

`mail_auth.py` uses dnspython if it's installed, otherwise Google Public DNS over HTTPS. Everything else uses the Python standard library.

## Tests

```bash
python3 -m pytest -q -p no:cacheprovider agent_office/tests
```

There are 22 tests. They cover the 1% risk cap, the daily and weekly loss stops, the no-leverage cap, the signal rules, the go/no-go gate, the SPF/DMARC parsing, the refusal to run on a filtering resolver, and the shape of the lead file (skipped when there is no local copy). Run them from the repository root with the path above. A bare `pytest` also collects the root suite, which can't run on its own (see the root README).
