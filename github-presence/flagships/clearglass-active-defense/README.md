# ClearGlass Active Defense

A lab-first deception and containment framework. Decoys, tripwires, honeyfiles and honeytokens feed an authenticated control API that correlates evidence, opens cases and proposes isolation of a single inventoried asset. Nothing is isolated without a human approval bound to the exact plan hash. In this build the only isolation adapter is a mock: nothing touches a real network.

**Status:** `0.1.0.dev0`, lab only. The full operating guide is [OPERATIONS.md](OPERATIONS.md).

| | |
|---|---|
| Runtime | Python 3.11 or newer; FastAPI, Pydantic, PyYAML, Uvicorn (pinned in `requirements.txt`) |
| Tests | 119 passed; 94% line coverage of `active_defense` (Python 3.13, run 2026-11-30) |
| Demo | `python3 defense.py demo`, 18 steps over loopback, 1.5 seconds on 2026-11-30 |
| CI | Python 3.11 and 3.13, line-coverage floor 92%, demo run and audit-chain check, `docker compose config`, pip-audit, zizmor |
| Licence | [INPUT NEEDED: licence decision; see Licence] |

"Active defense" here means deception, monitoring, evidence collection and containment of assets the owner has inventoried and authorized. It never means hack-back, scanning third parties or touching anything outside the inventory.

## The problem

Automated containment fails in two ways: it fires on weak evidence and isolates the wrong machine, or it waits on a human who approves a case without seeing the exact action. This framework requires corroborated evidence before it proposes anything, and it binds each approval to one plan, one target and one use.

## Architecture

```mermaid
flowchart TB
    subgraph Sensors
        D["HTTP decoy"]
        T["TCP tripwire"]
        H["Honeyfile watcher"]
        K["Honeytokens<br/>(stored as fingerprints)"]
    end
    Sensors -->|"HMAC-signed events<br/>skew window, nonce, size limits"| ING["Ingestion<br/>engine.py"]
    ING --> ID["Asset identity<br/>assets.py: static, DHCP, NAT,<br/>ambiguity, staleness"]
    ID --> COR["Detection and correlation<br/>rules/detections.yaml"]
    COR --> CASE["Case state machine<br/>store.py, 8 YAML playbooks"]
    CASE --> POL["Deterministic policy<br/>policy.py, 12 recorded checks"]
    POL --> PROP["Isolation proposal<br/>plan hash"]
    PROP --> APR{"Approval<br/>hash-bound, single-use,<br/>expiring, requester separation"}
    APR -->|approved| EXE["Executor<br/>leases, reconciliation, retries,<br/>circuit breaker, kill switch"]
    EXE --> ADP["Adapter<br/>mock only in this build"]
    CASE --> EVD["Evidence manifests<br/>SHA-256, custody, retention"]
    EXE --> AUD["Hash-chained audit"]
    API["FastAPI control API<br/>roles: analyst, approver, admin"] --- CASE
    API --- APR
```

## Quick start (under 5 minutes)

```bash
git clone https://github.com/[INPUT NEEDED: GitHub owner]/clearglass-active-defense.git
cd clearglass-active-defense
python3 -m venv .venv && . .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -q            # 119 tests
python3 defense.py demo         # end-to-end lab walk-through on 127.0.0.1
```

What the demo shows (abridged from a real run; IDs and hashes change every run):

```
[08] decoy alone: alert raised, no proposal
[09] endpoint alert on lab-ws-001 corroborates the decoy hit: correlation=COR-COMPROMISE-001, state=awaiting_approval
[11] refused: analyst cannot approve; altered plan hash is rejected: analyst=403, tampered=409
[12] approver-1 approved the exact plan; a replayed approval is refused: http=200, replay=409
[17] case evidence verified: ok=True, artifacts=2
```

## Security model

Details: [SECURITY.md](SECURITY.md) and [docs/PRODUCTION_READINESS.md](docs/PRODUCTION_READINESS.md).

- **Evidence before action.** A decoy hit alone raises an alert and never a proposal. Containment needs a correlation rule to match independent evidence.
- **Approvals bind to the plan.** An approval carries the plan hash. Changing the target, the preserved flows or the action invalidates it. Approvals are single-use and expire. The requester cannot approve their own proposal.
- **Identity is explicit.** A source that is not an inventoried asset can be investigated, never isolated. Ambiguous or stale identity blocks proposals.
- **Execution is bounded.** Leased jobs, reconciliation after crashes, bounded retries, a circuit breaker and an emergency stop.
- **Ingestion is authenticated.** Per-sensor HMAC, clock-skew window, nonce replay protection, deduplication and size limits.
- **Records are verifiable.** Evidence artifacts carry SHA-256 manifests; the audit log is hash-chained and append-only.

## What it does not do

- No EDR, firewall, SIEM or ticketing adapter exists. Only the contract is written: [docs/INTEGRATION_CONTRACT.md](docs/INTEGRATION_CONTRACT.md).
- SQLite only. No PostgreSQL runtime.
- The Docker image is written and `docker compose config` validates, but the image has not been built. `.github/workflows/image.yml` builds it when started by hand.
- "Tested" means covered by automated tests against synthetic data. It does not mean validated against real attacks, networks or vendor products.
- One requirement in the original brief ("CA ART") is undefined and not built.

## Benchmarks

No performance results are published. The demo prints lab metrics from a single synthetic run and labels them "not a performance claim". Published numbers will follow this method: fixed-seed synthetic event streams of 1k, 10k and 100k events from `active_defense/simulate.py`; ingestion throughput and p50/p95/p99 decision latency over 20 runs; hardware, OS and Python version recorded; raw CSV and the generating commit linked from this section.

## Roadmap

| Stage | Exit evidence |
|---|---|
| 0. Lab vertical slice | Done: tests, demo, compose validation |
| 1. Owner inputs | Asset inventory format, approver roster, "CA ART" definition |
| 2. Platform | PostgreSQL runtime, built and scanned container image, SBOM per release |
| 3. One real adapter, recommend mode only | Adapter tests against a vendor sandbox; no automatic execution |
| 4. Wider use | Review of Stage 3 evidence by a named person |

## Licence

[INPUT NEEDED: licence decision by the copyright holder, after counsel review] Extracted from source under a proprietary ClearGlass Inc. licence. Apache-2.0 recommended if published as open source.

## Work with ClearGlass

ClearGlass designs approval-gated containment and deception programs for teams that cannot afford a wrong isolation. Book a call: [INPUT NEEDED: booking link].

CLEARGLASS: See Through Everything.
