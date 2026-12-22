#!/usr/bin/env python3
"""Lead engine: niche + city -> enriched, scored CSV + draft cold emails (never sent).

Source: OpenStreetMap via the Overpass API (open data, ODbL; keep the attribution and
respect the usage policy). Only businesses that publish a website are kept.
"""
import argparse, csv, datetime as dt, json
from email.message import EmailMessage
from pathlib import Path
from urllib.parse import urlparse

from common import ADDRESS_PLACEHOLDER, BRAND, ROOT, env, http, log
from scanner import WEIGHT, analyze, collect

NICHES = {  # OSM tag filters per niche
    "law": '["office"="lawyer"]',
    "clinic": '["amenity"~"^(clinic|doctors|dentist)$"]',
    "accounting": '["office"~"^(accountant|tax_advisor)$"]',
    "agency": '["office"~"^(advertising_agency|marketing)$"]',
    "contractor": '["craft"~"^(electrician|plumber|hvac|roofer|carpenter)$"]',
}
PITCH = {  # finding title prefix -> why it matters, in one sentence
    "No DMARC": "Without it, anyone can send email that looks like it came from your firm.",
    "No SPF": "That makes it easier to fake email from your address and harder for your real email to land.",
    "SPF allows": "That lets any server on the internet send mail as you.",
    "DMARC is in monitor": "Spoofed email is reported but not blocked yet.",
    "HTTPS failed": "Visitors see a security warning before your site loads.",
    "Certificate expires": "When it lapses, browsers will warn visitors away from your site.",
    "Site does not force": "Some visitors still land on the unencrypted version of the site.",
}


def fetch_osm(niche, city, limit, area_id=None):
    area = f"area({area_id})" if area_id else f'area["name"="{city}"]["boundary"="administrative"]'
    q = (f'[out:json][timeout:90];{area}->.a;nwr{NICHES[niche]}["website"](area.a);out tags {limit};')
    r = http("POST", env("OVERPASS_URL", "https://overpass-api.de/api/interpreter"), data={"data": q},
             bucket="overpass", per_sec=0.2, timeout=120)
    if r is None or r.status_code != 200:
        raise SystemExit(f"Overpass request failed: {'no response' if r is None else r.status_code}")
    rows = []
    for el in r.json().get("elements", []):
        t = el.get("tags", {})
        host = (urlparse(t["website"] if "//" in t["website"] else "//" + t["website"]).hostname or "").lower()
        rows.append({"name": t.get("name", ""), "domain": host.removeprefix("www."),
                     "email": t.get("email") or t.get("contact:email", ""),  # only if publicly published
                     "phone": t.get("phone") or t.get("contact:phone", ""), "city": t.get("addr:city", city),
                     "source": f"OpenStreetMap {el['type']}/{el['id']}"})
    return rows


def suppressed():
    p = ROOT / "suppression.txt"  # one email or domain per line; opt-outs go here
    return {l.strip().lower() for l in p.read_text().splitlines() if l.strip()} if p.exists() else set()


def draft(lead, findings, outdir):
    top = [f for f in findings if f["severity"] in ("critical", "high", "medium")][:2]
    if not top:
        return None
    why = next((v for k, v in PITCH.items() if top[0]["title"].startswith(k)), top[0]["fix"])
    also = f" I also saw: {top[1]['title']}." if len(top) > 1 else ""
    body = (f"Hi {lead['name'] or 'there'} team,\n\n"
            f"I ran a quick public check of {lead['domain']} (DNS and web settings only, nothing intrusive) "
            f"and noticed: {top[0]['title']}.\n"
            f"{why}{also}\n"
            f"Most of this is a short fix for whoever manages your IT.\n"
            f"Want me to send what I found, or take 15 minutes to walk through it? {BRAND['booking']}\n\n"
            f"{env('SENDER_NAME', '[Your name]')}, {BRAND['company']}\n{BRAND['address']}\n\n"
            f"Not interested? Reply \"stop\" and I won't email you again.\n")
    msg = EmailMessage()
    blocked = BRAND["address"] == ADDRESS_PLACEHOLDER
    msg["Subject"] = ("[BLOCKED: set BRAND_ADDRESS] " if blocked else "") + f"Quick note about {lead['domain']}'s email security"
    msg["From"] = f"{env('SENDER_NAME', BRAND['company'])} <{BRAND['email']}>"
    msg["To"] = lead["email"] or "UNKNOWN - find a published business address before sending"
    msg["X-Shield-Status"] = "DRAFT - requires human approval"
    msg.set_content(body)
    path = outdir / f"{lead['domain']}.eml"
    path.write_bytes(bytes(msg))
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--niche", choices=NICHES, default="law")
    ap.add_argument("--city", default="")
    ap.add_argument("--area-id", help="Overpass area id if the city name is ambiguous")
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--input", help="CSV with name,domain,email instead of OpenStreetMap")
    ap.add_argument("--raw-dir", help="offline test: read <domain>.json raw scans from here")
    ap.add_argument("--no-enrich", action="store_true")
    a = ap.parse_args()
    if a.input:
        leads = list(csv.DictReader(open(a.input, newline="")))
    elif a.city or a.area_id:
        leads = fetch_osm(a.niche, a.city, a.limit, a.area_id)
    else:
        ap.error("give --city (or --area-id) or --input")
    stop, seen, out = suppressed(), set(), []
    day = dt.date.today().isoformat()
    drafts = ROOT / "drafts" / day
    drafts.mkdir(parents=True, exist_ok=True)
    for lead in leads:
        d = lead.get("domain", "").strip().lower()
        if not d or d in seen or d in stop or lead.get("email", "").lower() in stop:
            continue
        seen.add(d)
        lead.update(score=0, findings="", draft="")
        if not a.no_enrich:
            try:
                raw = json.loads((Path(a.raw_dir) / f"{d}.json").read_text()) if a.raw_dir else collect(d, light=True)
                res = analyze(raw)
                lead["score"] = sum(WEIGHT[f["severity"]] for f in res["findings"])  # higher = more to fix
                lead["findings"] = "; ".join(f["title"] for f in res["findings"][:5])
                lead["draft"] = str(draft(lead, res["findings"], drafts) or "")
            except Exception as e:  # one bad domain must not stop the batch
                log.error("enrich %s failed: %s", d, e)
        out.append(lead)
    out.sort(key=lambda l: -l["score"])
    csv_path = ROOT / "leads" / f"leads-{a.niche}-{(a.city or 'input').replace(' ', '_')}-{day}.csv"
    csv_path.parent.mkdir(exist_ok=True)
    with open(csv_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0].keys()) if out else ["domain"], extrasaction="ignore")
        w.writeheader()
        w.writerows(out)
    log.info("%d leads -> %s; %d drafts in %s (NOT sent)", len(out), csv_path,
             sum(1 for l in out if l["draft"]), drafts)


if __name__ == "__main__":
    main()
