"""Tests for resilience/baseline.py (read-only domain resilience baseline). No network."""

from __future__ import annotations

import datetime as dt
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "resilience_baseline", Path(__file__).resolve().parents[1] / "resilience" / "baseline.py"
)
rb = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = rb  # dataclasses look the module up while the class is built
_SPEC.loader.exec_module(rb)

NOW = dt.datetime(2026, 12, 1, 12, 0, tzinfo=dt.timezone.utc)
DOMAIN, WWW = "example.org", "www.example.org"


def fake_resolver(records: dict, status: dict | None = None, ad: bool = True):
    """records: {(name, type): [data, ...]}; status: {(name, type): rcode}."""
    status = status or {}

    def resolve(name: str, rtype: str) -> dict:
        data = records.get((name, rtype), [])
        rcode = status.get((name, rtype), 0)
        return {
            "Status": rcode,
            "AD": ad and rcode == 0,
            "Answer": [{"type": rb.RRTYPE[rtype], "TTL": 300, "data": d} for d in data],
        }

    return resolve


def observed_records() -> dict:
    """Shape of the live clearglassinc.com zone on 2026-12-01, with a placeholder domain."""
    return {
        (DOMAIN, "NS"): ["becky.ns.cloudflare.com.", "jarred.ns.cloudflare.com."],
        (DOMAIN, "SOA"): ["becky.ns.cloudflare.com. dns.cloudflare.com. 1 10000 2400 604800 1800"],
        (DOMAIN, "DS"): ["2371 13 2 C9FC"],
        (DOMAIN, "A"): ["185.199.108.153", "185.199.109.153", "185.199.110.153", "185.199.111.153"],
        (WWW, "CNAME"): ["example.github.io."],
        (WWW, "A"): ["185.199.108.153"],
        (DOMAIN, "TXT"): ['"v=spf1 include:spf.protection.outlook.com -all"', "google-site-verification=x"],
        (f"_dmarc.{DOMAIN}", "TXT"): ["v=DMARC1; p=none; rua=mailto:someone@gmail.com"],
    }


def by_name(checks):
    return {c.name: c for c in checks}


def test_unquote_txt_joins_character_strings():
    assert rb.unquote_txt('"v=spf1 include:_spf.google.com " "~all"') == "v=spf1 include:_spf.google.com ~all"
    assert rb.unquote_txt("plain text") == "plain text"


def test_classify_mx():
    assert rb.classify_mx([]) == "missing"
    assert rb.classify_mx(["0 ."]) == "null"
    assert rb.classify_mx(["10 mx.example.net."]) == "present"


def test_redact_hides_local_part_only():
    assert rb.redact("rua=mailto:someone@gmail.com; x") == "rua=mailto:***@gmail.com; x"


def test_observed_zone_has_posture_warnings_but_no_outage():
    resolve = fake_resolver(observed_records())
    dns = rb.collect_dns(DOMAIN, WWW, resolve, rb.DEFAULT_DKIM_SELECTORS)
    checks = by_name(rb.dns_checks(DOMAIN, WWW, dns))
    assert checks["dnssec"].status == "pass"
    assert checks["delegation"].status == "warn" and "1 provider" in checks["delegation"].detail
    assert checks["mx"].status == "warn" and "RFC 7505" in checks["mx"].detail
    assert checks["dmarc"].status == "warn" and "p=none" in checks["dmarc"].detail
    assert checks["dmarc"].evidence == ["v=DMARC1; p=none; rua=mailto:***@gmail.com"]
    assert checks["dkim"].status == "warn"
    assert checks["caa"].status == "warn"
    assert checks["apex-ipv6"].status == "warn"
    assert all(c.status != "fail" for c in checks.values())


def test_parked_mail_domain_passes_mail_checks():
    records = observed_records()
    records[(DOMAIN, "MX")] = ["0 ."]
    records[(DOMAIN, "TXT")] = ["v=spf1 -all"]
    records[(f"_dmarc.{DOMAIN}", "TXT")] = ["v=DMARC1; p=reject; adkim=s; aspf=s"]
    dns = rb.collect_dns(DOMAIN, WWW, fake_resolver(records), rb.DEFAULT_DKIM_SELECTORS)
    checks = by_name(rb.dns_checks(DOMAIN, WWW, dns))
    assert [checks[n].status for n in ("mx", "spf", "dmarc", "dkim")] == ["pass"] * 4
    assert "Parked" in checks["dkim"].detail


