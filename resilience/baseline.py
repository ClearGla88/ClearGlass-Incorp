#!/usr/bin/env python3
"""Read-only resilience baseline for a domain ClearGlass owns.

Collects DNS (through DNS-over-HTTPS), email-authentication, TLS and
publishing-surface evidence for one domain, writes it as JSON with a SHA-256
manifest, and prints a findings table.

Exit code 1 means an availability check failed (the site, its DNS, DNSSEC
validation or its certificate). Posture findings (MX, SPF, DMARC, DKIM, CAA,
IPv6, feeds) are reported as warnings and never fail the run, so a scheduled
monitor only alerts on outages and drift.

Standard library only. Every request is an ordinary DNS-over-HTTPS query or
HTTPS GET through the environment's configured proxy, if any. Run it only
against domains we own, and no more often than every 5 minutes.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import http.client
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Callable, Iterable

VERSION = "1.0.0"
DOH_URL = "https://dns.google/resolve"
USER_AGENT = f"clearglass-resilience-baseline/{VERSION}"
RRTYPE = {
    "A": 1, "NS": 2, "CNAME": 5, "SOA": 6, "MX": 15, "TXT": 16,
    "AAAA": 28, "DS": 43, "DNSKEY": 48, "HTTPS": 65, "CAA": 257,
}
DEFAULT_DKIM_SELECTORS = ("google", "selector1", "selector2", "default")
DEFAULT_PATHS = ("/", "/robots.txt", "/sitemap.xml", "/feed.xml", "/.well-known/security.txt")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,})")
SERVFAIL = 2
NXDOMAIN = 3

Resolver = Callable[[str, str], dict]


@dataclass
class Check:
    name: str
    status: str  # pass | warn | fail
    kind: str  # availability | posture
    detail: str
    evidence: list = field(default_factory=list)


# ---------------------------------------------------------------- parsing

def unquote_txt(data: str) -> str:
    """Join a TXT record's quoted character-strings into one string."""
    data = data.strip()
    if not data.startswith('"'):
        return data
    return "".join(re.findall(r'"((?:[^"\\]|\\.)*)"', data))


def answers(resp: dict, rtype: str) -> list[str]:
    """Answer data of one record type, ignoring RRSIGs and CNAME hops."""
    want = RRTYPE[rtype]
    out = [a.get("data", "") for a in resp.get("Answer", []) or [] if a.get("type") == want]
    return [unquote_txt(x) for x in out] if rtype == "TXT" else out


def spf_records(txts: Iterable[str]) -> list[str]:
    return [t for t in txts if t.lower().split(" ", 1)[0] == "v=spf1"]


def parse_dmarc(record: str) -> dict[str, str]:
    tags: dict[str, str] = {}
    for part in record.split(";"):
        if "=" in part:
            key, value = part.split("=", 1)
            tags[key.strip().lower()] = value.strip()
    return tags


def classify_mx(mx: list[str]) -> str:
    """'missing', 'null' (RFC 7505, mail refused) or 'present'."""
    if not mx:
        return "missing"
    parts = [m.split() for m in mx]
    if len(parts) == 1 and len(parts[0]) == 2 and parts[0][0] == "0" and parts[0][1] in (".", ""):
        return "null"
    return "present"


def redact(text: str) -> str:
    """Hide the local part of every email address (keep the domain)."""
    return EMAIL_RE.sub(lambda m: f"***@{m.group(1)}", text)


# ---------------------------------------------------------------- DNS

