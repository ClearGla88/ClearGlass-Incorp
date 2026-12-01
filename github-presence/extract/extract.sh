#!/usr/bin/env bash
# Build the three flagship repositories locally, with history, from their
# current sources. Nothing is pushed and no GitHub repository is created:
# review each result, then create the repository and push it yourself.
#
# Usage:
#   extract.sh <ClearGlass-Inc. clone> <CG clone> <output dir>
#
# Both clones must be full (not shallow) clones: git filter-repo rewrites
# history and refuses shallow repositories. They are cloned again inside the
# output directory, so the originals are never modified.
#
# Optional environment:
#   OWNER=<github user or org>   fills [INPUT NEEDED: GitHub owner]
#   BOOKING_URL=<url>            fills [INPUT NEEDED: booking link], adding
#                                utm_source=github&utm_campaign=<repo>
#   LICENSE_FILE=<path>          copied in as LICENSE (only after counsel review)
#   VERIFY=1                     run each repository's CI checks locally
#
# Needs: git, python3 (3.11+), git-filter-repo (pip install git-filter-repo).
set -euo pipefail

if [ "$#" -ne 3 ]; then
  sed -n '2,/^set -euo pipefail/p' "$0" | sed -e '$d' -e 's/^# \{0,1\}//'
  exit 2
fi

CGI_SRC="$(cd "$1" && pwd)"
CG_SRC="$(cd "$2" && pwd)"
mkdir -p "$3"
OUT="$(cd "$3" && pwd)"
KIT="$(cd "$(dirname "$0")/.." && pwd)"   # the github-presence folder

command -v git-filter-repo >/dev/null || { echo "git-filter-repo not found: pip install git-filter-repo" >&2; exit 1; }
for repo in "$CGI_SRC" "$CG_SRC"; do
  if [ "$(git -C "$repo" rev-parse --is-shallow-repository)" = "true" ]; then
    echo "$repo is a shallow clone; clone it again without --depth" >&2
    exit 1
  fi
done

fresh_clone() { # <source> <name>
  local dest="$OUT/$2"
  if [ -e "$dest" ]; then echo "$dest already exists; remove it or pick another output dir" >&2; exit 1; fi
  git clone --quiet --no-local "$1" "$dest"
  echo "$dest"
}

fill() { # <repo dir> <repo name> <setup commands> -- replaces mechanical and optional tokens
  python3 - "$1" "$2" "$3" <<'PY'
import os, pathlib, sys
root, name, setup = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
subs = {"<REPO>": name, "<SETUP>": setup}
if os.environ.get("OWNER"):
    subs["[INPUT NEEDED: GitHub owner]"] = os.environ["OWNER"]
if os.environ.get("BOOKING_URL"):
    url = os.environ["BOOKING_URL"]
    url += ("&" if "?" in url else "?") + f"utm_source=github&utm_campaign={name}"
    subs["[INPUT NEEDED: booking link]"] = url
for rel in ["README.md", "SECURITY.md", "CONTRIBUTING.md", "CITATION.cff"]:
    p = root / rel
    if p.exists():
        s = p.read_text()
        for a, b in subs.items():
            s = s.replace(a, b)
        p.write_text(s)
PY
}

replace_reporting_section() { # <SECURITY.md> <heading>: swap that section's body for the template
  python3 - "$1" "$2" "$KIT/templates/SECURITY-reporting.md" <<'PY'
import pathlib, re, sys
path, heading, tpl = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3]).read_text()
s = path.read_text()
pat = re.compile(r"(^" + re.escape(heading) + r"\n)(.*?)(?=^## |\Z)", re.S | re.M)
if not pat.search(s):
    sys.exit(f"{path}: heading {heading!r} not found")
path.write_text(pat.sub(lambda m: m.group(1) + "\n" + tpl + "\n", s, count=1))
PY
}

overlay() { # <repo dir> <flagship name>: client README, CI, citation, community files
  local dir="$1" name="$2"
  git -C "$dir" mv README.md OPERATIONS.md
  cp -R "$KIT/flagships/$name/." "$dir/"
  mkdir -p "$dir/.github/workflows"
  cp "$KIT/templates/scorecard.yml" "$dir/.github/workflows/scorecard.yml"
  cp "$KIT/templates/CONTRIBUTING.md" "$dir/CONTRIBUTING.md"
  cp "$CGI_SRC/CODE_OF_CONDUCT.md" "$dir/CODE_OF_CONDUCT.md"
  if [ -n "${LICENSE_FILE:-}" ]; then cp "$LICENSE_FILE" "$dir/LICENSE"; fi
}

rebase_paths() { # <file> <old> <new> [<old> <new> ...]: fix references that only made sense in the parent repository
  python3 - "$@" <<'PY'
import pathlib, sys
path, pairs = pathlib.Path(sys.argv[1]), sys.argv[2:]
s = path.read_text()
for old, new in zip(pairs[::2], pairs[1::2]):
    if old not in s:
        print(f"note: {path.name}: {old!r} not found (source changed?)")
    s = s.replace(old, new)
path.write_text(s)
PY
}

commit() { # <repo dir>
  git -C "$1" add -A
  git -C "$1" commit --quiet -m "Prepare repository for publication

Client-facing README (the previous README is now OPERATIONS.md), CI with
pinned actions, release workflow with SBOM and build provenance, OpenSSF
Scorecard, Dependabot, CITATION.cff, CONTRIBUTING.md and CODE_OF_CONDUCT.md."
}

