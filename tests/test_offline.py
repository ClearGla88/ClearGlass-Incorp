"""Offline tests: no network. Network calls are replaced with fakes."""
import json, shutil, subprocess, sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
import glue, scanner  # noqa: E402

RAW = json.loads((REPO / "fixtures/raw-example.json").read_text())


def test_analyze_scores_and_sorts():
    res = scanner.analyze(RAW)
    titles = [f["title"] for f in res["findings"]]
    assert "No DMARC policy" in titles and "Site does not force HTTPS" in titles
    assert res["findings"][0]["severity"] == "high" and 0 <= res["score"] < 100 and res["grade"] in "ABCDF"


def test_clean_domain_scores_100():
    clean = {"domain": "x.test", "a": ["192.0.2.1"], "caa": ["0 issue \"letsencrypt.org\""], "mx": [],
             "spf": ["v=spf1 -all"], "dmarc": ["v=DMARC1; p=reject; rua=mailto:d@x.test"],
             "tls": {"version": "TLSv1.3", "days_left": 80},
             "http": {"http_redirects_https": True, "headers": {h: "1" for h in scanner.SECURITY_HEADERS}}}
    assert scanner.analyze(clean)["score"] == 100


def test_collect_with_fake_network(monkeypatch):
    txt = {"x.test": ["v=spf1 +all"], "_dmarc.x.test": []}
    monkeypatch.setattr(scanner, "dns_query", lambda n, t: txt.get(n, []) if t == "TXT" else (["192.0.2.1"] if t == "A" else []))
    monkeypatch.setattr(scanner, "tls_info", lambda d: {"error": "refused"})

    class R:
        status_code, headers = 200, {"Server": "Apache/2.4.1"}
        json = staticmethod(lambda: [])
    monkeypatch.setattr(scanner, "http", lambda *a, **k: R())
    raw = scanner.collect("x.test")
    titles = [f["title"] for f in scanner.analyze(raw)["findings"]]
    assert "SPF allows anyone to send as you" in titles and "HTTPS failed or certificate is invalid" in titles
    assert "Server software version is published" in titles and raw["ports"]["skipped"]


def test_report_pdf_and_monthly_diff(tmp_path):
    first = scanner.run("example.com", tmp_path, raw=RAW)
    fixed = {**RAW, "scanned_at": "2027-01-17T14:00:00+00:00", "dmarc": ["v=DMARC1; p=reject; rua=mailto:a@b.c"]}
    second = scanner.run("example.com", tmp_path, raw=fixed, prev=first)
    md = (tmp_path / "example.com-2027-01-17.md").read_text()
    assert "No DMARC policy" in md.split("Fixed since last report")[1] and second["score"] > first["score"]
    assert (tmp_path / "example.com-2027-01-17.pdf").read_bytes()[:4] == b"%PDF"


def test_glue_payment_to_report(tmp_path, monkeypatch):
    for name in ("CLIENTS", "OUTBOX"):
        (tmp_path / name).mkdir()
        monkeypatch.setattr(glue, name, tmp_path / name)
    monkeypatch.setattr(glue, "STATE", tmp_path / "state.json")
    event = {"created": 100, "data": {"object": {"customer_details": {"email": "owner@example.com"},
             "custom_fields": [{"key": "domain", "text": {"value": "example.com"}}], "payment_link": None,
             "subscription": "sub_1"}}}
    monkeypatch.setattr(glue, "stripe_events", lambda t, s: [event] if t.startswith("checkout") and s < 100 else [])
    monkeypatch.setattr(scanner, "collect", lambda d, light=False: RAW)
    glue.poll()
    c = json.loads((tmp_path / "CLIENTS/example.com/client.json").read_text())
    assert c["authorized"] is False and len(list((tmp_path / "OUTBOX").glob("*.eml"))) == 1
    form = tmp_path / "signed.pdf"
    form.write_bytes(b"%PDF-signed")
    glue.authorize("example.com", "Jane Owner", str(form))
    assert len(list((tmp_path / "OUTBOX").glob("*.eml"))) == 2 and list((tmp_path / "CLIENTS/example.com").glob("*.pdf"))


def test_leads_dry_run_writes_drafts_not_sends(tmp_path):
    work = tmp_path / "repo"
    shutil.copytree(REPO, work, ignore=shutil.ignore_patterns("drafts", "leads", "*.zip", ".env"))
    out = subprocess.run([sys.executable, "leads.py", "--input", "fixtures/leads-sample.csv", "--raw-dir", "fixtures"],
                         cwd=work, capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    assert out.returncode == 0, out.stderr
    drafts = list((work / "drafts").rglob("*.eml"))
    assert drafts and all(b"DRAFT - requires human approval" in d.read_bytes() for d in drafts)
    body = drafts[0].read_text()
    assert "stop" in body and "BLOCKED: set BRAND_ADDRESS" in body