def doh_resolver(url: str = DOH_URL, timeout: float = 15.0) -> Resolver:
    def resolve(name: str, rtype: str) -> dict:
        query = urllib.parse.urlencode({"name": name, "type": rtype, "do": "1"})
        req = urllib.request.Request(
            f"{url}?{query}", headers={"accept": "application/dns-json", "user-agent": USER_AGENT}
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.load(resp)
    return resolve


def collect_dns(domain: str, www: str, resolve: Resolver, dkim_selectors: Iterable[str]) -> dict:
    queries = [
        (domain, "NS"), (domain, "SOA"), (domain, "DS"), (domain, "DNSKEY"),
        (domain, "A"), (domain, "AAAA"), (domain, "CAA"), (domain, "HTTPS"),
        (www, "A"), (www, "AAAA"), (www, "CNAME"),
        (domain, "MX"), (domain, "TXT"), (f"_dmarc.{domain}", "TXT"),
    ]
    for sel in dkim_selectors:
        queries += [(f"{sel}._domainkey.{domain}", "TXT"), (f"{sel}._domainkey.{domain}", "CNAME")]
    out: dict[str, dict] = {}
    for name, rtype in queries:
        key = f"{name} {rtype}"
        try:
            resp = resolve(name, rtype)
            out[key] = {
                "status": resp.get("Status"),
                "ad": bool(resp.get("AD")),
                "answers": answers(resp, rtype),
                "ttl": [a.get("TTL") for a in resp.get("Answer", []) or [] if a.get("type") == RRTYPE[rtype]],
            }
        except Exception as exc:  # network error: record it, the checks decide
            out[key] = {"status": None, "ad": False, "answers": [], "ttl": [], "error": repr(exc)}
    return out


def dns_checks(domain: str, www: str, dns: dict, expect_ns: Iterable[str] = (),
               dkim_selectors: Iterable[str] = DEFAULT_DKIM_SELECTORS) -> list[Check]:
    def rec(name: str, rtype: str) -> dict:
        return dns.get(f"{name} {rtype}", {"status": None, "ad": False, "answers": []})

    checks: list[Check] = []
    ns = sorted(a.rstrip(".").lower() for a in rec(domain, "NS")["answers"])
    expected = sorted(n.rstrip(".").lower() for n in expect_ns)
    if not ns:
        checks.append(Check("delegation", "fail", "availability", "No NS records returned", [rec(domain, "NS")]))
    elif expected and ns != expected:
        checks.append(Check("delegation", "fail", "availability",
                            f"Nameservers changed: expected {expected}, got {ns}", ns))
    else:
        providers = sorted({".".join(n.split(".")[-2:]) for n in ns})
        status = "warn" if len(providers) == 1 else "pass"
        checks.append(Check("delegation", status, "posture",
                            f"{len(ns)} nameservers at {len(providers)} provider(s): {', '.join(providers)}", ns))

    servfail = [k for k, v in dns.items() if v.get("status") == SERVFAIL]
    ds = rec(domain, "DS")["answers"]
    ad = rec(domain, "SOA")["ad"] or rec(domain, "A")["ad"]
    if servfail:
        checks.append(Check("dnssec", "fail", "availability",
                            "SERVFAIL from a validating resolver (possible broken DNSSEC chain)", servfail))
    elif ds and ad:
        checks.append(Check("dnssec", "pass", "availability", "Signed and validating (DS at parent, AD flag set)", ds))
    elif ds:
        checks.append(Check("dnssec", "fail", "availability", "DS at parent but answers not validated", ds))
    else:
        checks.append(Check("dnssec", "warn", "posture", "Zone is not signed (no DS record)", []))

    apex_a = rec(domain, "A")["answers"]
    checks.append(Check("apex-ipv4", "pass" if apex_a else "fail", "availability",
                        f"{len(apex_a)} A record(s)" if apex_a else "Apex has no A record", apex_a))
    apex_aaaa = rec(domain, "AAAA")["answers"]
    checks.append(Check("apex-ipv6", "pass" if apex_aaaa else "warn", "posture",
                        f"{len(apex_aaaa)} AAAA record(s)" if apex_aaaa else "Apex has no AAAA record (no IPv6)",
                        apex_aaaa))
    www_a = rec(www, "A")["answers"]
    checks.append(Check("www-resolves", "pass" if www_a else "fail", "availability",
                        f"{www} resolves ({len(www_a)} A)" if www_a else f"{www} does not resolve",
                        rec(www, "CNAME")["answers"] + www_a))

    mx = rec(domain, "MX")["answers"]
    mx_kind = classify_mx(mx)
    if mx_kind == "missing":
        checks.append(Check("mx", "warn", "posture",
                            "No MX record: mail to this domain falls back to the apex A record and is not "
                            "delivered. Publish the mail provider's MX, or a null MX (RFC 7505) if the "
                            "domain receives no mail", []))
    else:
        checks.append(Check("mx", "pass", "posture",
                            "Null MX: domain refuses mail" if mx_kind == "null" else f"{len(mx)} MX record(s)", mx))

    spf = spf_records(rec(domain, "TXT")["answers"])
    if not spf:
        checks.append(Check("spf", "warn", "posture", "No SPF record", []))
    elif len(spf) > 1:
        checks.append(Check("spf", "warn", "posture", "More than one SPF record (permerror)", spf))
    else:
        checks.append(Check("spf", "pass", "posture", spf[0], spf))
    parked = mx_kind == "null" and len(spf) == 1 and spf[0].split() == ["v=spf1", "-all"]

    dmarc_txt = [t for t in rec(f"_dmarc.{domain}", "TXT")["answers"] if t.lower().startswith("v=dmarc1")]
    if not dmarc_txt:
        checks.append(Check("dmarc", "warn", "posture", "No DMARC record", []))
    else:
        policy = parse_dmarc(dmarc_txt[0]).get("p", "").lower()
        status = "pass" if policy in ("quarantine", "reject") else "warn"
        detail = f"DMARC policy p={policy or 'missing'}"
        if status == "warn":
            detail += ": receivers are not told to reject mail that spoofs this domain"
        checks.append(Check("dmarc", status, "posture", detail, [redact(t) for t in dmarc_txt]))

    found = []
    for sel in dkim_selectors:
        name = f"{sel}._domainkey.{domain}"
        if rec(name, "TXT")["answers"] or rec(name, "CNAME")["answers"]:
            found.append(sel)
    if parked:
        checks.append(Check("dkim", "pass", "posture", "Parked mail domain: DKIM not needed", []))
    else:
        checks.append(Check("dkim", "pass" if found else "warn", "posture",
                            f"DKIM key at selector(s): {', '.join(found)}" if found
                            else f"No DKIM key at selectors checked: {', '.join(dkim_selectors)}", found))

    caa = rec(domain, "CAA")["answers"]
    checks.append(Check("caa", "pass" if caa else "warn", "posture",
                        f"{len(caa)} CAA record(s)" if caa else "No CAA record: any CA may issue certificates",
                        caa))
    return checks


# ---------------------------------------------------------------- HTTP / TLS

def _ssl_context() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    for var in ("SSL_CERT_FILE", "REQUESTS_CA_BUNDLE"):
        path = os.environ.get(var)
        if path and Path(path).is_file():
            ctx.load_verify_locations(cafile=path)
    return ctx


def fetch(url: str, timeout: float = 20.0) -> dict:
    req = urllib.request.Request(url, headers={"user-agent": USER_AGENT})
    start = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=_ssl_context()) as resp:
            body = resp.read()
            return {
                "url": url, "final_url": resp.geturl(), "status": resp.status,
                "seconds": round(time.monotonic() - start, 3), "bytes": len(body),
                "content_type": resp.headers.get("content-type"), "server": resp.headers.get("server"),
                "body": body.decode("utf-8", errors="replace"),
            }
    except urllib.error.HTTPError as exc:
        return {"url": url, "status": exc.code, "seconds": round(time.monotonic() - start, 3), "body": ""}
    except Exception as exc:
        return {"url": url, "status": None, "seconds": round(time.monotonic() - start, 3),
                "error": repr(exc), "body": ""}


