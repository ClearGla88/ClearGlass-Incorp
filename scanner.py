#!/usr/bin/env python3
"""Passive security scan and branded PDF report.

Passive only: public DNS records, one normal HTTPS page load, one TLS handshake,
and public/licensed data APIs. No port scanning, no login attempts, no fuzzing.
"""
import argparse, datetime as dt, html, json, re, socket, ssl
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from common import BRAND, LIMIT, ROOT, dns_query, env, http, log

DKIM_SELECTORS = ["default", "google", "selector1", "selector2", "k1", "s1", "s2", "mail", "dkim"]
RISKY_PORTS = {21: "FTP", 23: "Telnet", 445: "SMB", 3389: "Remote Desktop", 3306: "MySQL",
               5432: "PostgreSQL", 5900: "VNC", 6379: "Redis", 9200: "Elasticsearch", 27017: "MongoDB"}
WEIGHT = {"critical": 25, "high": 15, "medium": 8, "low": 3}
SECURITY_HEADERS = {  # header: (severity, plain-English fix)
    "strict-transport-security": ("medium", "Add HSTS so browsers always use the encrypted version of the site."),
    "content-security-policy": ("low", "Add a Content-Security-Policy to limit what scripts the site may load."),
    "x-content-type-options": ("low", "Add 'X-Content-Type-Options: nosniff' (one line in the web server config)."),
    "referrer-policy": ("low", "Add a Referrer-Policy so page addresses don't leak to other sites."),
}


def tls_info(domain):
    LIMIT.wait("tls", 2)
    try:
        with socket.create_connection((domain, 443), timeout=10) as sock:
            with ssl.create_default_context().wrap_socket(sock, server_hostname=domain) as s:
                cert = s.getpeercert()
                days = int((ssl.cert_time_to_seconds(cert["notAfter"]) - dt.datetime.now().timestamp()) / 86400)
                return {"version": s.version(), "days_left": days,
                        "issuer": dict(x[0] for x in cert["issuer"]).get("organizationName", "")}
    except (OSError, ssl.SSLError, KeyError, ValueError) as e:
        return {"error": str(e)[:200]}


def http_info(domain):
    r = http("GET", f"https://{domain}", allow_redirects=True)
    plain = http("GET", f"http://{domain}", allow_redirects=False, retries=0)
    return {"headers": {k.lower(): v for k, v in r.headers.items()} if r is not None else None,
            "http_redirects_https": bool(plain is not None and
                                         plain.headers.get("location", "").startswith("https://"))}


def ports_info(ips):
    key = env("SHODAN_API_KEY")  # licensed source; InternetDB's free tier is non-commercial only
    if not key or not ips:
        return {"skipped": "SHODAN_API_KEY not set" if not key else "no A record"}
    r = http("GET", f"https://api.shodan.io/shodan/host/{ips[0]}", params={"key": key, "minify": "true"},
             bucket="shodan", per_sec=1)
    if r is None or r.status_code != 200:
        return {"error": "no data" if r is None else f"HTTP {r.status_code}"}
    d = r.json()
    return {"ports": d.get("ports", []), "vulns": sorted(d.get("vulns", []))[:10]}


def breach_info(domain):
    out = {"site_breaches": [], "accounts_exposed": None}
    r = http("GET", "https://haveibeenpwned.com/api/v3/breaches", params={"domain": domain},
             bucket="hibp", per_sec=0.5)  # free, unauthenticated: was this site itself breached?
    if r is not None and r.status_code == 200:
        out["site_breaches"] = [{"name": b["Name"], "date": b["BreachDate"]} for b in r.json()]
    if env("HIBP_API_KEY"):  # paid; works only for domains verified in your HIBP dashboard
        r = http("GET", f"https://haveibeenpwned.com/api/v3/breacheddomain/{domain}",
                 headers={"hibp-api-key": env("HIBP_API_KEY")}, bucket="hibp", per_sec=0.5)
        if r is not None and r.status_code == 200:
            out["accounts_exposed"] = len(r.json())
    return out


