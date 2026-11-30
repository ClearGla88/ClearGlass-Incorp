# GitHub as buyer proof: ClearGla88 and ClearGlass

Prepared 2026-11-30. Both stages are delivered in full. Every fact was checked on that date against the repositories, the public profile page and local test runs; the commands are in [Appendix B](#appendix-b-verification-log). Anything not verified, or that only you can decide, is marked **[INPUT NEEDED: ...]**.

**How enterprise buyers vet a technical consultant on GitHub.** A CISO, CTO or legal/risk lead does not count stars. In about five minutes they check:

- whether the code they are shown is clean and current;
- whether the licence lets their lawyers say yes;
- whether security reports have somewhere to go;
- whether releases can be traced to source;
- whether the author says what the software does not do.

Everything below is ordered by those five checks.

| Folder | Contents |
|---|---|
| `flagships/<repo>/` | Files that go into each flagship repository: client README, `.github/workflows/` (CI, release, Scorecard is added by the script), `dependabot.yml`, `CITATION.cff`, `.gitignore` |
| `issues/<repo>.md` | 10 good-first-issue specs per flagship |
| `extract/extract.sh` | Builds the three flagship repositories locally, with history, from today's sources, applies the files above, and optionally runs each repository's CI checks. Pushes nothing |
| `templates/` | `SECURITY.md` (for Plugin Watch), `SECURITY-reporting.md` (replaces the reporting section in the two repos that already have a threat model), `CONTRIBUTING.md`, `scorecard.yml` |
| `profile/README.md` | Profile README |
| `conversion/` | "Work with ClearGlass" page spec and copy; sanitized case-study template |
| `discoverability/` | `llms.txt` for the site; schema.org `Person`, `Organization` and `SoftwareSourceCode` markup |

---

# Stage 1: strategy and audit

## 1. Executive summary

1. **The proof exists; buyers can't find it.** ClearShield (204 tests, 89% line coverage), Active Defense (119 tests, 94%) and Plugin Watch (14 tests) all pass today. The CI pins every action to a commit SHA and audits its own workflows. A buyer sees none of it. They land on a profile with 0 followers, no README and one pin: a 1,067-file repository with 470 files at its top level.
2. **The public repository works against you.** It still holds 21 Word documents that its own allowlist marks "not reviewed for publication": SOWs, a pricing analysis, sales kits, and one titled after what appears to be a named small business ("Sam's Scoops team ..."). It also holds three phone videos (32 MB), 21 versioned or duplicate dashboards, 77 workflow files that never run, and a page headed "TOP SECRET // TS/SCI // NOFORN". This morning's change removed the BDC business plan and lender audit and added a CI gate for office documents. That is the right direction, but removed files stay readable in history.
3. **A buyer's lawyer stops at the licence.** The only public original repository is "All Rights Reserved". No one can evaluate reuse, and no one outside can contribute. 69 of its 140 commits are authored by an AI agent, which raises an IP ownership question for counsel before any relicensing.
4. **Your identity differs depending on where a buyer looks.** Your brief says New York City, the GitHub profile says Toronto, and `llms.txt` says Burlington, Ontario. The brief says COO; the bio says Founder. The security-report link and the GitHub organization named on the site are not publicly reachable. AI assistants will repeat whichever version they find first.
5. **The fix is mostly built.** `extract/extract.sh` turns today's sources into three clean flagship repositories with history, CI, signed-provenance releases and SBOMs; I ran it end to end and every check passed. What remains is your decisions (identity, licence, booking link), about 60 hours over 13 weeks, and a weekly outreach routine. Buyers will come from that outreach, with the repositories as the proof you point them to.

## 2. Profile and repository audit scorecard

Scope: the `ClearGla88` profile; `ClearGlass-Inc.` (public, pinned, the only original public repository); `CG` (private); forks `osiris`, `ground-station`, `templates`. Scores run from 1 (hurts buyer trust) to 5 (enterprise-ready). Rows are ranked by client impact.

| Rank | Area | Score | Evidence (2026-11-30) |
|---|---|---|---|
| 1 | Pinned repos and portfolio curation | 1 | 1 pin: `ClearGlass-Inc.`, 1,067 tracked files, 470 at the top level, 70 MB working tree. Three forks with no commits of yours. Strong subprojects are buried |
| 2 | Licensing and IP clarity | 1 | Public repository under "CLEARGLASSINC PROPRIETARY SOFTWARE LICENSE ... All Rights Reserved"; it permits forking only to send a PR under a CLA not found in the repository. `CG` has an MIT `LICENSE` but "Proprietary and confidential" file headers |
| 3 | Security posture | 2 | `SECURITY.md` exists, but its report link (`ClearGlassInc/ClearGlassInc.github.io`) is not publicly reachable, and it promises acknowledgement within 1 business day. Dependabot made 3 commits; there is no `dependabot.yml` and no CodeQL. Commits made in the web UI are signed by GitHub; agent commits are unsigned. Strong points: SHA-pinned actions, read-only tokens, zizmor gate, weekly pip-audit, npm audit and cargo audit |
| 4 | Profile README and positioning | 1 | None. The bio ("Founder & Software Architect ... AI Engineering, Cybersecurity, DevSecOps & Automation") is clear but makes no claim a buyer can check |
| 5 | Repo READMEs and documentation | 2 | The root README opens with what is missing from the tree: honest, but a poor first screen. Subproject READMEs for ClearShield, Active Defense and Guardian Sentinel would score 4: capability tables, threat models, traceability, release checklists |
| 6 | Releases, changelogs, SemVer | 1 | One tag (`v0.1.0-alpha.1`), no release confirmed. ClearShield keeps a changelog and PEP 440 versions but is unreleased |
| 7 | Repo naming, descriptions, topics | 1 | `ClearGlass-Inc.` ends in a period, which GitHub-Flavored Markdown autolinks and most chat and email clients drop, so pasted links 404. Its description spans six subjects including critical minerals. No topics anywhere. `CG` has no description |
| 8 | CI/CD, tests, coverage signals | 3 | 10 workflows that do run, all well hardened. Tests pass (above). No coverage is reported. 77 workflow files at the top level never run. `CG`'s 134 test modules cannot run without missing modules |
| 9 | Commit quality and activity graph | 2 | 140 commits: 12 "Add files via upload", many merge commits. Authors: Claude 69, Desmond Otieno 63, dependabot 3, Copilot 2, ClearGla88 2, ClearGlass 1. Activity graph not visible in the fetched profile |
| 10 | Contributor and issue/PR hygiene | 2 | `CONTRIBUTING.md`, Code of Conduct, `CODEOWNERS` and 5 issue templates exist, but the licence blocks outside contributions. 30 branches, 0 outside contributors |

## 3. Positioning and curation

**Positioning statement:** ClearGlass builds security and automation tools that prove what they claim, and brings the same evidence-first discipline to client engagements in security architecture, governed automation and AI supply-chain risk.

**Tagline:** CLEARGLASS: See Through Everything.

| Pillar | What a buyer gets | Proof repository | Matching engagement |
|---|---|---|---|
| Verifiable defense | Detection and records that hold up in an incident review | ClearShield | Security architecture review |
| Governed automation | Automation that cannot take a consequential action without a human approval bound to the exact plan | ClearGlass Active Defense | Governed AI and security automation |
| Supply-chain and investigative intelligence | Know what your software and AI agents can reach, and what to review first | ClearGlass Plugin Watch | AI agent and plugin supply-chain review |

### Six pins, in order

| Pin | Repository | Source today | Why |
|---|---|---|---|
| 1 | `clearshield` | `ClearGlass-Inc./clearshield/` | Most complete: stdlib only, threat model, changelog, release checklist, fault-injection evidence |
| 2 | `clearglass-active-defense` | `ClearGlass-Inc./clearglass-active-defense/` | Shows judgment buyers pay for: evidence before action, approvals bound to a plan hash |
| 3 | `clearglass-plugin-watch` | `CG/plugin_scan/` | AI agent supply chain is a 2026 buying question |
| 4 | `actions-hardening-baseline` | `baseline-ci.yml`, `security-drift.yml`, `tools/repo_hygiene.py` | Small and reusable; shows DevSecOps practice in one screen |
| 5 | `guardian-sentinel-core` | `ClearGlass-Inc./guardian-sentinel/` (108 tests pass) | Requirement-to-test traceability for safety logic |
| 6 | `clearglass-agent-office` | `ClearGlass-Inc./clearglass-agent-office/` | Second proof for governed automation. **[INPUT NEEDED: confirm its 244 tests pass and its config holds no business data]**; leave the slot empty until then |

### Everything else

| Item | Action | One-line rationale |
|---|---|---|
| `ClearGlass-Inc.` | Strip now; after extraction rename to `clearglass-monorepo` and make it private | A staging tree, not a product; its README says the live site is not built from it **[INPUT NEEDED: confirm which repository publishes clearglassinc.com]** |
| 21 `.docx` in `tools/public_documents.json` | Private now | Each is marked "not reviewed for publication"; the one named after a business may be client material |
| "CLASSIFIED – Project AEGIS ... TOP SECRET // TS/SCI // NOFORN" page | Remove | Government classification markings on a company page read to a security buyer as a joke or an impersonation |
| Phone videos and images (`*_iOS.*`, 32 MB of video) | Private, or re-export through the site's asset pipeline | No GPS tags found; still not portfolio material |
| 21 versioned or duplicate dashboards | Private | Version sprawl looks like abandoned work |
| 77 workflow files at the top level | Private archive | They never run, and readers can't tell |
| `agent-office/` (legacy kernel) | Remove when you approve | You chose `clearglass-agent-office/` as canonical on 2026-11-08 |
| `CG` | Keep private; archive after Plugin Watch is extracted | Its other tests cannot run |
| Forks `osiris`, `ground-station`, `templates` | Delete | None of the last 30 commits in each is yours; `osiris` is a CCTV camera aggregator, a poor neighbour for a governance brand. Re-fork only to send an upstream PR |

**History keeps everything.** Deleting a file from `main` does not unpublish it. Purging it means rewriting history (`git filter-repo`) and asking GitHub Support to clear cached views. That is destructive and cannot be undone. With 0 forks, it is cheapest now. Keep a private backup and decide with counsel.

## 4. Prioritized action plan

**Quick wins: high impact, under 2 hours each**

| Action | Hours | Depends on |
|---|---|---|
| Make the 21 Word documents, the "TOP SECRET" page, phone media and versioned dashboards private | 2 | none |
| Choose one name, title and city; apply them to the GitHub bio, LinkedIn, site footer and `llms.txt` | 1 | [INPUT NEEDED: identity decision] |
| Turn on private vulnerability reporting; fix the `SECURITY.md` link; send a test message to the security mailbox | 1 | none |
| Delete the three forks | 0.25 | none |
| Rename `ClearGlass-Inc.` to drop the trailing period | 0.25 | Confirm Pages and the custom domain still work afterwards |
| Book counsel: licence, AI-authorship IP, history purge, trademark search | 1 of your time | none |

**High-leverage projects: high impact, more effort**

| Action | Hours | Depends on |
|---|---|---|
| Run `extract.sh`, review each history, push the three flagships, create their issues | 6 | Licence decision; GitHub owner (personal account or a domain-verified organization) |
| First releases: ClearShield `v1.0.0rc1`, Active Defense `v0.1.0`, Plugin Watch `v0.1.0`, each with SBOM and provenance | 3 | Version bumps in `pyproject.toml` |
| Profile README live | 1 | Flagships public |
| "Work with ClearGlass" page, schema.org markup, new `llms.txt` | 5 | Site access; offers and prices |
| 12 articles and ADRs, one a week | 36 | Flagships public |
| Weekly outreach routine | 2 a week | Flagships public |
| First sanitized case study | 4 | Written client approval |

**Defer or archive**

| Item | Why wait |
|---|---|
| `actions-hardening-baseline`, `guardian-sentinel-core`, `clearglass-agent-office` extraction | After the first three show traction; weeks 9 to 11 |
| PyPI publishing | After `1.0.0`; the names `clearshield`, `clearglass-active-defense`, `clearglass-plugin-watch` and `guardian-sentinel` were free on 2026-11-30 |
| GitHub Sponsors | B2B buyers do not sponsor; an empty Sponsors page reads worse than none |
| Product pages for Artemis IV, NEXUS, Percival OS, Conduit | No public code; remove from `llms.txt` until there is some |

## 5. Missing evidence checklist

Nothing is published until each item that blocks it is supplied.

| # | Input | Blocks |
|---|---|---|
| 1 | [INPUT NEEDED: one city: New York City (your brief), Toronto (GitHub profile) or Burlington, Ontario (`llms.txt`)] | Profile, `llms.txt`, schema.org, site footer |
| 2 | [INPUT NEEDED: one title: COO (brief) or Founder (bio)] | Same |
| 3 | [INPUT NEEDED: public name: "SIR" or your full name] | Profile, `CITATION.cff`, schema.org |
| 4 | [INPUT NEEDED: incorporation evidence for ClearGlass Inc.: jurisdiction, number, legal name] | Licence, copyright lines, `legalName` |
| 5 | [INPUT NEEDED: licence per flagship after counsel review; Apache-2.0 recommended for its explicit patent grant] | Publishing, contributions, Scorecard |
| 6 | [INPUT NEEDED: counsel's view on ownership of AI-authored code (69 of 140 commits) and whether the CLA named in `LICENSE` exists] | Licence, IP claims |
| 7 | [INPUT NEEDED: which repository or host publishes www.clearglassinc.com] | Site changes, making `ClearGlass-Inc.` private |
| 8 | [INPUT NEEDED: GitHub owner for the flagships: `ClearGla88` or a domain-verified organization] | Every repository link |
| 9 | [INPUT NEEDED: tested mailboxes: security, conduct, business contact] | `SECURITY.md`, `CONTRIBUTING.md`, CTAs |
| 10 | [INPUT NEEDED: booking link] | Every call to action |
| 11 | [INPUT NEEDED: verified LinkedIn company slug; `llms.txt` has `cleaglassinc`, which looks like a typo] | `sameAs` |
| 12 | [INPUT NEEDED: target buyers and 2 to 3 offers with prices; your brief left them as placeholders, and the drafts use its examples] | Services page, README CTAs |
| 13 | [INPUT NEEDED: response-time targets you can keep for security reports] | `SECURITY.md` |
| 14 | [INPUT NEEDED: terms-of-use review of every Plugin Watch data source] | Publishing the builder |
| 15 | [INPUT NEEDED: trademark search for ClearShield, Guardian Sentinel and Sentinel; Microsoft Sentinel and SentinelOne already hold the obvious searches] | Naming |
| 16 | [INPUT NEEDED: benchmark hardware and results run by the method in each README] | Any performance number |
| 17 | [INPUT NEEDED: written client approval for any case study, quote or logo] | Case studies |
| 18 | [INPUT NEEDED: certifications or credentials you want listed, with proof] | Nothing lists any today |
| 19 | [INPUT NEEDED: Insights > Traffic numbers for `ClearGlass-Inc.`; not readable from this session] | KPI baseline |
| 20 | [INPUT NEEDED: review of the 21 Word documents, starting with the one named after a business] | Making the monorepo clean or private |

---

# Stage 2: ready-to-paste assets and execution

## 6. Flagship repositories

### How to build them

```bash
pip install git-filter-repo
git clone https://github.com/ClearGla88/ClearGlass-Inc. cgi      # full clone, not --depth
git clone https://github.com/ClearGla88/CG cg
OWNER=<github owner> BOOKING_URL=<booking url> VERIFY=1 \
  ./github-presence/extract/extract.sh cgi cg out
```

What it does, for each flagship:

1. Clones the source again inside `out/`, so your originals are never touched.
2. Keeps only that project's history (`git filter-repo`), with original authors and dates.
3. Moves the current README to `OPERATIONS.md`. The client README from `flagships/<repo>/` becomes `README.md`.
4. Adds CI, release, Scorecard, Dependabot, `CITATION.cff`, `.gitignore`, `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md`.
5. Replaces the vulnerability-reporting section, and fixes paths that only made sense in the parent repository.
6. Commits locally. With `VERIFY=1`, it also runs the same checks CI runs.

It pushes nothing and creates no repository.

**Run on 2026-11-30:**

| Repository | Commits kept | Checks |
|---|---|---|
| clearshield | 6 | 204 passed, 2 skipped; coverage 89.2% against an 87% floor; Linux smoke PASS; installs with no dependencies; ruff clean |
| clearglass-active-defense | 2 | 119 passed; coverage 93.9% against a 92% floor; config check, demo and audit-chain check pass; ruff clean |
| clearglass-plugin-watch | 4 | 14 passed; `plugins.json` valid; ruff clean |

The table counts the extraction commit. For all three, zizmor 1.33.1 reported no findings, no README, CONTRIBUTING or SECURITY link was broken, and the working tree was clean after verification. The extraction found and fixed one real defect: Active Defense's generated `secrets/` were ignored only by the parent repository's `.gitignore`. The extracted repository now carries its own.

### 6.1 ClearShield

- **README:** `flagships/clearshield/README.md`. It covers:
  - the problem;
  - a Mermaid diagram of `cli` → config/state → collectors → report → HMAC-chained audit → off-host checkpoint;
  - a quick start that ran in 0.39 s;
  - the security model;
  - the benchmark method, with no numbers published;
  - roadmap, licence and CTA.
- **CI** (`.github/workflows/ci.yml`):
  - ruff (E9, F);
  - pytest on Python 3.10–3.13 with a coverage floor of 87%;
  - the Linux smoke test as the unprivileged runner user;
  - a no-dependency install check;
  - zizmor.
- **Release** (`release.yml`): on a signed `v*` tag. The tag must match `pyproject.toml`; the release refuses `v1.0.0rc1` while the version is `1.0.0.dev1`. It builds the sdist and wheel, a CycloneDX SBOM of a clean install, SHA-256 sums and a build-provenance attestation, then publishes a GitHub release (pre-release for rc, alpha, beta and dev).
- **Dependabot:** Actions only (there are no runtime dependencies).

**Structure after extraction**

```
clearshield/
  README.md  OPERATIONS.md  SECURITY.md  PRIVACY.md  CHANGELOG.md
  RELEASE_CHECKLIST.md  AUDIT-2026-11-19.md  CONTRIBUTING.md  CODE_OF_CONDUCT.md  CITATION.cff
  clearshield.py  clearshield_core/  clearshield.example.json  pyproject.toml
  tests/  (unit, integration, smoke/linux_smoke.py)
  .github/workflows/{ci,release,scorecard}.yml  .github/dependabot.yml
```

**Test strategy:**
- Keep the suite and the 87% floor (today 89%).
- Keep the smoke run as an unprivileged user.
- Add anonymized real `sshd` and journal fixtures (issue 3).
- For every security fix, record a fault-injection check in `RELEASE_CHECKLIST.md`: revert the fix and show the new test fails, as was done on 2026-11-19.

**Release plan:**
1. `1.0.0rc1`: bump `pyproject.toml` and `CHANGELOG.md`, then push a signed tag.
2. `1.0.0`: after the real `sshd` and journal items in `RELEASE_CHECKLIST.md` are closed.
3. PyPI via Trusted Publishing after `1.0.0`.

**Good first issues:** `issues/clearshield.md`
1. Python 3.14 in CI.
2. Exit-code table.
3. Real OpenSSH fixtures.
4. systemd unit and timer.
5. FAQ on "unreadable".
6. One test per fail-closed rule.
7. Benchmark generator.
8. `mypy --strict` on `wavfile.py`.
9. `--json` examples.
10. Checkpoint how-to.

### 6.2 ClearGlass Active Defense

- **README:** `flagships/clearglass-active-defense/README.md`. Its Mermaid diagram runs from sensors to signed ingestion, then identity, correlation, the case state machine, deterministic policy, proposal, the hash-bound approval gate, the leased executor and the mock adapter, with evidence manifests and a hash-chained audit. The quick start uses the demo (1.5 s).
- **CI** (`ci.yml`):
  - ruff with the project's own rules;
  - pytest on Python 3.11 and 3.13 with a coverage floor of 92%;
  - config validation, the loopback demo and the audit-chain check;
  - `docker compose config`;
  - pip-audit on both requirements files;
  - zizmor.
- **Image** (`image.yml`): starts by hand only. It builds the image and runs `--help` and `demo` with no network. The Dockerfile has never been built, so this stays manual until it passes once (issue 2).
- **Release** (`release.yml`): checks the tag against `pyproject.toml`, then builds a source archive and a CycloneDX SBOM of the four pinned runtime dependencies (fastapi, pydantic, PyYAML, uvicorn). It adds SHA-256 sums and an attestation, and publishes a pre-release below 1.0. It ships no wheel, because `pyproject.toml` declares no build backend.
- **Dependabot:** pip, Actions and the Docker base image.

**Test strategy:**
- Keep the 119 tests and the 92% floor.
- Add Hypothesis property tests for the approval state machine (expiry, replay, requester separation).
- Write contract tests for any future adapter, against the mock's fault-injection modes.
- Promote `image.yml` to run on every PR once it has passed.

**Release plan:**
1. `0.1.0`: the lab release.
2. `0.2.0`: PostgreSQL runtime, image built and pinned by digest.
3. `0.3.0`: one real adapter, recommend-only.

**Good first issues:** `issues/clearglass-active-defense.md`
1. Python 3.12.
2. First image build.
3. Event JSON Schema.
4. OpenAPI export.
5. Stale-DHCP scenario.
6. Expiry boundary test.
7. Policy table.
8. ATT&CK mapping.
9. Demo `--json`.
10. Honeytoken guide.

### 6.3 ClearGlass Plugin Watch

- **README:** `flagships/clearglass-plugin-watch/README.md`. Its Mermaid diagram covers the two public sources, the stdlib builder that fails closed, `plugins.json`, the page, and the derived provenance, reach and score fields. The quick start is `python3 -m http.server`. A score table lists every factor.
- **CI** (`ci.yml`): ruff (E9, F), the builder tests, a JSON validity check of the data, and zizmor. It never fetches live sources.
- **Release** (`release.yml`): `v*` tags for code and `data-YYYY-MM-DD` tags for data. Each release carries an archive, the data file, SHA-256 sums and an attestation.
- **Dependabot:** Actions only.
- **Before publishing:** [INPUT NEEDED: terms-of-use review of each source, recorded in `SOURCES.md`].

**Test strategy:**
- Keep the offline builder tests, which run against synthetic pages.
- Add a saved-sources mode so rebuilds are reproducible (issue 5).
- Add a Playwright keyboard test (issue 8) and a contrast check (issue 7).

**Release plan:** `v0.1.0` (code), then weekly `data-*` releases once the rebuild workflow (issue 10) and the terms review are done.

**Good first issues:** `issues/clearglass-plugin-watch.md`
1. SRI for d3.
2. `SOURCES.md`.
3. CSV columns.
4. Double-rename test.
5. Offline rebuild.
6. Query help panel.
7. Contrast check.
8. Keyboard test.
9. Accuracy-sample template.
10. Weekly rebuild artifact.

## 7. Profile README

`profile/README.md` has a headline, what you build, verified proof only (each figure dated), projects by pillar, writing (only URLs that resolve), and one call to action with a UTM-tagged booking link. It has no badges, no greeting and no unproven adjectives. Publish it as `README.md` in a public repository named exactly `ClearGla88`, after the flagships are public.

## 8. Credibility and content plan

### Per-repository signals

| Signal | ClearShield | Active Defense | Plugin Watch | How |
|---|---|---|---|---|
| Signed commits | To do | To do | To do | Set up SSH commit signing; add a ruleset requiring signed commits on `main` |
| SBOM | In `release.yml` | In `release.yml` | n/a (no dependencies; d3 from CDN) | First tag |
| Build provenance | In `release.yml` | In `release.yml` | In `release.yml` | First tag; verify with `gh attestation verify` |
| OpenSSF Scorecard | `scorecard.yml` | `scorecard.yml` | `scorecard.yml` | Add the badge after the first run |
| Security advisories | Turn on private reporting | Same | Same | Publish a GHSA for any fixed vulnerability, including self-found ones |
| Versioning | PEP 440, tag checked | PEP 440, tag checked | SemVer, plus `data-*` | Changelog entry per release |
| Threat model | Have (`SECURITY.md`) | Have (`SECURITY.md`, `docs/PRODUCTION_READINESS.md`) | One page needed: assets, sources, trust boundaries | |
| Branch protection | To do | To do | To do | Ruleset: PR required, CI required, no force push |
| CodeQL | To do | To do | To do | Settings → Code security → CodeQL default setup |

### 12 articles and ADRs

Publish on clearglassinc.com (canonical), link from the repository README, and link back to the repository and the release.

| # | Title | Type | Repository |
|---|---|---|---|
| 1 | Retired keys were accepted everywhere: a key-rotation bug in our audit log, and the fix | Post-mortem | clearshield |
| 2 | ADR-001: tamper-evident, not tamper-proof | ADR | clearshield |
| 3 | Following SSH logs across rotation without losing failures | Article | clearshield |
| 4 | Why the approver signs a plan hash, not a case | ADR | clearglass-active-defense |
| 5 | A decoy hit is not evidence: corroboration before containment | Article | clearglass-active-defense |
| 6 | Leases, reconciliation and an emergency stop for automated response | Article | clearglass-active-defense |
| 7 | 534 AI agent plugins, 22 worth a closer look | Research | clearglass-plugin-watch |
| 8 | Provenance classes for AI plugins: anthropic, vendored, external, unlisted | ADR | clearglass-plugin-watch |
| 9 | A reproducible data release: saved sources, checksums and provenance | Guide | clearglass-plugin-watch |
| 10 | Pin every action to a SHA: our zizmor-gated CI baseline | Guide | all three |
| 11 | SBOM and build provenance on every release, and how to verify them | Guide | all three |
| 12 | AI-assisted, human-approved: how we govern agent-written code | Article | all three |

Article 12 matters. Commit authors are public, and half the history names an AI agent. Explaining the review and approval controls turns that into evidence of governance. Hiding it does not work.

### Entity naming and schema.org

- **One form per entity.** Organization: `ClearGlass Inc.` (legal) and `ClearGlass` (brand). Retire `ClearGlassInc`, `CLEARGLASSINC` and `Clearglass`; keep `ClearGla88` as a username only. Person: [INPUT NEEDED: one name form]. Products: `ClearShield`, `ClearGlass Active Defense`, `ClearGlass Plugin Watch`.
- **schema.org:** `discoverability/schema-org.html` has `Organization`, `Person` and one `SoftwareSourceCode` per flagship. Each has `codeRepository`, `programmingLanguage`, `license` and `author`, all linked by `@id`. Put the full graph on the home page and the services page. Each product page gets the `Organization` and `Person` nodes plus its own `SoftwareSourceCode` node.
- **`sameAs`:** the same GitHub, LinkedIn company and LinkedIn person URLs in schema.org, the profile, `llms.txt` and `CITATION.cff`.

## 9. SEO, GEO and machine readability

**Naming convention:**
- Lowercase and hyphenated.
- Product name alone when it already contains "clear" (`clearshield`); otherwise prefix `clearglass-`.
- No versions, "final" or trailing punctuation in names.

| Repository | About text | Topics |
|---|---|---|
| clearshield | Local, defensive monitoring for Linux hosts: file integrity, new TCP listeners, SSH failures, HMAC-chained audit log. Detects and records; never blocks or uploads. | `file-integrity-monitoring` `host-intrusion-detection` `linux-security` `audit-log` `tamper-evident` `ssh` `python` `blue-team` `clearglass` |
| clearglass-active-defense | Lab-first deception and approval-gated containment: decoys, honeytokens, corroboration, hash-bound single-use approvals. | `deception-technology` `honeytoken` `honeypot` `incident-response` `soar` `fastapi` `python` `clearglass` |
| clearglass-plugin-watch | Supply-chain triage for AI agent plugins: code provenance, stated reach and a review queue, built from public sources. | `supply-chain-security` `ai-security` `claude` `mcp` `plugins` `osint` `risk-assessment` `clearglass` |

**Keyword targets** (volumes not measured: the Ahrefs connector failed to connect in this session; measure before you fix titles):

- file integrity monitoring linux open source
- tamper-evident audit log
- honeytoken open source
- approval workflow for automated containment
- AI agent plugin security
- MCP server security review
- GitHub Actions hardening
- SBOM and build provenance for Python

**Machine-readable files:**

- `CITATION.cff` in each flagship.
- The first README paragraph says what the project does, for whom, and what it does not do; assistants quote first paragraphs.
- `discoverability/llms.txt` replaces the site's current file. It names one location, lists only the three public projects, and has a "Not claims" section that tells assistants not to cite products without public code. `llms.txt` is a community proposal that no major search engine has said it reads. It costs nothing to keep, but it will not move rankings.

## 10. Client conversion and outreach

```mermaid
flowchart LR
    A["Article or LinkedIn post"] --> B["Flagship README"]
    B --> C["Quick start or demo<br/>under 5 minutes"]
    C --> D["Work with ClearGlass page"]
    B --> D
    B --> Q["GitHub Discussions Q&A"]
    Q --> D
    D --> E["Booking link<br/>utm_source=github, utm_campaign=repo"]
    E --> F["Discovery call"]
    F --> G["Written scope and authorization"]
    G --> H["Sanitized case study<br/>after written approval"]
    H --> A
```

- **README CTA:** each flagship ends with one sentence offering the matching engagement and a UTM-tagged booking link.
- **Discussions:** turn on in each flagship with two categories, Q&A and Show and tell. Answer within 2 business days. A good answer is often the first sales conversation.
- **Case study:** `conversion/case-study-template.md`, with a sanitization checklist. Nothing is published without written approval.
- **Services page:** `conversion/work-with-clearglass.md` has the spec (reader, sections, CTA, tracking, must-nots, definition of done) and the copy.

**Weekly outreach routine (2 hours).** Upstream projects your buyers already run, all confirmed to exist on 2026-11-30:

| Tool | Why buyers care | First contribution to aim for |
|---|---|---|
| `zizmorcore/zizmor` | GitHub Actions security | Docs or a reproduced false positive or negative from your own workflows |
| `pypa/pip-audit` | Python dependency risk | A test or docs fix from running it in your CI |
| `ossf/scorecard` | Supply-chain posture scoring | A check-documentation improvement found while raising your own score |
| `CycloneDX/cyclonedx-python` | SBOM generation | A reproducible issue from your release workflow |
| `SigmaHQ/sigma` | Detection content | A rule or rule fix related to Active Defense's detections |

Each week:

1. Make one upstream contribution. Read the project's CONTRIBUTING file and AI-contribution policy first.
2. Write two substantive comments on issues in those projects.
3. Send three plain-text messages to named people at target accounts, each pointing to one article or README section relevant to their problem.
4. Write one post summarizing the week's article.

## 11. 90-day roadmap and KPIs

Owners: **You**; **Counsel**; **Eng** (AI-assisted engineering; you review and approve every merge).

| Week | Milestone | Owner | Dependencies | Est. hours | Key risk |
|---|---|---|---|---|---|
| 1 (Dec 1-7) | Public repo stripped; forks deleted; private reporting on; identity chosen; counsel briefed | You, Counsel | none | 6 | Removed files remain in history until purged |
| 2 (Dec 8-14) | Profile, bio and LinkedIn aligned; GitHub owner decided (organization with verified domain, or personal) | You | Week 1 identity | 3 | DNS access for domain verification |
| 3 (Dec 15-21) | `extract.sh` run; histories reviewed; ClearShield pushed (private until the licence is decided) | You, Eng | Licence answer | 4 | Licence slips; keep repositories private until it lands |
| 4 (Dec 22-28) | ClearShield `v1.0.0rc1` released; 10 issues filed; Discussions on | Eng, You | Week 3 | 3 | Holiday week |
| 5 (Dec 29-Jan 4) | Active Defense pushed; `image.yml` run until green | Eng | Licence | 5 | First image build needs fixes |
| 6 (Jan 5-11) | Active Defense `v0.1.0`; article 1 | Eng, You | Week 5 | 5 | |
| 7 (Jan 12-18) | Plugin Watch terms review; pushed; `v0.1.0`; article 7 | You, Eng | Terms review | 5 | A source forbids automated collection |
| 8 (Jan 19-25) | Profile README live; "Work with ClearGlass" page, schema.org and `llms.txt` live; outreach starts | You, Eng | Site pipeline known | 7 | Site pipeline unknown |
| 9 (Jan 26-Feb 1) | `actions-hardening-baseline` published; article 10; first upstream PR | Eng, You | none | 6 | Slow upstream review |
| 10 (Feb 2-8) | `guardian-sentinel-core` published; article 4; first case-study draft to a client | Eng, You | Client willing | 6 | No client approves |
| 11 (Feb 9-15) | Rulesets with signed commits; CodeQL; three weakest Scorecard checks fixed; article 2 | Eng | Scorecard results | 4 | Single-maintainer checks stay low |
| 12 (Feb 16-22) | Outreach sprint: 2 upstream PRs, 10 targeted messages; article 5 | You | Repositories public | 5 | |
| 13 (Feb 23-28) | KPI review; next quarter planned | You | KPI log | 2 | |
| | **Total** | | | **61** | |

Articles 3, 6, 8, 9, 11 and 12 run in weeks 14 to 19.

| Metric | Measurement method | Baseline 2026-11-30 | 30-day | 60-day | 90-day |
|---|---|---|---|---|---|
| Stars, sum across flagships | Repository pages, recorded every Monday | 1 (`ClearGlass-Inc.`) | 5 | 20 | 50 |
| Forks, sum across flagships | Repository pages | 0 | 1 | 3 | 8 |
| Unique cloners, 14-day sum | Insights → Traffic; GitHub keeps 14 days, so record weekly | `CG` 1; [INPUT NEEDED: `ClearGlass-Inc.`] | 10 | 25 | 50 |
| Unique visitors, 14-day sum | Insights → Traffic, weekly | `CG` 0; [INPUT NEEDED: `ClearGlass-Inc.`] | 50 | 150 | 300 |
| Releases, cumulative | Releases pages | 0 confirmed (1 tag) | 1 | 3 | 5 |
| Days since last release, per flagship | Releases pages | n/a | ≤ 30 | ≤ 30 | ≤ 30 |
| External PRs and issues (not you, not bots) | Search `-author:ClearGla88 -author:app/dependabot` | 0 | 0 | 2 | 5 |
| Profile followers | Profile page | 0 | 10 | 25 | 50 |
| Inbound inquiries attributed to GitHub or articles | UTM values on bookings plus "How did you find us?" | not tracked | 1 | 3 | 5 |
| Discovery calls | Booking tool | not tracked | 0 | 1 | 3 |

These are targets, not forecasts. On a base this small, one well-placed article moves the numbers more than any setting.

---

## Appendix A: risks you did not ask about

- **A repository name ending in a period breaks shared links.** Rename `ClearGlass-Inc.`.
- **AI-assisted reviews are not audits.** ClearShield's 2026-11-19 review was done by an AI assistant, and its README says so. Never sell any of this as "audited" or "independently verified".
- **The old monorepo history is public.** Extraction keeps each flagship's history clean, but the original repository still holds every file it ever had until you purge or privatize it.
- **Generic names are hard to rank.** "Sentinel" and "Guardian" compete with large vendors. Get the trademark search before investing in those names.

## Appendix B: verification log

All runs on 2026-11-30 in a Linux container with Python 3.13.18.

| Check | Method | Result |
|---|---|---|
| Profile | https://github.com/ClearGla88 | Name Desmond Otieno; location Toronto, Canada; 0 followers; 1 pin; 4 public repositories; no profile README |
| Repositories | Session repository list | `ClearGlass-Inc.` (public), `CG` (private), forks `osiris`, `ground-station`, `templates` |
| Forks | `git log`, last 30 commits each | No commits by you |
| `ClearGlass-Inc.` at `4a45f6d` | `git ls-files`, `du` | 1,067 files; 470 at top level; 83 YAML there, 77 of them workflows; 160 HTML, 21 versioned or duplicate; 21 `.docx`; 70 MB working tree; 32 MB of video |
| Office-document allowlist | `tools/public_documents.json` | 21 entries, each "Listed so CI stays green; not reviewed for publication" |
| Authorship | `git log --format=%an` | 140 commits: Claude 69, Desmond Otieno 63, dependabot 3, Copilot 2, ClearGla88 2, ClearGlass 1 |
| Secrets and metadata | Pattern grep for common key formats; Pillow EXIF; `ffprobe` | No credentials (one false positive: a scanner's regex); no GPS or location tags |
| Unreachable links | `git ls-remote` | `ClearGlassInc/ClearGlassInc.github.io` and `ClearGla88/ClearGla88` not publicly reachable |
| Extraction | `extract.sh` with `VERIFY=1` | See the table in section 6; zizmor no findings; 0 broken links; clean trees |
| Release dry runs | Steps from each `release.yml` | ClearShield tag check accepts a match and refuses a mismatch; Active Defense archive and CycloneDX 1.6 SBOM with 4 components; Plugin Watch archive, data file, checksums |
| Action pins | `git ls-remote --tags` | checkout v7.0.1, setup-python v7.1.0, upload-artifact v7.0.2, download-artifact v8.0.2, attest-build-provenance v4.2.2, codeql-action v4.39.5, scorecard-action v2.6.0 |
| PyPI names | `pypi.org/pypi/<name>/json` | `clearshield`, `clearglass-active-defense`, `clearglass-plugin-watch`, `guardian-sentinel`: 404 (available) |
| Upstream targets | `git ls-remote` | zizmor, pip-audit, scorecard, cyclonedx-python and sigma all exist |