def fetch_cert(host: str, port: int = 443, timeout: float = 15.0) -> dict:
    """Peer certificate as served, through the HTTPS proxy when one is set."""
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    ctx = _ssl_context()
    if proxy:
        p = urllib.parse.urlsplit(proxy)
        conn = http.client.HTTPSConnection(p.hostname, p.port or 80, timeout=timeout, context=ctx)
        conn.set_tunnel(host, port)
    else:
        conn = http.client.HTTPSConnection(host, port, timeout=timeout, context=ctx)
    try:
        conn.connect()
        cert = conn.sock.getpeercert()
    finally:
        conn.close()
    not_after = cert.get("notAfter")
    expires = dt.datetime.fromtimestamp(ssl.cert_time_to_seconds(not_after), tz=dt.timezone.utc)
    issuer = {k: v for part in cert.get("issuer", ()) for k, v in part}
    return {"host": host, "not_after": expires.isoformat(), "issuer": issuer.get("organizationName"),
            "issuer_cn": issuer.get("commonName"),
            "san": [v for k, v in cert.get("subjectAltName", ()) if k == "DNS"]}


def days_until(iso: str, now: dt.datetime) -> float:
    return (dt.datetime.fromisoformat(iso) - now).total_seconds() / 86400


def parse_security_txt_expires(body: str) -> str | None:
    match = re.search(r"^Expires:\s*(\S+)", body, re.MULTILINE | re.IGNORECASE)
    if not match:
        return None
    return match.group(1).replace("Z", "+00:00")


