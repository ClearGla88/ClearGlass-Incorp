# ClearGlass Plugin Watch

Supply-chain triage for AI agent plugins. Plugin Watch reads the public Claude plugin directory and the official marketplace files, then shows for each plugin where its code comes from, what it says it can reach, and which plugins a reviewer should look at first. Everything comes from public sources. Marking: TLP:CLEAR.

**Status:** working snapshot, data built 2026-11-19. Operating notes: [OPERATIONS.md](OPERATIONS.md).

| | |
|---|---|
| Runtime | Python 3 standard library (data builder); a static page with d3 7.9.0 from cdnjs |
| Data | 534 plugins on 2026-11-19 |
| Tests | 14 passed (`test_plugin_scan.py`, run 2026-11-30) |
| CI | Builder tests, data validity, ruff, zizmor |
| Licence | [INPUT NEEDED: licence decision; see Licence] |

## The problem

AI agents now install plugins that can run commands, hold secrets, move money and read customer data. Security teams are asked to approve them with no inventory and no way to rank risk. Plugin Watch gives a reviewer an ordered queue and the reason for each position, from data anyone can check.

## Architecture

```mermaid
flowchart LR
    SRC1["claude.com/plugins<br/>embedded catalog:<br/>title, maker, installs, verified"] --> B["build_data.py<br/>standard library only"]
    SRC2["Official marketplace.json files<br/>category, author, code source,<br/>renames map"] --> B
    B -->|"fails closed:<br/>'catalog not found'"| X["no partial write"]
    B --> J["plugins.json"]
    J --> P["index.html<br/>graph, lenses, query bar, CSV export"]
    subgraph Derived fields
        PV["Provenance:<br/>anthropic, vendored, external, unlisted"]
        RC["Reach:<br/>commands, secrets, money, data, cloud..."]
        SC["Review score:<br/>triage order, not a finding"]
    end
    B --> PV & RC & SC
```

## Quick start (under 5 minutes)

```bash
git clone https://github.com/[INPUT NEEDED: GitHub owner]/clearglass-plugin-watch.git
cd clearglass-plugin-watch
python3 -m http.server 8000     # open http://localhost:8000
```

The committed `plugins.json` loads straight away. To rebuild it from the live sources:

```bash
python3 build_data.py           # fetches every source and rewrites plugins.json
```

Opening `index.html` from disk will not load the data, because browsers block `fetch` on `file://`.

## How the review score works

The score orders a human reviewer's queue. It is not a finding.

| Factor | Points |
|---|---|
| In no official marketplace file | +2 |
| Code outside the vendor's repository, or third-party | +1 |
| No commit pin | +1 |
| Not verified | +1 |
| Says it reaches commands, secrets or money | +2 each |
| Says it reaches customer data, databases, cloud or browser | +1 each, capped at 4 |
| 100k+ installs / 10k+ installs | +2 / +1 |

Plugins scoring 5 or more enter the review queue. Snapshot 2026-11-19: 71 plugins in Anthropic's repository, 16 third-party code kept there, 262 in outside repositories (all pinned to a commit), 185 in no official file; 22 in the review queue.

Reach is read from each plugin's own description, so it can miss capabilities or over-match words. Treat it as a reason to look, not as proof.

## Security model

- Public sources only. No authentication, no private data, no scanning of plugin code.
- The builder stops with an error instead of writing partial data when a source layout changes.
- The page makes no network calls except `plugins.json` from its own folder and d3 from cdnjs.

## Benchmarks

Not applicable to performance. Accuracy of the reach classifier will be published only as a hand-labelled sample: 50 plugins chosen with a fixed seed, labelled by a named reviewer, with precision and recall per reach class and the labelled CSV committed.

## Roadmap

| Item | Evidence needed |
|---|---|
| Scheduled weekly rebuild with a diff of new, removed and re-scored plugins | CI run history |
| Hand-labelled accuracy sample for reach | Committed CSV and results |
| Pin d3 with Subresource Integrity | Page source |
| Terms-of-use review of each source before automated rebuilds | [INPUT NEEDED: terms-of-use review] recorded in `SOURCES.md` |

## Licence

[INPUT NEEDED: licence decision by the copyright holder, after counsel review] Apache-2.0 recommended for the code. Check the terms of each data source before redistributing `plugins.json`.

## Work with ClearGlass

ClearGlass reviews AI agent and plugin rollouts for security teams. Book a call: [INPUT NEEDED: booking link].

CLEARGLASS: See Through Everything.
