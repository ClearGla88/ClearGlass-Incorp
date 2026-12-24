"""Tests for the SPF/DMARC checker. No network: a fake resolver stands in for DNS."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import mail_auth as ma  # noqa: E402


def fake(records: dict[str, list[str]]):
    return lambda name: records.get(name, [])


def test_unquote_joins_chunks():
    assert ma.unquote_txt('"v=spf1 include:_spf.google.com" " ~all"') == "v=spf1 include:_spf.google.com ~all"
    assert ma.unquote_txt("v=DMARC1; p=none") == "v=DMARC1; p=none"
    assert ma.unquote_txt('"a\\"b"') == 'a"b'


def test_spf_statuses():
    assert ma.parse_spf([])["status"] == "NO_SPF"
    assert ma.parse_spf(["v=spf1 include:x -all"])["status"] == "SPF_HARDFAIL"
    assert ma.parse_spf(["v=spf1 include:x ~all"])["status"] == "SPF_SOFTFAIL"
    assert ma.parse_spf(["v=spf1 +all"])["status"] == "SPF_PASS_ALL"
    assert ma.parse_spf(["v=spf1 a", "v=spf1 mx"])["status"] == "MULTIPLE_SPF"
    assert ma.parse_spf(["google-site-verification=abc"])["status"] == "NO_SPF"


def test_dmarc_statuses():
    assert ma.parse_dmarc([])["status"] == "NO_DMARC"
    assert ma.parse_dmarc(["v=DMARC1; p=none; rua=mailto:r@x.ca"])["status"] == "MONITOR_ONLY"
    assert ma.parse_dmarc(["v=DMARC1; p=reject"])["status"] == "ENFORCED"
    assert ma.parse_dmarc(["v=DMARC1; p=quarantine; pct=25"])["status"] == "PARTIAL_ENFORCEMENT"
    assert ma.parse_dmarc(["v=DMARC1; p=bogus"])["status"] == "INVALID_POLICY"
    assert ma.parse_dmarc(["v=DMARC1; p=none", "v=DMARC1; p=reject"])["status"] == "INVALID_MULTIPLE_DMARC"


def test_check_builds_plain_finding():
    res = ma.check("www.Example.ca", fake({"example.ca": ["v=spf1 mx ~all"]}))
    assert res["domain"] == "example.ca"
    assert res["dmarc_status"] == "NO_DMARC"
    assert res["finding"].startswith("example.ca has no DMARC record")


def test_update_leads_writes_results_and_survives_failures(tmp_path):
    path = tmp_path / "leads.csv"
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["lead_id", "domain", "dmarc_status"])
        w.writeheader()
        w.writerow({"lead_id": "L1", "domain": "good.ca", "dmarc_status": "UNKNOWN"})
        w.writerow({"lead_id": "L2", "domain": "broken.ca", "dmarc_status": "UNKNOWN"})

    def resolver(name: str) -> list[str]:
        if "broken" in name:
            raise TimeoutError("timed out")
        return {"_dmarc.good.ca": ["v=DMARC1; p=reject"], "good.ca": ["v=spf1 -all"],
                ma.CONTROL_NAME: ["v=DMARC1; p=reject"]}.get(name, [])

    rows = ma.update_leads(path, resolver)
    assert rows[0]["dmarc_status"] == "ENFORCED" and rows[0]["spf_status"] == "SPF_HARDFAIL"
    assert rows[1]["dmarc_status"] == "UNKNOWN" and "timed out" in rows[1]["dmarc_finding"]


def test_sinkholed_resolver_is_refused_and_file_untouched(tmp_path):
    path = tmp_path / "leads.csv"
    path.write_text("lead_id,domain,dmarc_status\nL1,real.ca,UNKNOWN\n")
    before = path.read_text()
    try:
        ma.update_leads(path, lambda name: [])  # answers "nothing" for every name
    except ma.ResolverNotTrusted:
        pass
    else:
        raise AssertionError("a resolver that hides records must be refused")
    assert path.read_text() == before


def test_real_lead_file_has_required_columns():
    path = Path(__file__).resolve().parents[1] / "leads" / "leads.csv"
    if not path.exists():
        pytest.skip("the lead list is kept outside the repository and there is no local copy")
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == 50
    assert len({r["domain"] for r in rows}) == 50
    for r in rows:
        assert r["source_url"].startswith("https://")
        assert r["domain"] in r["source_url"]
        assert r["stage"] == "Not contacted"