def web_checks(responses: list[dict], cert: dict | None, now: dt.datetime) -> list[Check]:
    checks: list[Check] = []
    by_path = {urllib.parse.urlsplit(r["url"]).path: r for r in responses}
    home = by_path.get("/")
    if home is not None:
        ok = home.get("status") == 200
        checks.append(Check("homepage", "pass" if ok else "fail", "availability",
                            f"HTTP {home.get('status')} in {home.get('seconds')} s"
                            + ("" if ok else f" {home.get('error', '')}"),
                            [{k: home.get(k) for k in ("final_url", "server", "seconds")}]))
    if cert is not None:
        left = days_until(cert["not_after"], now)
        status = "fail" if left < 14 else "warn" if left < 30 else "pass"
        checks.append(Check("certificate", status, "availability",
                            f"{cert.get('issuer')} certificate, {left:.0f} days left", [cert]))
    for path, label in (("/robots.txt", "robots"), ("/sitemap.xml", "sitemap"), ("/feed.xml", "feed")):
        r = by_path.get(path)
        if r is None:
            continue
        if r.get("status") != 200:
            checks.append(Check(label, "warn", "posture", f"{path} returned HTTP {r.get('status')}", []))
            continue
        if label == "sitemap":
            n = r["body"].count("<loc>")
            checks.append(Check(label, "pass", "posture", f"{n} URLs listed", [n]))
        elif label == "feed":
            n = len(re.findall(r"<entry[\s>]|<item[\s>]", r["body"]))
            checks.append(Check(label, "pass", "posture", f"{n} entries", [n]))
        else:
            checks.append(Check(label, "pass", "posture", "Present", []))
    sec = by_path.get("/.well-known/security.txt")
    if sec is not None:
        expires = parse_security_txt_expires(sec.get("body", "")) if sec.get("status") == 200 else None
        if not expires:
            checks.append(Check("security-txt", "warn", "posture", "security.txt missing or has no Expires", []))
        else:
            left = days_until(expires, now)
            status = "warn" if left < 30 else "pass"
            checks.append(Check("security-txt", status, "posture", f"Expires in {left:.0f} days", [expires]))
    if home is not None and home.get("status") == 200:
        body = home.get("body", "")
        canon = re.search(r'<link[^>]+rel="?canonical"?[^>]*>', body, re.IGNORECASE)
        feed_link = re.search(r'<link[^>]+type="application/(?:rss|atom)\+xml"[^>]*>', body, re.IGNORECASE)
        checks.append(Check("canonical-tag", "pass" if canon else "warn", "posture",
                            "Homepage declares a canonical URL" if canon else "No canonical tag on homepage", []))
        checks.append(Check("feed-autodiscovery", "pass" if feed_link else "warn", "posture",
                            "Homepage links its feed" if feed_link else
                            "Homepage has no <link rel=alternate> pointing at the feed", []))
    return checks