def collect(domain, light=False):
    """Network step. light=True is the cheap lead-enrichment subset (no DKIM/ports/breach)."""
    txt = lambda name, prefix: [t for t in dns_query(name, "TXT") if t.lower().startswith(prefix)]
    raw = {"domain": domain, "scanned_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
           "a": dns_query(domain, "A"), "mx": dns_query(domain, "MX"), "caa": dns_query(domain, "CAA"),
           "spf": txt(domain, "v=spf1"), "dmarc": txt(f"_dmarc.{domain}", "v=dmarc1"),
           "tls": tls_info(domain), "http": http_info(domain)}
    if not light:
        raw["dkim"] = [s for s in DKIM_SELECTORS if dns_query(f"{s}._domainkey.{domain}", "TXT")]
        raw["ports"], raw["breaches"] = ports_info(raw["a"]), breach_info(domain)
    return raw


def analyze(raw):
    """Pure step: turn raw observations into findings, a 0-100 score and a letter grade."""
    f = []
    add = lambda sev, area, title, fix: f.append({"severity": sev, "area": area, "title": title, "fix": fix})
    spf, dmarc = raw.get("spf", []), raw.get("dmarc", [])
    if not spf:
        add("high", "Email", "No SPF record", "Publish an SPF record listing the services allowed to send your email.")
    elif len(spf) > 1:
        add("medium", "Email", "More than one SPF record", "Merge them into one SPF record; two make both invalid.")
    elif "+all" in spf[0] or "?all" in spf[0]:
        add("critical", "Email", "SPF allows anyone to send as you", "End the SPF record with '-all' or '~all'.")
    if not dmarc:
        add("high", "Email", "No DMARC policy", "Publish a DMARC record (start with p=none and a report address).")
    else:
        tags = dict(p.strip().split("=", 1) for p in dmarc[0].split(";") if "=" in p)
        if tags.get("p", "none").lower() == "none":
            add("medium", "Email", "DMARC is in monitor-only mode", "Move DMARC to p=quarantine, then p=reject.")
        if "rua" not in tags:
            add("low", "Email", "DMARC reports are not collected", "Add rua=mailto:... so you see who sends as you.")
    if "dkim" in raw and not raw["dkim"] and raw.get("mx", ["0 ."]) != ["0 ."]:  # "0 ." = no mail
        add("medium", "Email", "DKIM not found on common selectors",
            "Confirm DKIM signing is on in your email provider (a custom selector may hide it from this check).")
    tls = raw.get("tls", {})
    if "error" in tls:
        add("critical", "Web", "HTTPS failed or certificate is invalid", "Install a valid certificate (free via Let's Encrypt).")
    else:
        if tls.get("days_left", 99) < 30:
            add("high" if tls["days_left"] < 14 else "medium", "Web", f"Certificate expires in {tls['days_left']} days",
                "Renew the certificate and turn on automatic renewal.")
        if tls.get("version") in ("TLSv1", "TLSv1.1", "SSLv3"):
            add("high", "Web", f"Outdated encryption ({tls['version']})", "Allow only TLS 1.2 and 1.3.")
    web = raw.get("http", {})
    headers = web.get("headers")
    if headers is not None:
        if not web.get("http_redirects_https"):
            add("medium", "Web", "Site does not force HTTPS", "Redirect every http:// address to https://.")
        for h, (sev, fix) in SECURITY_HEADERS.items():
            if h not in headers:
                add(sev, "Web", f"Missing {h} header", fix)
        if re.search(r"\d", headers.get("server", "") + headers.get("x-powered-by", "")):
            add("low", "Web", "Server software version is published", "Hide version numbers in Server/X-Powered-By headers.")
    if not raw.get("caa") and raw.get("a"):
        add("low", "DNS", "No CAA record", "Add a CAA record naming the certificate authority you use.")
    ports = raw.get("ports", {})
    exposed = [f"{p} ({RISKY_PORTS[p]})" for p in ports.get("ports", []) if p in RISKY_PORTS]
    if exposed:
        add("high", "Exposure", "Risky services reachable from the internet: " + ", ".join(exposed),
            "Close these ports at the firewall or put them behind a VPN.")
    if ports.get("vulns"):
        add("high", "Exposure", f"Public data lists {len(ports['vulns'])} known vulnerabilities (CVEs)",
            "Patch the listed software; we confirm each item with you before acting.")
    br = raw.get("breaches", {})
    if br.get("site_breaches"):
        add("medium", "Exposure", "This website appears in a public breach list", "Force password resets and review the incident.")
    if br.get("accounts_exposed"):
        add("high", "Exposure", f"{br['accounts_exposed']} company email accounts appear in breaches",
            "Reset those passwords and turn on multi-factor sign-in.")
    f.sort(key=lambda x: -WEIGHT[x["severity"]])
    score = max(0, 100 - sum(WEIGHT[x["severity"]] for x in f))
    grade = next(g for cut, g in ((90, "A"), (80, "B"), (70, "C"), (60, "D"), (0, "F")) if score >= cut)
    return {"findings": f, "score": score, "grade": grade}


