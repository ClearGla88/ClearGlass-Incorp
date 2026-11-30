# ClearGlass Active Defense: good first issues

Create each as a GitHub issue labelled `good first issue` plus the area label. None needs access to a real network, vendor product or private data. Size: S is under 2 hours, M is 2 to 6 hours.

---

### 1. Add Python 3.12 to the CI matrix
- **Label:** `ci`
- **Why:** CI covers 3.11 and 3.13 only; 3.12 is widely deployed.
- **Done when:** `.github/workflows/ci.yml` lists `"3.12"` and every step is green on it.
- **Files:** `.github/workflows/ci.yml`
- **Size:** S

### 2. First successful image build
- **Label:** `ci`, `container`
- **Why:** The Dockerfile has never been built.
- **Done when:** `image.yml` passes when run by hand; the PR adds `pull_request` and `push` triggers to it; the base image is pinned by digest.
- **Files:** `Dockerfile`, `.github/workflows/image.yml`
- **Size:** M

### 3. Export the event model as JSON Schema
- **Label:** `docs`, `api`
- **Why:** Sensor authors need the exact event contract without reading Python.
- **Done when:** `docs/schema/event.schema.json` is generated from the Pydantic model by a script, and CI fails if it is out of date.
- **Files:** `active_defense/models.py` (read only), `docs/schema/`, `.github/workflows/ci.yml`
- **Size:** S

### 4. Commit the OpenAPI document
- **Label:** `docs`, `api`
- **Why:** Reviewers and integrators read the API surface first.
- **Done when:** `docs/openapi.json` is exported from the FastAPI app by a script, and CI fails if it changes without being regenerated.
- **Files:** `active_defense/api.py` (read only), `docs/`, `.github/workflows/ci.yml`
- **Size:** S

### 5. Synthetic scenario: stale DHCP lease
- **Label:** `tests`
- **Why:** Stale identity must block a proposal. A named scenario makes the behaviour visible in the demo and tests.
- **Done when:** `simulate.py` has the scenario; a test shows the case is investigated and no proposal is created.
- **Files:** `active_defense/simulate.py`, `tests/`
- **Size:** M

### 6. Approval expiry boundary test
- **Label:** `tests`, `security`
- **Why:** Off-by-one errors at expiry are a common approval bypass.
- **Done when:** Tests with a fixed clock show an approval used one second before expiry succeeds and one used at expiry is refused.
- **Files:** `tests/test_approvals.py`
- **Size:** S

### 7. Table of the 12 policy checks
- **Label:** `docs`
- **Why:** Buyers and reviewers ask "what stops a wrong isolation?" The answer is spread across code.
- **Done when:** `docs/POLICY.md` lists each check, what it refuses, and the function and test that enforce it.
- **Files:** `active_defense/policy.py` (read only), `docs/POLICY.md`
- **Size:** S

### 8. MITRE ATT&CK mapping for detection rules
- **Label:** `docs`, `detection`
- **Why:** Security teams map coverage to ATT&CK.
- **Done when:** Each rule in `rules/detections.yaml` has a documented technique ID or "none", with a one-line reason; no rule behaviour changes.
- **Files:** `docs/ATTACK_MAPPING.md`
- **Size:** S

### 9. JSON output for the demo
- **Label:** `cli`
- **Why:** Docs and tests should not scrape human text.
- **Done when:** `defense.py demo --json` prints one JSON object per step; a test checks step numbers and keys.
- **Files:** `defense.py`, `tests/`
- **Size:** M

### 10. Honeytoken format guide
- **Label:** `docs`
- **Why:** Operators need to know what is stored (fingerprints only) and how tokens are placed.
- **Done when:** `docs/HONEYTOKENS.md` shows the format with synthetic examples and states that raw tokens are never stored, with the test that proves it.
- **Files:** `docs/HONEYTOKENS.md`
- **Size:** S