# ---------------------------------------------------------------- run

def run(domain: str, *, www: str | None = None, resolve: Resolver | None = None,
        expect_ns: Iterable[str] = (), dkim_selectors: Iterable[str] = DEFAULT_DKIM_SELECTORS,
        paths: Iterable[str] = DEFAULT_PATHS, vantage: str = "unspecified",
        fetcher: Callable[[str], dict] = fetch, cert_fetcher: Callable[[str], dict] | None = fetch_cert,
        now: dt.datetime | None = None) -> dict:
    now = now or dt.datetime.now(dt.timezone.utc)
    www = www or f"www.{domain}"
    resolve = resolve or doh_resolver()
    dkim_selectors = tuple(dkim_selectors)
    dns = collect_dns(domain, www, resolve, dkim_selectors)
    responses = [fetcher(f"https://{www}{p}") for p in paths]
    cert = None
    cert_error = None
    if cert_fetcher is not None:
        try:
            cert = cert_fetcher(www)
        except Exception as exc:
            cert_error = repr(exc)
    checks = dns_checks(domain, www, dns, expect_ns, dkim_selectors) + web_checks(responses, cert, now)
    if cert_error:
        checks.append(Check("certificate", "fail", "availability", f"Could not read certificate: {cert_error}", []))
    failed = [c.name for c in checks if c.kind == "availability" and c.status == "fail"]
    return {
        "tool": "clearglass-resilience-baseline", "version": VERSION,
        "domain": domain, "www": www, "captured_at": now.isoformat(timespec="seconds"),
        "vantage": vantage, "resolver": DOH_URL,
        "dns": dns,
        "http": [{k: v for k, v in r.items() if k != "body"} for r in responses],
        "tls": cert,
        "checks": [asdict(c) for c in checks],
        "summary": {
            "availability_ok": not failed,
            "availability_failures": failed,
            "posture_warnings": [c.name for c in checks if c.kind == "posture" and c.status == "warn"],
        },
    }


def write_evidence(report: dict, out_dir: Path, *, redact_output: bool = True) -> Path:
    stamp = report["captured_at"].replace(":", "").replace("+0000", "Z")
    target = out_dir / stamp
    target.mkdir(parents=True, exist_ok=True)
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if redact_output:
        text = redact(text)
    (target / "baseline.json").write_text(text, encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    (target / "SHA256SUMS").write_text(f"{digest}  baseline.json\n", encoding="utf-8")
    return target


def format_table(report: dict) -> str:
    rows = [f"{'status':<6} {'kind':<12} {'check':<19} detail"]
    order = {"fail": 0, "warn": 1, "pass": 2}
    for c in sorted(report["checks"], key=lambda c: (order[c["status"]], c["kind"], c["name"])):
        rows.append(f"{c['status']:<6} {c['kind']:<12} {c['name']:<19} {redact(c['detail'])}")
    return "\n".join(rows)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--domain", required=True, help="registered domain we own, e.g. clearglassinc.com")
    ap.add_argument("--www", help="web host to test (default: www.<domain>)")
    ap.add_argument("--expect-ns", action="append", default=[], help="expected nameserver (repeat); drift fails")
    ap.add_argument("--dkim-selector", action="append", default=[], help="DKIM selector to check (repeat)")
    ap.add_argument("--vantage", default="unspecified", help="label for where this run happened")
    ap.add_argument("--out", type=Path, help="write evidence under this directory")
    ap.add_argument("--no-redact", action="store_true", help="keep email addresses in the evidence file")
    args = ap.parse_args(argv)
    report = run(args.domain, www=args.www, expect_ns=args.expect_ns,
                 dkim_selectors=args.dkim_selector or DEFAULT_DKIM_SELECTORS, vantage=args.vantage)
    print(format_table(report))
    if args.out:
        target = write_evidence(report, args.out, redact_output=not args.no_redact)
        print(f"\nEvidence written to {target}")
    return 0 if report["summary"]["availability_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