# --- ClearShield -----------------------------------------------------------
cs="$(fresh_clone "$CGI_SRC" clearshield)"
git -C "$cs" filter-repo --quiet --force --subdirectory-filter clearshield
overlay "$cs" clearshield
replace_reporting_section "$cs/SECURITY.md" "## Reporting a vulnerability"
rebase_paths "$cs/OPERATIONS.md" \
  ".github/workflows/clearshield-ci.yml" ".github/workflows/ci.yml" \
  "python3 -m pip install ./clearshield" "python3 -m pip install ." \
  "\`python3 -m pytest -q clearshield/tests\` (from the repository root), or \`python3 -m pytest -q\` here" "\`python3 -m pytest -q\`" \
  "Covered by the repository [LICENSE](../LICENSE) (ClearGlass Inc. proprietary)." "See the Licence section of [README.md](README.md)."
fill "$cs" clearshield "python3 -m pip install -e . pytest==9.2.0 ruff==0.17.6
python3 -m pytest -q
python3 tests/smoke/linux_smoke.py
ruff check --select E9,F ."
commit "$cs"

# --- ClearGlass Active Defense ---------------------------------------------
ad="$(fresh_clone "$CGI_SRC" clearglass-active-defense)"
git -C "$ad" filter-repo --quiet --force --subdirectory-filter clearglass-active-defense
overlay "$ad" clearglass-active-defense
replace_reporting_section "$ad/SECURITY.md" "## Reporting"
rebase_paths "$ad/OPERATIONS.md" "cd clearglass-active-defense
" ""
fill "$ad" clearglass-active-defense "python3 -m pip install -r requirements-dev.txt
python3 -m pytest
python3 defense.py demo
ruff check ."
commit "$ad"

# --- ClearGlass Plugin Watch -----------------------------------------------
pw="$(fresh_clone "$CG_SRC" clearglass-plugin-watch)"
git -C "$pw" filter-repo --quiet --force \
  --path plugin_scan/ --path test_plugin_scan.py --path tests/test_plugin_scan.py \
  --path-rename plugin_scan/: \
  --path-rename test_plugin_scan.py:tests/test_plugin_watch.py \
  --path-rename tests/test_plugin_scan.py:tests/test_plugin_watch.py
python3 - "$pw/tests/test_plugin_watch.py" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1]); s = p.read_text()
old = 'Path(__file__).resolve().parents[1] / "plugin_scan" / "build_data.py"'
new = 'Path(__file__).resolve().parents[1] / "build_data.py"'
if old not in s:
    sys.exit("test import path not found; update extract.sh")
p.write_text(s.replace(old, new).replace("plugin_scan/build_data.py", "build_data.py"))
PY
overlay "$pw" clearglass-plugin-watch
cp "$KIT/templates/SECURITY.md" "$pw/SECURITY.md"
rebase_paths "$pw/OPERATIONS.md" "cd plugin_scan
" ""
fill "$pw" clearglass-plugin-watch "python3 -m pip install pytest==9.2.0 ruff==0.17.6
python3 -m pytest -q tests
ruff check --select E9,F ."
commit "$pw"

# --- Optional local verification (mirrors each ci.yml) ---------------------
if [ "${VERIFY:-0}" = "1" ]; then
  venv() { python3 -m venv "$1/.venv-verify" && "$1/.venv-verify/bin/python" -m pip install --quiet --upgrade pip; }
  echo "== verify clearshield"
  venv "$cs"; ( cd "$cs" && P=.venv-verify/bin/python
    $P -m pip install --quiet pytest==9.2.0 pytest-cov==7.1.0 ruff==0.17.6
    .venv-verify/bin/ruff check --select E9,F --extend-exclude .venv-verify .
    $P -m pytest -q -p no:cacheprovider --cov=clearshield_core --cov-report=term --cov-fail-under=87 | tail -3
    $P tests/smoke/linux_smoke.py | tail -2
    $P -m pip install --quiet . && .venv-verify/bin/clearshield --version )
  echo "== verify clearglass-active-defense"
  venv "$ad"; ( cd "$ad" && P=.venv-verify/bin/python
    $P -m pip install --quiet -r requirements-dev.txt pytest-cov==7.1.0
    .venv-verify/bin/ruff check --extend-exclude .venv-verify .
    $P -m pytest --cov=active_defense --cov-report=term --cov-fail-under=92 -o addopts="-p no:cacheprovider" | tail -3
    tmp="$(mktemp -d)"
    $P defense.py init-secrets config/defense.example.yaml >/dev/null
    $P defense.py check-config config/defense.example.yaml | tail -1
    $P defense.py demo --keep "$tmp/demo" | tail -1
    $P defense.py verify-audit "$tmp/demo/defense.yaml" | tail -1
    git status --porcelain )
  echo "== verify clearglass-plugin-watch"
  venv "$pw"; ( cd "$pw" && P=.venv-verify/bin/python
    $P -m pip install --quiet pytest==9.2.0 ruff==0.17.6
    .venv-verify/bin/ruff check --select E9,F --extend-exclude .venv-verify .
    $P -m pytest -q -p no:cacheprovider tests | tail -1
    $P -m json.tool plugins.json > /dev/null && echo "plugins.json is valid JSON" )
fi

cat <<EOF

Built (not pushed):
  $cs
  $ad
  $pw

Before pushing each one:
  1. Read its history: git -C <dir> log --stat   (anything sensitive? stop and ask counsel)
  2. Search it for every remaining placeholder: grep -rn "INPUT NEEDED" <dir>
  3. Commit a LICENSE only after counsel review (LICENSE_FILE=...).
  4. Create the GitHub repository, push, then turn on private vulnerability
     reporting and Discussions, and create the issues in issues/<name>.md.
EOF