def md_to_pdf(md, path):
    """Minimal Markdown to PDF: #, ##, ###, bullets, | tables |, **bold**, page breaks."""
    st, story, table = getSampleStyleSheet(), [], []
    inline = lambda t: re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(t, quote=False))

    def flush():
        if table:
            head = ParagraphStyle("head", parent=st["BodyText"], textColor=colors.white, fontName="Helvetica-Bold")
            t = Table([[Paragraph(inline(c), head if i == 0 else st["BodyText"]) for c in r]
                       for i, r in enumerate(table)], repeatRows=1)
            t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                                   ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0b1f33")),
                                   ("VALIGN", (0, 0), (-1, -1), "TOP")]))
            story.extend([t, Spacer(1, 8)])
            table.clear()
    for line in md.splitlines():
        s = line.strip()
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in cells):
                table.append(cells)
            continue
        flush()
        if s == "<!-- pagebreak -->":
            story.append(PageBreak())
        elif s.startswith("#"):
            level = len(s) - len(s.lstrip("#"))
            story.append(Paragraph(inline(s.lstrip("# ")), st[{1: "Title", 2: "Heading2"}.get(level, "Heading3")]))
        elif s.startswith("- "):
            story.append(Paragraph(inline(s[2:]), st["BodyText"], bulletText="•"))
        elif s:
            story.append(Paragraph(inline(s), st["BodyText"]))
    flush()

    def footer(canvas, doc):
        canvas.setFont("Helvetica", 8)
        canvas.drawString(54, 30, f"{BRAND['name']} | {BRAND['company']} | Confidential")
        canvas.drawRightString(558, 30, f"Page {doc.page}")
    SimpleDocTemplate(str(path), pagesize=letter, title=f"{BRAND['name']} report").build(
        story, onFirstPage=footer, onLaterPages=footer)


def diff(prev, cur):
    before, now = {x["title"] for x in prev["findings"]}, {x["title"] for x in cur["findings"]}
    return {"new": sorted(now - before), "resolved": sorted(before - now), "score_change": cur["score"] - prev["score"]}


def run(domain, out_dir, raw=None, prev=None, client=""):
    """Scan (or reuse saved raw data), write <domain>-<date>.json and .pdf. Returns the result dict."""
    raw = raw or collect(domain)
    result = {"raw": raw, **analyze(raw)}
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = str(out_dir / f"{domain}-{raw['scanned_at'][:10]}")
    Path(stem + ".json").write_text(json.dumps(result, indent=2))
    tpl = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=False).get_template("report.md.j2")
    md = tpl.render(r=result, brand=BRAND, client=client or domain, diff=diff(prev, result) if prev else None)
    Path(stem + ".md").write_text(md)
    md_to_pdf(md, stem + ".pdf")
    log.info("%s: score %s (%s), %d findings -> %s.pdf", domain, result["score"], result["grade"],
             len(result["findings"]), stem)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Passive scan + PDF report")
    ap.add_argument("domain")
    ap.add_argument("--out", default="reports")
    ap.add_argument("--raw", help="re-render from a saved raw JSON (no network)")
    ap.add_argument("--prev", help="last month's result JSON, for a change summary")
    ap.add_argument("--client", default="")
    a = ap.parse_args()
    load = lambda p: json.loads(Path(p).read_text()) if p else None
    raw = load(a.raw)
    run(a.domain, a.out, raw=raw.get("raw", raw) if raw else None, prev=load(a.prev), client=a.client)