def test_nameserver_drift_fails_availability():
    dns = rb.collect_dns(DOMAIN, WWW, fake_resolver(observed_records()), ())
    check = by_name(rb.dns_checks(DOMAIN, WWW, dns, expect_ns=["ns1.other.net", "ns2.other.net"]))["delegation"]
    assert (check.status, check.kind) == ("fail", "availability")


def test_servfail_marks_dnssec_failure():
    resolve = fake_resolver(observed_records(), status={(DOMAIN, "A"): rb.SERVFAIL})
    dns = rb.collect_dns(DOMAIN, WWW, resolve, ())
    checks = by_name(rb.dns_checks(DOMAIN, WWW, dns))
    assert (checks["dnssec"].status, checks["dnssec"].kind) == ("fail", "availability")


def test_duplicate_spf_is_flagged():
    records = observed_records()
    records[(DOMAIN, "TXT")] = ["v=spf1 -all", "v=spf1 include:x.example -all"]
    dns = rb.collect_dns(DOMAIN, WWW, fake_resolver(records), ())
    assert "permerror" in by_name(rb.dns_checks(DOMAIN, WWW, dns))["spf"].detail


def ok_fetcher(url: str) -> dict:
    bodies = {
        "/": '<html><head><link rel="canonical" href="https://www.example.org/"/></head></html>',
        "/robots.txt": "User-agent: *\nAllow: /\n",
        "/sitemap.xml": "<urlset><url><loc>a</loc></url><url><loc>b</loc></url></urlset>",
        "/feed.xml": "<feed><entry><id>1</id></entry><entry><id>2</id></entry><entry><id>3</id></entry></feed>",
        "/.well-known/security.txt": "Contact: mailto:sec@example.org\nExpires: 2027-07-30T23:59:59Z\n",
    }
    path = url.split(WWW, 1)[1]
    return {"url": url, "final_url": url, "status": 200, "seconds": 0.1, "server": "GitHub.com",
            "body": bodies[path]}


def cert_fetcher(days: int):
    def fetch(host: str) -> dict:
        return {"host": host, "not_after": (NOW + dt.timedelta(days=days)).isoformat(), "issuer": "Let's Encrypt"}
    return fetch


def test_web_checks_read_publishing_surface():
    responses = [ok_fetcher(f"https://{WWW}{p}") for p in rb.DEFAULT_PATHS]
    checks = by_name(rb.web_checks(responses, cert_fetcher(69)(WWW), NOW))
    assert checks["homepage"].status == "pass"
    assert checks["certificate"].status == "pass"
    assert checks["sitemap"].detail == "2 URLs listed"
    assert checks["feed"].detail == "3 entries"
    assert checks["security-txt"].status == "pass"
    assert checks["canonical-tag"].status == "pass"
    assert checks["feed-autodiscovery"].status == "warn"


def test_expiring_certificate_and_down_homepage_fail():
    responses = [{"url": f"https://{WWW}/", "status": 503, "seconds": 1.0, "body": ""}]
    checks = by_name(rb.web_checks(responses, cert_fetcher(10)(WWW), NOW))
    assert checks["homepage"].status == "fail"
    assert checks["certificate"].status == "fail"


def test_run_and_write_evidence(tmp_path):
    report = rb.run(DOMAIN, resolve=fake_resolver(observed_records()), fetcher=ok_fetcher,
                    cert_fetcher=cert_fetcher(69), vantage="test", now=NOW)
    assert report["summary"]["availability_ok"] is True
    assert {"mx", "dmarc", "dkim", "caa"} <= set(report["summary"]["posture_warnings"])
    assert all("body" not in r for r in report["http"])

    target = rb.write_evidence(report, tmp_path)
    assert target.name == "2026-12-01T120000Z"
    text = (target / "baseline.json").read_text()
    assert "someone@" not in text and "***@gmail.com" in text
    digest = hashlib.sha256(text.encode()).hexdigest()
    assert (target / "SHA256SUMS").read_text() == f"{digest}  baseline.json\n"
    assert json.loads(text)["domain"] == DOMAIN


def test_run_reports_outage():
    def down(url: str) -> dict:
        return {"url": url, "status": None, "seconds": 20.0, "error": "timeout", "body": ""}

    report = rb.run(DOMAIN, resolve=fake_resolver(observed_records()), fetcher=down,
                    cert_fetcher=cert_fetcher(69), now=NOW)
    assert report["summary"]["availability_ok"] is False
    assert "homepage" in report["summary"]["availability_failures"]
