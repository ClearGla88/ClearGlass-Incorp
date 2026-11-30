# GitHub presence playbook: ClearGla88 and ClearGlass

Prepared 2026-11-30. Every fact below was checked on that date against the repositories, the public profile page and local test runs. The commands are in [Appendix: verification log](#appendix-verification-log). Anything not verified is marked **[VERIFY]**, **[DECISION REQUIRED]** or **[COUNSEL]**.

Files in this folder:

| File | Use |
|---|---|
| `profile/README.md` | Profile README for a public repository named `ClearGla88` |
| `flagships/*/README.md` | Client-facing READMEs for the three flagship repositories |
| `templates/SECURITY.md`, `templates/CONTRIBUTING.md`, `templates/CITATION.cff` | Copy into each flagship |
| `templates/.github/workflows/ci.yml`, `release.yml`, `scorecard.yml`, `templates/.github/dependabot.yml` | CI, signed-provenance releases, OpenSSF Scorecard, update policy. zizmor 1.33.1 reports no findings on all three workflows |
| `conversion/work-with-clearglass.md` | Services page copy plus schema.org JSON-LD |
| `conversion/case-study-template.md` | Sanitized case study template with an approval checklist |
| `discoverability/llms.txt` | Replacement for the site's `llms.txt` |

---

## 1. Executive summary

1. **The engineering is better than the profile shows.** Four components pass their tests today: ClearShield (204 passed, 89% line coverage), Active Defense (119 passed, 94%), Guardian Sentinel core (108 passed) and Plugin Watch (14 passed). The CI pins every action to a commit SHA and runs zizmor. That evidence sits inside a 1,046-file, 119 MB repository with 471 files at the root, behind a profile with 0 followers, 1 pin and no profile README.
2. **What is public now costs you more than what is missing.** The public `ClearGlass-Inc.` tree holds 23 Word documents (SOWs, a lender-readiness audit, business plans, sales kits), three phone videos, 21 versioned or duplicate dashboard pages, and a page headed "TOP SECRET // TS/SCI // NOFORN // EYES ONLY". A security buyer who opens it leaves. A pattern scan for common key formats found no credentials, and the images and videos carry no GPS tags.
3. **Your identity does not match across sources.** Your brief says New York City, the GitHub profile says Toronto, and `llms.txt` says Burlington, Ontario. The brief says COO; the GitHub bio says Founder. `llms.txt` links `github.com/ClearGlassInc`, and `SECURITY.md` sends reports to `ClearGlassInc/ClearGlassInc.github.io`; neither is publicly reachable. Search engines and AI assistants will repeat whichever version they find.
4. **The licence blocks the community half of this plan.** The public repository is "All Rights Reserved". Outside contributors, good first issues and a strong Scorecard all depend on an open-source licence. 64 of the repository's 132 commits are authored by an AI agent, which raises an IP ownership question counsel should answer before you relicense anything.
5. **The plan:** extract three flagships into clean repositories with SBOM and build-provenance releases, publish the profile README, ship 12 articles tied to code, and run a weekly outreach routine. That is about 80 hours over 13 weeks. A realistic day-90 result is 50 stars, 5 releases and 3 to 5 inbound inquiries. Clients will come from outreach that points at the repositories, not from stars.

---

## 2. Audit scorecard

Scope: `ClearGla88` profile; `ClearGla88/ClearGlass-Inc.` (public, pinned, the only original public repository); `ClearGla88/CG` (private); forks `osiris`, `ground-station`, `templates`. Score 1 (absent or harmful) to 5 (exemplary). Rank = client impact, 1 highest.

| Rank | Item | Score | Evidence (2026-11-30) |
|---|---|---|---|
| 1 | Repository contents and structure | 1 | `ClearGlass-Inc.`: 471 files at the root, including 77 workflow files that never run, 161 HTML files, 23 `.docx`, 3 phone videos (10 to 11 MB each), duplicates such as `index (1).html` and `NEXUS-v12-FINAL.html` |
| 2 | Licence | 1 | Public repository under "CLEARGLASSINC PROPRIETARY SOFTWARE LICENSE ... All Rights Reserved". `CG` has an MIT `LICENSE` but file headers that say "Proprietary and confidential" |
| 3 | Profile README | 1 | None shown on the profile page; no public `ClearGla88/ClearGla88` repository |
| 4 | Pinned repositories | 1 | One pin: `ClearGlass-Inc.` |
| 5 | SECURITY.md | 2 | Present, but its private-report link targets `ClearGlassInc/ClearGlassInc.github.io`, which is not publicly reachable. It promises acknowledgement within 1 business day |
| 6 | Repository naming and descriptions | 1 | `ClearGlass-Inc.` ends in a period. GitHub-Flavored Markdown's autolink rules drop a trailing period, so most pasted links to it resolve to a 404. Its description spans six subjects including critical minerals. `CG` has no description |
| 7 | READMEs | 2 root / 4 subprojects | The root README is honest but opens with what is missing. ClearShield, Active Defense and Guardian Sentinel READMEs have capability tables that say what is and is not verified, which is rare and worth showcasing |
| 8 | Tests and coverage | 3 | Verified today: ClearShield 204 passed, 2 skipped, 89%; Active Defense 119 passed, 94%; Guardian Sentinel 108 passed; Plugin Watch 14 passed. No coverage reporting in CI. `CG`'s 134 test modules cannot run (their modules are missing) |
| 9 | Releases and changelogs | 1 | One tag (`v0.1.0-alpha.1`) on `ClearGlass-Inc.`, no release count shown; `CG` has none. ClearShield keeps a changelog but is unreleased |
| 10 | CI/CD | 4 active / 2 overall | 10 active workflows: SHA-pinned actions, `contents: read`, credentials not persisted, zizmor gate, weekly pip-audit, npm audit and cargo audit. The 77 workflow files at the root never run and confuse readers |
| 11 | Dependabot and CodeQL | 2 | 3 commits by `dependabot[bot]` show security updates ran at some point. No `dependabot.yml`, no CodeQL |
| 12 | Contribution guides | 2 | `CONTRIBUTING.md`, Code of Conduct, `CODEOWNERS` and 5 issue templates exist, but the licence permits forking only to send a pull request under a CLA that is not in the repository **[VERIFY]** |
| 13 | Commit quality | 2 | Of 132 commits: 12 "Add files via upload" and 39 merge commits. Authors: Claude 64, Desmond Otieno 60, dependabot 3, Copilot 2, ClearGla88 2, ClearGlass 1. Commits authored in the GitHub web UI are signed by GitHub; agent commits are unsigned |
| 14 | Topics | 1 | None on either repository |
| 15 | Issue and PR hygiene | 3 | 39 pull requests, 30 branches (many stale), no outside contributors |
| 16 | Contribution graph | n/a | Not visible in the fetched profile page |

---

## 3. Prioritized action list (impact vs effort)

| # | Action | Impact | Effort | Depends on |
|---|---|---|---|---|
| P0-1 | Take the `.docx` files, phone videos, the "TOP SECRET" page and versioned dashboard copies out of the public tree | Very high | 2 h | none |
| P0-2 | Pick one name, one title and one city. Apply them to the GitHub bio, LinkedIn, `llms.txt` and site footer | Very high | 1 h | your decision |
| P0-3 | Fix `SECURITY.md`: turn on private vulnerability reporting, point the link at the real repository, confirm `security@` receives mail, set realistic response targets | High | 1 h | none |
| P0-4 | Delete the three forks (no commits of yours in the last 30 of each) | Medium | 15 min | none |
| P0-5 | Publish the profile README | High | 2 h | P0-2 |
| P0-6 | Brief counsel on licence and IP ownership (see Missing evidence 4 to 6) | Very high | 1 h of yours | none |
| P1-1 | Extract ClearShield with history, add templates, release `v1.0.0rc1` with SBOM and provenance | Very high | 12 h | P0-6 |
| P1-2 | Extract Active Defense, build its image in CI, release `v0.1.0` | High | 14 h | P0-6 |
| P1-3 | Extract Plugin Watch after a terms-of-use check on its sources | High | 8 h | source review |
| P1-4 | Descriptions, topics, `CITATION.cff`, Scorecard on all three | Medium | 3 h | P1-1 to P1-3 |
| P1-5 | Rename `ClearGlass-Inc.` (no trailing period) and make it private once you confirm it does not publish the live site | High | 1 h | Missing evidence 7 |
| P2-1 | 12 articles and ADRs, one every week from week 6 | High | 30 h | P1 repos public |
| P2-2 | "Work with ClearGlass" page with JSON-LD; replace `llms.txt` | High | 4 h | site access |
| P2-3 | Weekly outreach routine | Very high | 2 h per week | P1 repos public |
| P2-4 | First sanitized case study | Very high | 4 h | written client approval |

---

## 4. Positioning

**One line:** ClearGlass builds security and automation tools that prove what they claim: tested, approval-gated, and auditable down to the record.

**Tagline:** CLEARGLASS: See Through Everything.

| Pillar | Meaning for a buyer | Repositories |
|---|---|---|
| Verifiable defense | Detection and records you can defend in an incident review | ClearShield, Active Defense |
| Governed automation | Automation that cannot take a consequential action without a human approval bound to the exact plan | Active Defense (approvals), Agent Office **[VERIFY before publishing]** |
| Supply-chain and investigative intelligence | Know what your software and AI agents can reach, and what to review first | Plugin Watch, Sentinel Workspace **[VERIFY]** |

### Six pins, in order

| Pin | Repository | Source today | Why |
|---|---|---|---|
| 1 | `clearshield` | `ClearGlass-Inc./clearshield/` | Most complete: stdlib only, 204 tests, threat model, changelog, release checklist |
| 2 | `clearglass-active-defense` | `ClearGlass-Inc./clearglass-active-defense/` | Shows judgment: evidence before action, hash-bound approvals |
| 3 | `clearglass-plugin-watch` | `CG/plugin_scan/` | Timely: AI agent plugin supply chain |
| 4 | `actions-hardening-baseline` | `baseline-ci.yml`, `security-drift.yml`, `tools/repo_hygiene.py` | Small, reusable, directly demonstrates DevSecOps |
| 5 | `guardian-sentinel-core` | `ClearGlass-Inc./guardian-sentinel/` | Requirement-to-test traceability for safety logic |
| 6 | `clearglass-agent-office` | `ClearGlass-Inc./clearglass-agent-office/` | Governed automation pillar. Pin only after its 244 tests are verified and its config is checked for business data |

### Archive, merge, make private, delete

| Item | Action | Reason |
|---|---|---|
| `ClearGlass-Inc.` | Strip now (P0-1); after extraction rename to `clearglass-monorepo` and make it private | It is a staging dump, not a product. Confirm first that it does not publish the live site (its own README says the live site is not built from it) |
| 23 `.docx` (SOWs, lender audit, business plans, sales kits) | Private now | Commercial terms and financial positioning do not belong in public |
| "CLASSIFIED – Project AEGIS ... TOP SECRET // TS/SCI // NOFORN" | Remove from public | Government classification markings on a company page read to a security buyer as either a joke or an impersonation. If you want to know whether it creates any legal exposure, ask counsel **[COUNSEL]** |
| Phone media (`*_iOS.MP4`, `*_iOS.jpg/png/webp`) | Private, or re-export through the website asset pipeline | 32 MB of video; no location tags found |
| 21 versioned or duplicate dashboards (`NEXUS-v3`, `v12-FINAL`, `omega-v9`, `prometheus-v10`, `century-v5` to `v7`, `(1)` copies) | Private | Version sprawl reads as abandoned work |
| 77 workflow files at the root | Private archive | They never run; readers cannot tell |
| `agent-office/` (legacy kernel) | Remove once you approve | You chose `clearglass-agent-office/` as canonical on 2026-11-08 |
| `CG` | Keep private, move `plugin_scan/` out, then archive | Its tests cannot run without missing modules |
| Forks `osiris`, `ground-station`, `templates` | Delete | No commits of yours. `osiris` is a CCTV camera aggregator, which sits badly next to a governance brand. Re-fork only when you open an upstream pull request |

**Git history keeps everything.** Removing files from `main` does not unpublish them: every past commit is still public. With 0 forks, now is the cheapest time to rewrite history (`git filter-repo`) and ask GitHub Support to purge cached views. That is destructive and cannot be undone. Decide with counsel, and keep a private backup first.

---

## 5. Flagship repositories

The READMEs are in `flagships/`. Each one covers the problem, a Mermaid architecture diagram, a quick start, the security model, benchmark methodology (no numbers are published until measured), roadmap and licence. Both quick starts were run on 2026-11-30: ClearShield init through tamper detection and verify took 0.39 s; the Active Defense demo took 1.5 s.

**Extraction method (all three):** keep history and authorship, so provenance stays verifiable.

```bash
git clone https://github.com/ClearGla88/ClearGlass-Inc. src && cd src
git filter-repo --subdirectory-filter clearshield     # pip install git-filter-repo
# review the history for anything sensitive before pushing anywhere
git remote add origin https://github.com/<OWNER>/clearshield.git
git push -u origin main
```

### 5.1 ClearShield

**Structure**

```
clearshield/
  clearshield_core/        package (stdlib only)
  clearshield.py           entry point
  tests/                   unit, integration, smoke/linux_smoke.py
  docs/benchmarks/         generator script, raw CSV (once measured)
  contrib/systemd/         unit and timer examples
  .github/workflows/       ci.yml, release.yml, scorecard.yml (+ existing Linux smoke job)
  .github/dependabot.yml
  README.md SECURITY.md PRIVACY.md CHANGELOG.md RELEASE_CHECKLIST.md
  CONTRIBUTING.md CODE_OF_CONDUCT.md CITATION.cff LICENSE
```

**Test strategy:** keep the current unit and integration suite; fail CI if line coverage drops below 87% (today 89%); keep the Linux smoke run as root and as an unprivileged user; add anonymized real `sshd` and journal fixtures; for every security fix, keep the fault-injection record (revert the fix, show the test fails) in `RELEASE_CHECKLIST.md`, as was done on 2026-11-19.

**CI:** `templates/.github/workflows/ci.yml` with `PACKAGE_DIR: clearshield_core`, plus the existing Linux smoke job from `clearshield-ci.yml`.

**Release plan:** PEP 440 versions (`1.0.0rc1`, `1.0.0`), signed tags, `release.yml` attaches sdist, wheel, CycloneDX SBOM and a build-provenance attestation. The SBOM step was dry-run on the ClearShield wheel today and produced a valid CycloneDX 1.6 document. PyPI publishing with Trusted Publishing comes after `1.0.0`; the name `clearshield` was free on PyPI on 2026-11-30.

**Good first issues**

1. Add Python 3.14 to the CI matrix and fix anything it breaks.
2. Document the exit codes (`EXIT_OK`, `EXIT_FINDINGS`, `EXIT_INTEGRITY`, `EXIT_ERROR`) in the README with one example each.
3. Add anonymized real OpenSSH log samples from Ubuntu 24.04 and Rocky 9, including the `sshd-session` program name, as fixtures.
4. Add `contrib/systemd/` unit and timer examples that run `scan` as an unprivileged user.
5. Add a FAQ entry: why an unreadable file is reported as `unreadable`, never as changed.
6. Check each fail-closed rule in SECURITY.md "Trust boundaries" against the tests and add a test for any rule without one.
7. Add the fixed-seed benchmark data generator described in the README (no published numbers).
8. Add type hints to `wavfile.py` and run `mypy --strict` on it in CI.
9. Add examples of `--json` output to the docs.
10. Add a `checkpoint` how-to: storing the chain head off the host and verifying against it.

### 5.2 ClearGlass Active Defense

**Structure:** keep the current layout (`active_defense/`, `playbooks/`, `rules/`, `config/`, `deploy/`, `docs/`, `tests/`, `Dockerfile`, `docker-compose.yml`) and add the templates.

**Test strategy:** keep the 119 tests and the end-to-end loopback demo as a CI job; coverage gate at 92% (today 94%); build the Docker image in CI and run the demo inside it; property-based tests for the approval state machine (expiry boundaries, replay, requester separation) with Hypothesis; contract tests for any future adapter against the mock's fault-injection modes.

**CI:** `ci.yml` with `PACKAGE_DIR: active_defense` and Python 3.11 to 3.13, plus `docker compose config` and an image build job.

**Release plan:** `0.1.0` (lab), `0.2.0` (PostgreSQL runtime), `0.3.0` (first real adapter in recommend-only mode). Each release ships an SBOM and, once the image is built, an image digest with its own attestation.

**Good first issues**

1. Add Python 3.12 to the CI matrix (today 3.11 and 3.13).
2. Build the Docker image in CI and run `defense.py demo` inside it.
3. Export the normalized event model as JSON Schema into `docs/`.
4. Export the FastAPI OpenAPI document into `docs/` in CI and fail if it changes without a commit.
5. Add a benign synthetic scenario for a stale DHCP lease to `simulate.py`, with a test.
6. Add a boundary test: an approval used exactly at its expiry time is refused.
7. Document the 12 policy checks in one table that links to the code.
8. Map each rule in `rules/detections.yaml` to a MITRE ATT&CK technique ID in the docs.
9. Add a `--json` option to the demo so its output can be used in docs and tests.
10. Write a honeytoken format guide with examples, stating that only fingerprints are stored.

### 5.3 ClearGlass Plugin Watch

**Structure**

```
clearglass-plugin-watch/
  build_data.py  index.html  plugins.json
  tests/test_plugin_scan.py
  SOURCES.md                 terms-of-use notes per source
  docs/scoring.md            the review score, factor by factor
  .github/workflows/         ci.yml, scorecard.yml, rebuild.yml (weekly, opens a PR)
```

**Test strategy:** keep the 14 tests; add fixture copies of each source so the builder is tested offline; a snapshot test on derived fields for 20 fixed plugins; an accessibility check on the page with Playwright and axe.

**Release plan:** date-stamped data releases (`data-2026-12-07`) attach `plugins.json` and a diff against the previous release; code releases use SemVer.

**Before publishing:** read the terms of use of claude.com and the marketplace repositories and record the result in `SOURCES.md` **[VERIFY]**.

**Good first issues**

1. Add a Subresource Integrity attribute to the d3 script tag (none today).
2. Write `SOURCES.md` with each source's URL and terms-of-use note.
3. Document the "Copy CSV" columns.
4. Add a test for a plugin renamed twice in the `renames` map.
5. Add an offline mode to `build_data.py` that rebuilds from saved source files.
6. Add a help panel listing the query syntax (`cap:`, `pv:`, `maker:`, `score>=`).
7. Check the lens colours against WCAG AA contrast in both themes.
8. Add keyboard navigation tests for the query bar (`/` to focus).
9. Add a CSV template for the hand-labelled reach accuracy sample.
10. Add a weekly rebuild workflow that opens a pull request with the data diff.

---

## 6. Profile README

Draft: `profile/README.md`. It uses only verified numbers, carries no badges or icons, and ends with a booking link. Publish it by creating a public repository named exactly `ClearGla88`.

---

## 7. Credibility signals

| Signal | ClearShield | Active Defense | Plugin Watch | How |
|---|---|---|---|---|
| Signed commits | Missing | Missing | Missing | Set up SSH signing locally; ruleset "Require signed commits" on `main` |
| SBOM | Missing | Missing | n/a (no deps) | `release.yml` |
| Build provenance | Missing | Missing | Missing | `release.yml` (`attest-build-provenance`) |
| OpenSSF Scorecard | Missing | Missing | Missing | `scorecard.yml`; badge in README after the first run |
| Private vulnerability reporting | Missing | Missing | Missing | Settings, Security, enable |
| Security advisories | none yet | none yet | none yet | Publish a GHSA for any fixed vulnerability, even a self-found one |
| Versioning | PEP 440 in use | PEP 440 in use | Missing | Changelog plus signed tags |
| Threat model | Have (`SECURITY.md`) | Have (`SECURITY.md`, `PRODUCTION_READINESS.md`) | Missing | One page: assets, sources, trust boundaries |
| Branch protection | [VERIFY] | [VERIFY] | [VERIFY] | Ruleset: PR required, status checks required, no force push |
| Domain-verified organization | Missing | Missing | Missing | Create or reclaim a GitHub organization and verify `clearglassinc.com`; the org page then shows "Verified" |

### Writing plan: 12 articles and ADRs

Publish on clearglassinc.com (canonical URL), link from the repository README, and link back to the repository and release.

| # | Title | Type | Repository | Target query |
|---|---|---|---|---|
| 1 | Retired keys were accepted everywhere: a key-rotation bug in our audit log, and the fix | Post-mortem | clearshield | tamper-evident audit log key rotation |
| 2 | ADR-001: tamper-evident, not tamper-proof | ADR | clearshield | HMAC chained log |
| 3 | Following SSH logs across rotation without losing failures | Article | clearshield | parse auth.log rotation |
| 4 | Why the approver signs a plan hash, not a case | ADR | active-defense | approval workflow automated containment |
| 5 | A decoy hit is not evidence: corroboration before containment | Article | active-defense | honeytoken deception open source |
| 6 | Leases, reconciliation and a kill switch for automated response | Article | active-defense | SOAR safety controls |
| 7 | 534 AI agent plugins, 22 worth a closer look: triage by provenance and reach | Research | plugin-watch | AI agent plugin security |
| 8 | Provenance classes for AI plugins: anthropic, vendored, external, unlisted | ADR | plugin-watch | AI supply chain risk |
| 9 | Pin every action to a SHA: a zizmor-gated CI baseline | Guide | actions-hardening-baseline | GitHub Actions hardening |
| 10 | Weekly advisory drift: catching CVEs published after merge | Guide | actions-hardening-baseline | pip-audit scheduled workflow |
| 11 | SPECIFIED, VERIFIED, VALIDATED, ACTIVE: capability states that stop overclaiming | Article | guardian-sentinel-core | safety requirements traceability |
| 12 | AI-assisted, human-approved: how we govern agent-written code | Article | all | AI coding governance |

Article 12 deals with AI authorship directly. Commit author data is public, and half the commits name an AI agent, so explaining the review and approval controls makes that a strength. Hiding it does not work.

### Cross-linking and entity naming

- **One form for each entity, everywhere.** Organization: `ClearGlass Inc.` (legal) and `ClearGlass` (brand). Retire `ClearGlassInc`, `CLEARGLASSINC`, `Clearglass` and `ClearGla88` as names (the last stays only as a username). Person: one full name. Products: `ClearShield`, `ClearGlass Active Defense`, `ClearGlass Plugin Watch`, `Guardian Sentinel`.
- **Stop advertising products without public code.** `llms.txt` names Artemis IV, Guardian, Sentinel, Conduit, NEXUS and Percival OS. AI assistants will cite those claims; none of them has a public repository with tests. List only what someone can inspect.
- **Link loop:** article (canonical on the site) → repository README → release → "Work with ClearGlass" → booking link with UTM. Site product page → repository, with `SoftwareSourceCode` JSON-LD (`conversion/work-with-clearglass.md`).
- **`sameAs`:** the same GitHub, LinkedIn company and LinkedIn person URLs in the site JSON-LD, the GitHub profile, `llms.txt` and `CITATION.cff`.

---

## 8. Discoverability (SEO and GEO)

**Naming convention:** lowercase, hyphenated; product name first when it already contains "clear" (`clearshield`), otherwise prefix `clearglass-`; no version numbers or "final" in names; no trailing punctuation. GitHub topics are lowercase and hyphenated, at most 20.

| Repository | About text | Topics |
|---|---|---|
| clearshield | Local, defensive monitoring for Linux hosts: file integrity, new TCP listeners, SSH failures, HMAC-chained audit log. Detects and records; never blocks or uploads. | `file-integrity-monitoring`, `host-intrusion-detection`, `linux-security`, `audit-log`, `tamper-evident`, `ssh`, `python`, `blue-team`, `clearglass` |
| clearglass-active-defense | Lab-first deception and approval-gated containment: decoys, honeytokens, corroboration, hash-bound single-use approvals. | `deception-technology`, `honeytoken`, `honeypot`, `incident-response`, `soar`, `fastapi`, `zero-trust`, `python`, `clearglass` |
| clearglass-plugin-watch | Supply-chain triage for AI agent plugins: code provenance, stated reach and a review queue, built from public sources. | `supply-chain-security`, `ai-security`, `claude`, `mcp`, `plugins`, `osint`, `risk-assessment`, `d3`, `clearglass` |
| actions-hardening-baseline | Hardened GitHub Actions baseline: SHA-pinned actions, read-only tokens, zizmor gate, weekly advisory checks. | `github-actions`, `devsecops`, `supply-chain-security`, `zizmor`, `ci-cd`, `clearglass` |

**Keyword targets:** the target queries in the writing plan above. Search volumes were not measured: the Ahrefs connector failed to connect in this session. Measure before you commit to titles.

**Machine-readable summaries:**

- `CITATION.cff` in every flagship. GitHub shows "Cite this repository", and crawlers read it as structured metadata.
- The README's first paragraph says what the project does, for whom, and what it does not do. Assistants quote first paragraphs.
- `discoverability/llms.txt` replaces the site's current file: one location, real links, open-source projects first, and a "Not claims" section. `llms.txt` is a community proposal, and no major search engine has said it uses it. It is cheap to keep, but do not expect it to change rankings.
- JSON-LD on the site (`conversion/work-with-clearglass.md`).

---

## 9. Client conversion

```mermaid
flowchart LR
    A["Article or LinkedIn post"] --> B["Repository README"]
    B --> C["Quick start or demo<br/>(under 5 minutes)"]
    C --> D["Work with ClearGlass"]
    B --> D
    D --> E["Booking link<br/>?utm_source=github&utm_campaign=repo-name"]
    E --> F["Discovery call"]
    F --> G["Written scope and authorization"]
```

- **README call to action:** every flagship ends with one sentence offering the matching service, plus a booking link tagged with the repository name, so you can see which repository produced the call.
- **Discussions:** turn on in each flagship with two categories, Q&A and Show and tell. Answer within 2 business days. Leave Sponsors off for now: B2B buyers do not sponsor, and an empty Sponsors page looks worse than none.
- **Case studies:** `conversion/case-study-template.md`. None can be published until a client approves the text in writing.
- **Services page:** `conversion/work-with-clearglass.md`.

**Weekly outreach routine (2 hours):**

1. One upstream contribution to a tool your buyers already run: `zizmorcore/zizmor`, `pypa/pip-audit`, `ossf/scorecard`, `CycloneDX/cyclonedx-python` or `SigmaHQ/sigma` (all confirmed to exist). Start with docs, tests or a reproduced bug. Read each project's CONTRIBUTING and AI policy first.
2. Two substantive comments on issues in those projects or in tools your target clients use.
3. Three plain-text direct messages to named people at target accounts, each pointing to one specific article or repository section that bears on their problem. No attachments, no templates that read like templates.
4. One LinkedIn post that summarizes the week's article with a link.

---

## 10. 90-day roadmap (2026-12-01 to 2027-02-28)

Owners: **You**; **Counsel**; **Eng** (AI-assisted engineering sessions; you review and approve every merge).

| Week | Dates | Work | Owner | Depends on | Hours | Risk |
|---|---|---|---|---|---|---|
| 1 | Dec 1-7 | P0-1 to P0-4; turn on private vulnerability reporting; brief counsel | You | none | 6 | History still holds removed files |
| 2 | Dec 8-14 | Profile README live; GitHub organization decision and domain verification; bio and LinkedIn aligned | You | Week 1 identity decision | 5 | DNS access |
| 3 | Dec 15-21 | Extract ClearShield with history; add templates; review history for sensitive content | Eng, You | Counsel licence answer | 8 | Licence undecided: keep the repository private until it is decided |
| 4 | Dec 22-28 | ClearShield `v1.0.0rc1`: SBOM, provenance, 10 issues, Discussions on | Eng, You | Week 3 | 4 | Holiday week; slip is acceptable |
| 5 | Dec 29-Jan 4 | Extract Active Defense; image build in CI | Eng | Licence | 8 | First image build may fail |
| 6 | Jan 5-11 | Active Defense `v0.1.0`; article 1 | Eng, You | Week 5 | 6 | |
| 7 | Jan 12-18 | Plugin Watch: source terms review, SRI, `SOURCES.md`, extraction | You, Eng | ToS review | 6 | A source forbids automated collection |
| 8 | Jan 19-25 | Plugin Watch release; article 7; "Work with ClearGlass" page and JSON-LD; new `llms.txt` live | You, Eng | Knowing which repository publishes the site | 7 | Site pipeline unknown |
| 9 | Jan 26-Feb 1 | `actions-hardening-baseline`; article 9; first upstream PR | Eng, You | none | 7 | Upstream review is slow |
| 10 | Feb 2-8 | `guardian-sentinel-core` extraction; article 4; first case study draft | Eng, You | Client approval for the case study | 7 | No client approves |
| 11 | Feb 9-15 | Fix the three lowest Scorecard checks; rulesets with required signed commits; article 2 | Eng | Scorecard results | 5 | Single-maintainer checks stay low |
| 12 | Feb 16-22 | Outreach sprint: 2 upstream PRs, 10 targeted messages; article 5 | You | Repositories public | 6 | |
| 13 | Feb 23-28 | Review KPIs against targets; prune; plan next quarter | You | KPI log | 3 | |
| | | **Total** | | | **78** | |

Articles 3, 6, 8, 10, 11 and 12 fall into weeks 14 to 19 at one per week.

---

## 11. KPI dashboard

These are targets, not forecasts. The baseline is very small, so a single good post can move these numbers more than any setting.

| Metric | Baseline 2026-11-30 | Day 30 | Day 60 | Day 90 | How it is measured |
|---|---|---|---|---|---|
| Profile followers | 0 | 10 | 25 | 50 | Profile page, every Monday |
| Public original repositories (not forks) | 1 | 2 | 4 | 5 | Profile page |
| Stars across flagships | 1 (`ClearGlass-Inc.`) | 5 | 20 | 50 | Repository pages, every Monday |
| Forks across flagships | 0 | 1 | 3 | 8 | Repository pages |
| Unique visitors, 14-day, summed across flagships | Not readable from this session for `ClearGlass-Inc.` [VERIFY in Insights]; `CG` 0 | 50 | 150 | 300 | Insights, Traffic. GitHub keeps only 14 days: record it every Monday or the history is lost |
| Unique cloners, 14-day | `CG` 1 | 10 | 25 | 50 | Insights, Traffic |
| GitHub releases (cumulative) | 0 confirmed (1 tag) | 1 | 3 | 5 | Releases page |
| External issues and PRs (not you, not bots) | 0 | 0 | 2 | 5 | Issue and PR search, `-author:ClearGla88` |
| OpenSSF Scorecard, ClearShield | none | published | 6.0 | 7.0 | Scorecard badge or API |
| Line coverage | ClearShield 89%, Active Defense 94% | no drop | no drop | no drop | CI coverage report |
| Articles published | unverified (4 listed in `llms.txt`) | 1 | 3 | 6 | Site |
| Inbound inquiries from GitHub or articles | not tracked | 1 | 3 | 5 | UTM-tagged booking link plus a "how did you find us" field |
| Discovery calls | not tracked | 0 | 1 | 3 | Booking tool |

---

## 12. Missing evidence: supply before anything is published

| # | What | Why it blocks |
|---|---|---|
| 1 | One location: New York City (your brief), Toronto (GitHub profile) or Burlington, Ontario (`llms.txt`) | Entity consistency; schema.org; trust |
| 2 | One title: COO (brief) or Founder and Software Architect (GitHub bio) | Same |
| 3 | The public name to use ("SIR" or your full name) | Profile README, `CITATION.cff`, JSON-LD |
| 4 | Incorporation evidence for ClearGlass Inc.: jurisdiction and number | The licence and "Inc." claims depend on it **[COUNSEL]** |
| 5 | Licence for each flagship (Apache-2.0 recommended), and a fix for `CG`'s MIT `LICENSE` against its "Proprietary" headers | No outside contributions without it **[COUNSEL]** |
| 6 | IP ownership of AI-authored code (64 of 132 commits), and whether the CLA named in `LICENSE` exists | Copyright in AI-generated material is unsettled; the US Copyright Office has said purely AI-generated material is not protected **[COUNSEL]** |
| 7 | Which repository or host publishes www.clearglassinc.com | Cross-links, JSON-LD and the decision to make `ClearGlass-Inc.` private |
| 8 | Working mailboxes: `security@`, `conduct@` and the contact address (send a test message to each) | `SECURITY.md` and `CONTRIBUTING.md` promise them |
| 9 | Booking link | Every call to action |
| 10 | LinkedIn company slug (`llms.txt` has `cleaglassinc`, which looks like a typo) and whether `github.com/ClearGlassInc` is yours | `sameAs` links |
| 11 | Target clients and the 2 or 3 offers with prices (your brief left them as placeholders; this plan uses its examples) | Services page, README calls to action |
| 12 | Terms-of-use review for each Plugin Watch source | Publishing the builder |
| 13 | Agent Office: confirm its 244 tests pass and its config holds no business data | Pin 6 |
| 14 | Trademark search for ClearShield, Guardian Sentinel and Sentinel (Microsoft Sentinel and SentinelOne already hold the obvious searches) | Rebranding later costs more than checking now **[COUNSEL]** |
| 15 | Benchmark hardware and results | No benchmark numbers until measured |
| 16 | Written client approval for any case study, quote or logo | No client is named anywhere until then |
| 17 | Certifications or credentials, if you want them listed | None are listed in the drafts |
| 18 | CI status of the current workflows on GitHub | Not readable from this session |

---

## 13. What you did not ask about

- **A repository name ending in a period breaks links.** `ClearGlass-Inc.` loses its period in Slack, LinkedIn, email and GitHub's own Markdown, and the link then 404s. Rename it.
- **AI-assisted reviews are not audits.** ClearShield's 2026-11-19 review was performed by an AI coding assistant, and its README says so. Never describe any of this as "audited" or "independently verified" in sales material.
- **GitHub traffic data expires after 14 days.** Without a weekly record you have no baseline to show anyone.
- **Stars do not sign contracts.** A repository is the proof you attach to a conversation you start. Plan your hours with that in mind: outreach gets 2 hours a week from week 9 onward.
- **Product sprawl hurts AI citation.** Assistants pick up every product name you publish. Six platforms with no public code invite a "could not verify" answer about the company as a whole.

---

## Appendix: verification log

All runs on 2026-11-30 in a Linux container with Python 3.13.18, unless noted otherwise.

| Check | Command or source | Result |
|---|---|---|
| Profile | https://github.com/ClearGla88 | Desmond Otieno; bio "Founder & Software Architect @ ClearGlass Inc. ..."; location Toronto, Canada; 0 followers; 1 pin; 4 public repositories; no profile README shown |
| Repositories visible | session repository list | `ClearGlass-Inc.` (public), `CG` (private), forks `osiris`, `ground-station`, `templates` |
| Forks | `git log` on the last 30 commits of each | No commits by ClearGla88 or Desmond Otieno |
| `ClearGlass-Inc.` size | `find`, `du` | 1,046 files, 119 MB, 471 root files, 83 root YAML (77 of them workflows), 161 root HTML, 23 `.docx` |
| Authorship | `git log --format=%an`, 132 commits | Claude 64, Desmond Otieno 60, dependabot 3, Copilot 2, ClearGla88 2, ClearGlass 1 |
| Tags, PRs, branches | `git ls-remote` | 1 tag (`v0.1.0-alpha.1`), 39 pull refs, 30 branches |
| Secret patterns | `grep` for AWS, Stripe live, GitHub, Slack, private-key and Google key formats | One Google-key-shaped match in `Clear-Signal-Film.html`; on inspection, a scanner's regex and base64 data, not a key |
| Image and video metadata | Pillow EXIF, `ffprobe` format tags | No GPS or location tags |
| SECURITY.md target and profile repository | `git ls-remote` | `ClearGlassInc/ClearGlassInc.github.io` and `ClearGla88/ClearGla88` not publicly reachable |
| ClearShield | `pytest --cov=clearshield_core` | 204 passed, 2 skipped, 89% |
| ClearShield quick start | init, baseline, tamper, scan, verify | `integrity/content_changed` reported; 0.39 s |
| Active Defense | `pytest --cov=active_defense` (venv with `requirements-dev.txt`) | 119 passed, 94% |
| Active Defense demo | `python3 defense.py demo` | exit 0; 1.48 s |
| Guardian Sentinel | `pytest tests` | 108 passed |
| Plugin Watch | `pytest test_plugin_scan.py` | 14 passed |
| Workflow templates | `zizmor --offline` 1.33.1 | No findings |
| SBOM step | `cyclonedx-py environment` 9.0.0 on the ClearShield wheel | CycloneDX 1.6 document |
| Action pins | `git ls-remote --tags` on each action | checkout v7.0.1, setup-python v7.1.0, upload-artifact v7.0.2, download-artifact v8.0.2, attest-build-provenance v4.2.2, codeql-action v4.39.5, scorecard-action v2.6.0 |
| PyPI names | `https://pypi.org/pypi/<name>/json` | `clearshield`, `clearglass-active-defense`, `clearglass-plugin-watch`, `guardian-sentinel`: 404 (free) |
| Upstream outreach targets | `git ls-remote` | zizmor, pip-audit, scorecard, cyclonedx-python, sigma all exist |
