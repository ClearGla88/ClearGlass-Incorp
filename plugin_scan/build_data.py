#!/usr/bin/env python3
"""Build plugins.json for the ClearGlass Plugin Supply-Chain Watch page.

Sources (all public):
  directory     https://claude.com/plugins
                The page embeds its full catalog (title, slug, subheading,
                installs, maker, verified flag) in its Next.js flight data.
  marketplaces  Anthropic's official marketplace files on GitHub
                (.claude-plugin/marketplace.json in four repositories).
                They add category, author and, most importantly, where each
                plugin's code comes from: a path inside Anthropic's repo, or
                an outside git repository pinned to a ref and commit.

Derived fields are rule-based and documented below so every value can be
traced back to the source text:
  provenance    where the code lives, from the marketplace "source" field
  capabilities  what the plugin reaches, inferred from its description
  review score  a triage order for a human reviewer. It is not a finding
                that anything is wrong with a plugin.

Usage:
  python3 build_data.py                       # fetch every source live
  python3 build_data.py --directory-html page.html --marketplace-dir saved/
  python3 build_data.py --out ../somewhere/plugins.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.request
from pathlib import Path

DIRECTORY_URL = "https://claude.com/plugins"
RAW = "https://raw.githubusercontent.com/anthropics/{repo}/main/.claude-plugin/marketplace.json"
# Checked in this order; the first file that lists a plugin supplies its provenance.
MARKETPLACES: list[tuple[str, str]] = [
    ("official", "claude-plugins-official"),
    ("knowledge-work", "knowledge-work-plugins"),
    ("financial-services", "financial-services-plugins"),
    ("life-sciences", "life-sciences"),
    ("claude-code", "claude-code"),
]
DESC_LIMIT = 240

# Graph clusters. Listed marketplace categories are used as-is; anything
# without one is placed by the first rule whose pattern matches its text.
CLUSTER_RULES: list[tuple[str, str]] = [
    ("security", r"secur|vulnerab|compliance|\bsast\b|threat|secret|pentest|\bauth"),
    ("database", r"database|\bsql\b|postgres|mongo|redis|warehouse|bigquery|snowflake|\bdb\b"),
    ("monitoring", r"monitor|observab|\blogs?\b|tracing|\bapm\b|incident|alert"),
    ("deployment", r"deploy|hosting|serverless|kubernetes|\binfra"),
    ("design", r"design|figma|canva|creative|\bimage|brand"),
    ("business", r"\bcrm\b|sales|\bleads?\b|marketing|\bads\b|\bseo\b|financ|accounting|"
                 r"invoice|legal|contract|payment|commerce|\bstore"),
    ("productivity", r"workflow|notes|\bdocs?\b|calendar|email|slack|\btasks?\b|project"),
]
DEFAULT_CLUSTER = "development"

# What a plugin reaches, inferred from its title, slug and description.
# Order matters only for display. Each tag lists the words that trigger it.
CAPABILITIES: list[tuple[str, str, str]] = [
    ("exec", "Runs commands", r"terminal|\bshell\b|\bbash\b|command[- ]line|\bcli\b|process management|run (?:scripts|commands)"),
    ("secrets", "Secrets & identity", r"secret|credential|password|\bvault\b|\bidentity\b|\boauth\b|\bsso\b|1password|\bauth0\b"),
    ("money", "Money", r"payment|billing|invoic|accounting|bookkeep|\bbank|trading|checkout|ledger|payroll|\bfinanc|quickbooks|stripe"),
    ("people", "Customer & people data", r"\bcrm\b|customer|\bleads?\b|contacts?\b|prospect|\bsales\b|support tickets|\bhr\b|recruit|candidate"),
    ("data", "Databases", r"database|\bsql\b|postgres|mysql|warehouse|bigquery|snowflake|mongo|redis|firestore|supabase|\bdb\b"),
    ("cloud", "Cloud & deploys", r"deploy|\bcloud\b|kubernetes|\baws\b|azure|\bgcp\b|google cloud|infrastructure|serverless|terraform"),
    ("code", "Code & repos", r"pull request|repositor|\bgit\b|github|gitlab|commit|merge request|code review"),
    ("browser", "Browser control", r"browser|chrome|playwright|puppeteer|web automation|scrap"),
    ("comms", "Messaging", r"\bslack\b|\bemail|telegram|discord|\bsms\b|twilio|messag"),
    ("files", "Files & documents", r"\bfiles?\b|google drive|dropbox|\bstorage\b|documents?\b|sharepoint"),
]

# Review score: a transparent triage order. Each factor is shown on the page.
SCORE_CAPS = {"exec": 2, "secrets": 2, "money": 2, "people": 1, "data": 1, "cloud": 1, "browser": 1}
CAP_POINTS_MAX = 4
REVIEW_THRESHOLD = 5

# A role's terms are regexes. A plugin is a candidate when a term matches
# its title, slug or maker. Among candidates the most-installed plugin wins
# (installs as shown on claude.com/plugins); description hits break ties.
# A role with no candidate is reported as "no match".
ROLE_PRESETS: dict[str, dict] = {
    "smb": {
        "label": "Small business",
        "roles": [
            {"key": "payments", "label": "Payments dev",
             "terms": [r"stripe", r"payments?", r"checkout", r"billing", r"paypal", r"sumup", r"square"]},
            {"key": "store", "label": "Store manager",
             "terms": [r"shopify", r"storefront", r"e-?commerce", r"\bstore\b", r"product catalog"]},
            {"key": "lawyer", "label": "Lawyer",
             "terms": [r"legal", r"lawyer", r"contracts?", r"\bnda\b"]},
            {"key": "ops", "label": "Ops",
             "terms": [r"zapier", r"workflow automation", r"automat", r"\boperations\b", r"\b8,000\+ apps"]},
            {"key": "designer", "label": "Designer",
             "terms": [r"canva", r"figma", r"adobe", r"creative", r"graphic", r"\bdesigner\b"]},
            {"key": "sales", "label": "Sales rep",
             "terms": [r"\bcrm\b", r"\bsales\b", r"prospect", r"\bleads?\b", r"hubspot", r"salesforce", r"pipeline"]},
            {"key": "books", "label": "Bookkeeper",
             "terms": [r"bookkeep", r"accounting", r"quickbooks", r"\bxero\b", r"invoic", r"ledger",
                       r"journal entr"]},
        ],
    },
    "clearglass": {
        "label": "ClearGlass advisory",
        "roles": [
            {"key": "secops", "label": "Security analyst",
             "terms": [r"secur", r"vulnerab", r"\bsast\b", r"threat", r"crowdstrike", r"semgrep"]},
            {"key": "grc", "label": "Compliance",
             "terms": [r"compliance", r"vanta", r"soc ?2", r"\baudit", r"privacy", r"iso ?27001"]},
            {"key": "lawyer", "label": "Lawyer",
             "terms": [r"legal", r"lawyer", r"contracts?", r"\bnda\b"]},
            {"key": "sales", "label": "Sales rep",
             "terms": [r"\bcrm\b", r"\bsales\b", r"prospect", r"\bleads?\b", r"hubspot", r"salesforce", r"pipeline"]},
            {"key": "marketing", "label": "Marketer",
             "terms": [r"marketing", r"\bseo\b", r"\bads\b", r"campaign", r"social media", r"brand"]},
            {"key": "books", "label": "Bookkeeper",
             "terms": [r"bookkeep", r"accounting", r"quickbooks", r"\bxero\b", r"invoic", r"ledger",
                       r"journal entr"]},
            {"key": "ops", "label": "Ops",
             "terms": [r"zapier", r"workflow automation", r"automat", r"\boperations\b", r"\b8,000\+ apps"]},
        ],
    },
}


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (plugin-scan builder)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_directory(html: str) -> list[dict]:
    """Return the catalog items embedded in the claude.com/plugins page."""
    chunks = re.findall(r"self\.__next_f\.push\((\[.*?\])\)</script>", html, flags=re.S)
    flight = []
    for chunk in chunks:
        try:
            parts = json.loads(chunk)
        except json.JSONDecodeError:
            continue
        if len(parts) > 1 and isinstance(parts[1], str):
            flight.append(parts[1])
    buf = "".join(flight)
    found = re.search(r'\{\s*"items"\s*:\s*\[', buf)
    if not found:
        raise ValueError("catalog not found in page; the page layout may have changed")
    obj, _ = json.JSONDecoder().raw_decode(buf, found.start())
    items = obj.get("items")
    if not isinstance(items, list) or not items:
        raise ValueError("catalog found but empty")
    return items


def page_count(html: str) -> int | None:
    """The count the page itself announces, e.g. '534 plugins'."""
    m = re.search(r'role="status">(\d+) plugins<', html)
    return int(m.group(1)) if m else None


def parse_marketplace(text: str) -> dict[str, dict]:
    data = json.loads(text)
    out = {p["name"]: p for p in data.get("plugins", []) if p.get("name")}
    for old, new in (data.get("renames") or {}).items():
        if new in out and old not in out:
            out[old] = out[new]
    return out


def truncate(text: str, limit: int = DESC_LIMIT) -> str:
    text = " ".join((text or "").split())
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",;:.-")
    return cut + "…"


def infer_cluster(text: str) -> str:
    low = text.lower()
    for name, pattern in CLUSTER_RULES:
        if re.search(pattern, low):
            return name
    return DEFAULT_CLUSTER


def infer_capabilities(text: str) -> list[str]:
    low = text.lower()
    return [key for key, _label, pattern in CAPABILITIES if re.search(pattern, low)]


def works_with(item: dict) -> str:
    vals = {w.get("value") for w in (item.get("worksWith") or []) if isinstance(w, dict)}
    if {"claude", "claude-code"} <= vals:
        return "both"
    if "claude" in vals:
        return "claude"
    if "claude-code" in vals:
        return "code"
    return ""


def repo_of(url: str) -> str | None:
    m = re.match(r"https?://(?:www\.)?github\.com/([^/\s]+)/([^/\s#?]+?)(?:\.git)?/?$", url or "")
    if m:
        return f"{m.group(1)}/{m.group(2)}"
    m = re.match(r"https?://([^/\s]+)/(.+?)(?:\.git)?/?$", url or "")
    return f"{m.group(1)}/{m.group(2)}" if m else None


def provenance(entry: dict | None, file_key: str | None) -> dict:
    """Where a plugin's code comes from, read from a marketplace entry.

    anthropic   a path inside the Anthropic repository that lists it
    vendored    a third-party folder kept inside that Anthropic repository
    external    an outside repository (url, git-subdir or github source)
    command     installed by running a vendor command
    unlisted    in none of the official marketplace files
    """
    if not entry:
        return {"pv": "unlisted"}
    src = entry.get("source")
    base = {"mf": file_key}
    if isinstance(src, str):
        vendored = re.search(r"external_plugins|partner-built|/partners?\b|partner-", src)
        return {**base, "pv": "vendored" if vendored else "anthropic", "path": src}
    if not isinstance(src, dict):
        return {**base, "pv": "external"}
    kind = src.get("source")
    if kind == "command":
        return {**base, "pv": "command", "cmd": src.get("command")}
    url = src.get("url") or (f"https://github.com/{src['repo']}" if src.get("repo") else "")
    out = {**base, "pv": "external", "repo": repo_of(url), "url": url or None}
    if src.get("ref"):
        out["ref"] = src["ref"]
    if src.get("sha"):
        out["sha"] = src["sha"]
    if src.get("path"):
        out["path"] = src["path"]
    return out


def review_score(rec: dict) -> tuple[int, list[list]]:
    """Triage order for a human reviewer. Returns (score, [[factor, points], ...])."""
    factors: list[list] = []
    pv = rec["pv"]
    if pv == "unlisted":
        factors.append(["not in any official marketplace file", 2])
    elif pv in ("external", "vendored", "command"):
        factors.append([{"external": "code in an outside repository", "vendored": "third-party code",
                         "command": "installed by a vendor command"}[pv], 1])
    if pv == "external" and not rec.get("sha"):
        factors.append(["no commit pin", 1])
    if not rec["v"]:
        factors.append(["not Anthropic verified", 1])
    cap_pts = 0
    for cap in rec["cap"]:
        pts = SCORE_CAPS.get(cap, 0)
        if pts and cap_pts < CAP_POINTS_MAX:
            pts = min(pts, CAP_POINTS_MAX - cap_pts)
            cap_pts += pts
            factors.append([f"reaches: {cap}", pts])
    installs = rec["i"] or 0
    if installs >= 100_000:
        factors.append(["100k+ installs (wide reach)", 2])
    elif installs >= 10_000:
        factors.append(["10k+ installs", 1])
    return sum(p for _, p in factors), factors


def normalize(items: list[dict], markets: dict[str, dict[str, dict]]) -> list[dict]:
    """Merge directory items with marketplace entries, given as {file_key: {name: entry}}."""
    out = []
    seen = set()
    for item in items:
        slug = item.get("slug")
        if not slug or slug in seen:
            continue
        seen.add(slug)
        entry, file_key, category = None, None, None
        for key, entries in markets.items():
            hit = entries.get(slug)
            if hit:
                if entry is None:
                    entry, file_key = hit, key
                category = category or hit.get("category")
        entry = entry or {}
        author = entry.get("author")
        author_name = author.get("name") if isinstance(author, dict) else author
        maker = item.get("madeBy") or author_name or None
        desc = item.get("subheading") or entry.get("description") or ""
        title = item.get("title") or entry.get("displayName") or slug
        if category:
            cluster, cluster_src = category, "listed"
        else:
            cluster, cluster_src = infer_cluster(f"{title} {slug} {desc}"), "inferred"
        installs = item.get("installs")
        rec = {
            "s": slug,
            "t": title,
            "d": truncate(desc),
            "i": installs if isinstance(installs, int) else None,
            "v": bool(item.get("anthropicVerified")),
            "m": maker,
            "c": cluster,
            "cs": cluster_src,
            "w": works_with(item),
            **provenance(entry or None, file_key),
            "cap": infer_capabilities(f"{title} {slug} {desc}"),
        }
        rec["rs"], rec["rf"] = review_score(rec)
        out.append(rec)
    return out


def clean_term(term: str) -> str:
    """Readable form of a term regex, e.g. r'\\bsales\\b' -> 'sales'."""
    return re.sub(r"\\b|\\|\?|\(|\)", "", term).replace("s?", "s")


def match(record: dict, terms: list[str]) -> tuple[list[str], list[str]]:
    """Terms found in the name (title, slug, maker) and in the description."""
    head = f"{record['t']} {record['s']} {record.get('m') or ''}".lower()
    body = (record.get("d") or "").lower()
    name_hits = [t for t in terms if re.search(t, head)]
    desc_hits = [t for t in terms if t not in name_hits and re.search(t, body)]
    return name_hits, desc_hits


def pick_roles(records: list[dict], preset: dict) -> list[dict]:
    roles = []
    for role in preset["roles"]:
        ranked = []
        for idx, rec in enumerate(records):
            name_hits, desc_hits = match(rec, role["terms"])
            if name_hits:
                ranked.append((rec["i"] or 0, len(desc_hits), -idx, rec["s"], name_hits))
        ranked.sort(reverse=True)
        top = ranked[0] if ranked else None
        roles.append({
            "key": role["key"],
            "label": role["label"],
            "pick": top[3] if top else None,
            "why": [clean_term(t) for t in top[4]] if top else [],
            "ranked": [r[3] for r in ranked],
        })
    return roles


def build(directory_html: str, marketplace_texts: dict[str, str] | str) -> dict:
    if isinstance(marketplace_texts, str):
        marketplace_texts = {"official": marketplace_texts}
    items = parse_directory(directory_html)
    markets = {key: parse_marketplace(text) for key, text in marketplace_texts.items()}
    records = normalize(items, markets)
    pv_counts: dict[str, int] = {}
    for r in records:
        pv_counts[r["pv"]] = pv_counts.get(r["pv"], 0) + 1
    return {
        "meta": {
            "generatedAt": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
            "directoryUrl": DIRECTORY_URL,
            "marketplaces": [
                {"key": key, "url": RAW.format(repo=repo),
                 "entries": len(json.loads(marketplace_texts[key]).get("plugins", [])),
                 "matched": sum(1 for r in records if r.get("mf") == key)}
                for key, repo in MARKETPLACES if key in markets
            ],
            "marketplaceUrl": RAW.format(repo="claude-plugins-official"),
            "pageCount": page_count(directory_html),
            "count": len(records),
            "marketplaceMatched": sum(1 for r in records if r["pv"] != "unlisted"),
            "withInstalls": sum(1 for r in records if r["i"] is not None),
            "verified": sum(1 for r in records if r["v"]),
            "provenance": pv_counts,
            "pinned": sum(1 for r in records if r.get("sha")),
            "capabilities": [{"key": k, "label": label,
                              "count": sum(1 for r in records if k in r["cap"])}
                             for k, label, _ in CAPABILITIES],
            "reviewThreshold": REVIEW_THRESHOLD,
            "reviewQueue": sum(1 for r in records if r["rs"] >= REVIEW_THRESHOLD),
            "rule": "Candidates: a role term in the plugin's title, slug or maker. "
                    "Winner: most installs on claude.com/plugins.",
        },
        "presets": {
            key: {"label": p["label"], "roles": pick_roles(records, p)}
            for key, p in ROLE_PRESETS.items()
        },
        "plugins": records,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--directory-html", type=Path, help="saved copy of claude.com/plugins")
    ap.add_argument("--marketplace-dir", type=Path,
                    help="folder of saved marketplace files named <key>.json (official.json, ...)")
    ap.add_argument("--out", type=Path, default=Path(__file__).with_name("plugins.json"))
    args = ap.parse_args(argv)

    html = args.directory_html.read_text("utf-8") if args.directory_html else fetch(DIRECTORY_URL)
    texts: dict[str, str] = {}
    for key, repo in MARKETPLACES:
        if args.marketplace_dir:
            path = args.marketplace_dir / f"{key}.json"
            if path.exists():
                texts[key] = path.read_text("utf-8")
        else:
            texts[key] = fetch(RAW.format(repo=repo))
    if "official" not in texts:
        raise SystemExit("the official marketplace file is required")
    data = build(html, texts)

    args.out.write_text(
        "{\n"
        f'"meta":{json.dumps(data["meta"], ensure_ascii=False)},\n'
        f'"presets":{json.dumps(data["presets"], ensure_ascii=False)},\n'
        '"plugins":[\n'
        + ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in data["plugins"])
        + "\n]}\n",
        "utf-8",
    )
    meta = data["meta"]
    print(f"wrote {args.out} : {meta['count']} plugins (page says {meta['pageCount']})")
    for mf in meta["marketplaces"]:
        print(f"  {mf['key']:<19} {mf['entries']:>4} entries, {mf['matched']:>4} supply provenance")
    print(f"  provenance {meta['provenance']}  pinned to a commit: {meta['pinned']}")
    print(f"  review queue (score >= {meta['reviewThreshold']}): {meta['reviewQueue']}")
    print("  capabilities " + ", ".join(f"{c['key']}={c['count']}" for c in meta["capabilities"]))
    for key, preset in data["presets"].items():
        picked = sum(1 for r in preset["roles"] if r["pick"])
        print(f"  {preset['label']}: {picked}/{len(preset['roles'])} roles picked")
        for r in preset["roles"]:
            print(f"    {r['label']:<17} {r['pick'] or '— no match':<28} of {len(r['ranked']):>3} "
                  f"why={r['why']} next={r['ranked'][1:4]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
