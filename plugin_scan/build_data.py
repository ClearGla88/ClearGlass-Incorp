#!/usr/bin/env python3
"""Build plugins.json for the ClearGlass Plugin Scan page.

Sources (both public):
  directory    https://claude.com/plugins
               The page embeds its full catalog (title, slug, subheading,
               installs, maker, verified flag) in its Next.js flight data.
  marketplace  anthropics/claude-plugins-official, .claude-plugin/marketplace.json
               Adds the listed category and author where the slug matches.

Usage:
  python3 build_data.py                       # fetch both sources live
  python3 build_data.py --directory-html page.html --marketplace-json mk.json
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
MARKETPLACE_URL = (
    "https://raw.githubusercontent.com/anthropics/claude-plugins-official/"
    "main/.claude-plugin/marketplace.json"
)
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
    return {p["name"]: p for p in data.get("plugins", []) if p.get("name")}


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


def works_with(item: dict) -> str:
    vals = {w.get("value") for w in (item.get("worksWith") or []) if isinstance(w, dict)}
    if {"claude", "claude-code"} <= vals:
        return "both"
    if "claude" in vals:
        return "claude"
    if "claude-code" in vals:
        return "code"
    return ""


def normalize(items: list[dict], market: dict[str, dict]) -> list[dict]:
    out = []
    seen = set()
    for item in items:
        slug = item.get("slug")
        if not slug or slug in seen:
            continue
        seen.add(slug)
        mk = market.get(slug, {})
        author = mk.get("author")
        author_name = author.get("name") if isinstance(author, dict) else author
        maker = item.get("madeBy") or author_name or None
        desc = item.get("subheading") or mk.get("description") or ""
        title = item.get("title") or mk.get("displayName") or slug
        if mk.get("category"):
            cluster, cluster_src = mk["category"], "listed"
        else:
            cluster, cluster_src = infer_cluster(f"{title} {slug} {desc}"), "inferred"
        installs = item.get("installs")
        out.append({
            "s": slug,
            "t": title,
            "d": truncate(desc),
            "i": installs if isinstance(installs, int) else None,
            "v": bool(item.get("anthropicVerified")),
            "m": maker,
            "c": cluster,
            "cs": cluster_src,
            "w": works_with(item),
        })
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


def build(directory_html: str, marketplace_text: str) -> dict:
    items = parse_directory(directory_html)
    market = parse_marketplace(marketplace_text)
    records = normalize(items, market)
    return {
        "meta": {
            "generatedAt": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
            "directoryUrl": DIRECTORY_URL,
            "marketplaceUrl": MARKETPLACE_URL,
            "pageCount": page_count(directory_html),
            "count": len(records),
            "marketplaceMatched": sum(1 for r in records if r["s"] in market),
            "withInstalls": sum(1 for r in records if r["i"] is not None),
            "verified": sum(1 for r in records if r["v"]),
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
    ap.add_argument("--marketplace-json", type=Path, help="saved marketplace.json")
    ap.add_argument("--out", type=Path, default=Path(__file__).with_name("plugins.json"))
    args = ap.parse_args(argv)

    html = args.directory_html.read_text("utf-8") if args.directory_html else fetch(DIRECTORY_URL)
    mk = args.marketplace_json.read_text("utf-8") if args.marketplace_json else fetch(MARKETPLACE_URL)
    data = build(html, mk)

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
    print(f"wrote {args.out} : {meta['count']} plugins (page says {meta['pageCount']}), "
          f"{meta['marketplaceMatched']} matched to marketplace categories")
    for key, preset in data["presets"].items():
        picked = sum(1 for r in preset["roles"] if r["pick"])
        print(f"  {preset['label']}: {picked}/{len(preset['roles'])} roles picked")
        for r in preset["roles"]:
            print(f"    {r['label']:<17} {r['pick'] or '— no match':<28} of {len(r['ranked']):>3} "
                  f"why={r['why']} next={r['ranked'][1:4]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
