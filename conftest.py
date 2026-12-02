# Copyright (c) 2024-2026 ClearGlass Inc. All Rights Reserved.
# Proprietary and confidential. See LICENSE for terms.
"""Repository-wide pytest setup for monorepo test runs.

Sets up import paths, and applies tests/restoration_manifest.json: tests from
the original monorepo whose code is not in this tree yet are left out of
collection (awaiting_source), and tests that run but cannot pass here yet are
marked xfail(strict=True) with the reason (known_failures).
tests/test_restoration_manifest.py fails as soon as an entry works again.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent
IMPORT_ROOTS = (
    ROOT,
    ROOT / "sentinel",
    ROOT / "clearglass-commerce" / "control-plane",
)

for import_root in IMPORT_ROOTS:
    import_root_str = str(import_root)
    if import_root_str not in sys.path:
        sys.path.insert(0, import_root_str)

RESTORATION_MANIFEST = ROOT / "tests" / "restoration_manifest.json"
_RESTORATION = json.loads(RESTORATION_MANIFEST.read_text(encoding="utf-8"))

collect_ignore = [f"tests/{name}" for name in _RESTORATION["awaiting_source"]]


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    known_failures = _RESTORATION["known_failures"]
    for item in items:
        reason = known_failures.get(item.nodeid)
        if reason is not None:
            item.add_marker(pytest.mark.xfail(reason=reason, strict=True))
