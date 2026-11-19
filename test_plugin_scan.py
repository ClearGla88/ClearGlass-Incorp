"""Tests for plugin_scan/build_data.py (the ClearGlass Plugin Scan data builder)."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

_SPEC = importlib.util.spec_from_file_location(
    "plugin_scan_build_data", Path(__file__).resolve().parent / "plugin_scan" / "build_data.py"
)
bd = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(bd)


def _page(items: list[dict], count: int | None = None) -> str:
    """Mimic the claude.com/plugins page: catalog JSON split across flight chunks."""
    payload = '25:["$","main",null,' + json.dumps({"data": {"items": items, "hero": {}}}) + "]"
    half = len(payload) // 2
    chunks = "".join(
        "<script>self.__next_f.push(" + json.dumps([1, part]) + ")</script>"
        for part in (payload[:half], payload[half:])
    )
    status = f'<p class="sr-only" role="status">{count} plugins</p>' if count is not None else ""
    return f"<html><body>{status}{chunks}</body></html>"


def _item(slug: str, installs=None, sub: str = "", made_by=None, verified=True, works=("claude-code",)):
    return {
        "title": slug,
        "slug": slug,
        "subheading": sub,
        "installs": installs,
        "madeBy": made_by,
        "anthropicVerified": verified,
        "worksWith": [{"value": w, "label": w} for w in works],
    }


def _market(*entries: dict) -> str:
    return json.dumps({"plugins": list(entries)})


def test_parse_directory_reads_items_split_across_chunks():
    html = _page([_item("stripe", 10), _item("zapier", 5)], count=2)
    items = bd.parse_directory(html)
    assert [i["slug"] for i in items] == ["stripe", "zapier"]
    assert bd.page_count(html) == 2


def test_parse_directory_fails_loudly_when_layout_changes():
    with pytest.raises(ValueError):
        bd.parse_directory("<html>nothing here</html>")


def test_normalize_prefers_listed_category_and_marks_inferred():
    items = [_item("pg-tool", 3, "Query your postgres database"), _item("known", 1, "anything")]
    market = bd.parse_marketplace(_market({"name": "known", "category": "monitoring", "author": {"name": "Acme"}}))
    recs = {r["s"]: r for r in bd.normalize(items, market)}
    assert recs["known"]["c"] == "monitoring" and recs["known"]["cs"] == "listed"
    assert recs["known"]["m"] == "Acme"
    assert recs["pg-tool"]["c"] == "database" and recs["pg-tool"]["cs"] == "inferred"


def test_normalize_handles_missing_fields_and_duplicates():
    raw = _item("bare", None, None, works=())
    raw["worksWith"] = None
    recs = bd.normalize([raw, _item("bare", 9)], {})
    assert len(recs) == 1
    assert recs[0]["i"] is None and recs[0]["w"] == "" and recs[0]["d"] == ""


def test_works_with_values():
    assert bd.works_with(_item("a", works=("claude", "claude-code"))) == "both"
    assert bd.works_with(_item("a", works=("claude",))) == "claude"
    assert bd.works_with(_item("a", works=("claude-code",))) == "code"


def test_truncate_cuts_on_a_word_boundary():
    text = "word " * 100
    out = bd.truncate(text, 23)
    assert out.endswith("…") and len(out) <= 24 and "  " not in out


def test_pick_roles_most_installed_name_match_wins():
    records = bd.normalize(
        [
            _item("sumup", 2_000, "payments and checkout"),
            _item("stripe", 60_000, "Stripe development plugin"),
            _item("random-tool", 900_000, "handles stripe payments too"),  # description only: not a candidate
        ],
        {},
    )
    preset = {"roles": [{"key": "pay", "label": "Payments dev", "terms": [r"stripe", r"payments?", r"sumup"]}]}
    (role,) = bd.pick_roles(records, preset)
    assert role["pick"] == "stripe"
    assert role["ranked"] == ["stripe", "sumup"]
    assert role["why"] == ["stripe"]


def test_pick_roles_reports_no_match():
    records = bd.normalize([_item("figma", 5)], {})
    preset = {"roles": [{"key": "books", "label": "Bookkeeper", "terms": [r"quickbooks"]}]}
    (role,) = bd.pick_roles(records, preset)
    assert role["pick"] is None and role["ranked"] == []


def test_build_meta_counts():
    html = _page([_item("stripe", 10), _item("legal", None, verified=False)], count=2)
    data = bd.build(html, _market({"name": "stripe", "category": "development"}))
    meta = data["meta"]
    assert meta["count"] == 2 and meta["pageCount"] == 2
    assert meta["marketplaceMatched"] == 1 and meta["withInstalls"] == 1 and meta["verified"] == 1
    assert set(data["presets"]) == set(bd.ROLE_PRESETS)
