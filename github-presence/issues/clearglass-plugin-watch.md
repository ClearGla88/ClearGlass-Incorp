# ClearGlass Plugin Watch: good first issues

Create each as a GitHub issue labelled `good first issue` plus the area label. All work uses public data. Size: S is under 2 hours, M is 2 to 6 hours.

---

### 1. Subresource Integrity for d3
- **Label:** `security`
- **Why:** `index.html` loads d3 7.9.0 from cdnjs with no `integrity` attribute.
- **Done when:** The script tag carries `integrity` and `crossorigin="anonymous"`, the hash is recorded with how it was computed, and the page still loads.
- **Files:** `index.html`
- **Size:** S

### 2. SOURCES.md
- **Label:** `docs`, `legal`
- **Why:** Each data source needs its URL, what is taken, and its terms-of-use status in one place.
- **Done when:** `SOURCES.md` lists every source the builder fetches, matching `build_data.py`; the terms-of-use column says "owner review pending" until the owner fills it.
- **Files:** `SOURCES.md`, `build_data.py` (read only)
- **Size:** S

### 3. Document the CSV export
- **Label:** `docs`
- **Why:** Reviewers paste "Copy CSV" into spreadsheets and need column meanings.
- **Done when:** README lists every column in export order with its meaning and an example row.
- **Files:** `README.md`, `index.html` (read only)
- **Size:** S

### 4. Test a plugin renamed twice
- **Label:** `tests`
- **Why:** The `renames` map can chain. A chain must resolve to the final name.
- **Done when:** A test with a two-step rename resolves correctly; if it fails, the fix is in the same PR.
- **Files:** `tests/test_plugin_watch.py`, `build_data.py`
- **Size:** S

### 5. Offline rebuild from saved sources
- **Label:** `builder`
- **Why:** Re-deriving fields should not need the network, and saved inputs make each data release reproducible.
- **Done when:** `build_data.py --save-sources DIR` and `--from-sources DIR` exist; building from the same saved sources twice gives byte-identical `plugins.json`.
- **Files:** `build_data.py`, `tests/`
- **Size:** M

### 6. Query syntax help panel
- **Label:** `ui`
- **Why:** The query bar accepts `cap:`, `pv:`, `maker:`, `cat:`, `repo:`, `file:`, `verified:`, `pinned:`, `installs>=` and `score>=`; the page does not show them.
- **Done when:** `?` or a help button shows the syntax with one example each; it is keyboard reachable and closes with Escape.
- **Files:** `index.html`
- **Size:** M

### 7. Contrast check of lens colours
- **Label:** `accessibility`
- **Why:** Graph colours must be readable in both themes.
- **Done when:** Every lens colour against its background meets WCAG 2.2 AA for non-text contrast (3:1), checked by a script whose output is in the PR.
- **Files:** `index.html`
- **Size:** S

### 8. Keyboard tests for the query bar
- **Label:** `accessibility`, `tests`
- **Why:** `/` focuses the query bar; that should not regress.
- **Done when:** A Playwright test opens the page from a local server, presses `/`, types a query, and checks the match count changes.
- **Files:** `tests/browser/`
- **Size:** M

### 9. Template for the reach accuracy sample
- **Label:** `research`
- **Why:** Reach is read from descriptions and can be wrong. Accuracy needs a hand-labelled sample.
- **Done when:** `docs/accuracy/sample.py --seed N` selects 50 plugins; `docs/accuracy/labels.csv` has the columns for a reviewer to fill; no labels or results are published in this issue.
- **Files:** `docs/accuracy/`
- **Size:** S

### 10. Weekly rebuild artifact
- **Label:** `ci`
- **Why:** The data goes stale. A weekly rebuild shows what changed.
- **Done when:** A scheduled workflow with a read-only token runs the builder and uploads `plugins.json` and a diff summary (added, removed, re-scored) as an artifact; it writes nothing to the repository. Merged only after the terms-of-use review in issue 2.
- **Files:** `.github/workflows/rebuild.yml`
- **Size:** M
