# CG

This repository holds the test suite from the original ClearGlass Inc. monorepo (its `tests/` directory), uploaded on its own: 134 `test_*.py` modules, `conftest.py`, and two Node contract helpers (`a11y-contract.mjs`, `nav-contract.mjs`).

It also holds `plugin_scan/`, a standalone page that scans the public Claude plugin directory. It is tested by `test_plugin_scan.py`. See `plugin_scan/README.md`.

`github-presence/` holds the GitHub presence playbook (2026-11-30): an audit of the `ClearGla88` profile and repositories, positioning, a 90-day plan with KPIs, and the files for three flagship repositories (client READMEs, CI, signed-provenance releases with SBOMs, Dependabot, `CITATION.cff`, good-first-issue specs). `github-presence/extract/extract.sh` builds those repositories locally, with history, from today's sources and can run their CI checks; it pushes nothing. Start with `github-presence/PLAYBOOK.md`. Values marked `[INPUT NEEDED: ...]` need owner decisions before anything is published.

`artemis_vi/index.html` is a standalone page: the Artemis VI Quantum-Neural Smart Glass manifesto, spec sheet, use cases, image prompt and 12-month roadmap (Dec 2026 to Nov 2027). It loads Tailwind 3.4.16 from cdn.tailwindcss.com and Inter from Google Fonts. `test_artemis_vi_roadmap.py` checks its structure: one opening sentence, five sections in order, a 300-word manifesto, five spec rows, three use cases of 150 to 200 words, a one-line image prompt and five roadmap phases.

`resilience/` holds the read-only domain baseline from the ClearGlass Visibility and Network Resilience Plan: `baseline.py` (standard library only) checks DNS and DNSSEC, mail authentication, the certificate and the publishing surface, and writes hashed JSON evidence. The first baseline of clearglassinc.com (1 Dec 2026) is in `resilience/evidence/`. `.github/workflows/resilience-monitor.yml` runs it hourly once merged. `test_resilience_baseline.py` covers it (12 tests, no network). See `resilience/README.md`.

`agent_office/` holds the revenue office's working files: offers, a 50-lead Halton prospect list, outreach drafts awaiting approval, a paper-trading engine with SIR's risk rules enforced in code, a KPI sheet and an audit log. Its 22 tests run on their own with `python3 -m pytest -q -p no:cacheprovider agent_office/tests`. See `agent_office/README.md`.

## Status

Verified 2026-11-05.

These tests can't run on their own:

- `conftest.py` adds its parent directory to `sys.path`, so it expects to live at `<repo>/tests/conftest.py`.
- Most tests import modules that exist neither here nor in `ClearGla88/ClearGlass-Inc.`. The ones imported most often are `bots` (36 modules), `scripts` (18), and `tools` (11). Others include `artemis_platform`, `agent_os`, `percival_v9`, and `xenolith`.

With the full suite placed as `tests/` inside a copy of `ClearGla88/ClearGlass-Inc.` at commit `963f370` (plus `orchestrator.py` and `config.json` copied into an `agent_army/` folder), the result was 75 passed, 48 failed, 4 skipped, and 105 errors. The failures and errors come from missing modules and missing files.

Three modules pass in full against code that does exist in `ClearGla88/ClearGlass-Inc.` (17 tests):

| Test module | Module under test |
|---|---|
| `test_agent_army.py` | `orchestrator.py` and `config.json`, imported as `agent_army.orchestrator` |
| `test_artemis_legal_agent_mvp.py` | `artemis_legal_agent_mvp.py` |
| `test_supreme_legal_intelligence_core.py` | `legal_intelligence_core.py` |

To run that subset, use a scratch directory so neither checkout is modified:

```bash
work="$(mktemp -d)"
cp ../ClearGlass-Inc./legal_intelligence_core.py ../ClearGlass-Inc./artemis_legal_agent_mvp.py "$work/"
mkdir "$work/agent_army" "$work/tests"
cp ../ClearGlass-Inc./orchestrator.py ../ClearGlass-Inc./config.json "$work/agent_army/"
touch "$work/agent_army/__init__.py"
cp conftest.py test_agent_army.py test_artemis_legal_agent_mvp.py test_supreme_legal_intelligence_core.py "$work/tests/"
(cd "$work" && python3 -m pytest -q -p no:cacheprovider tests)
```

## Open owner decisions

- **Where these tests should live.** They belong beside the code they test. Copying them into the public `ClearGla88/ClearGlass-Inc.` repository would publish code from this private one, so it needs an explicit decision.
- **Licence.** `LICENSE` here is MIT, but the file headers say "Proprietary and confidential. See LICENSE for terms." Those two statements conflict, and only the copyright holder can resolve them.
