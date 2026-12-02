"""Keeps tests/restoration_manifest.json honest.

The manifest lists tests from the original ClearGlass Inc. monorepo that cannot
pass in this tree yet, because the code or files they exercise were not part of
the rebuild. These checks fail when an entry is stale, so a test whose code has
been restored is switched back on instead of staying excluded.
"""

from __future__ import annotations

import ast
import importlib.util
import json
from pathlib import Path

import pytest

TESTS = Path(__file__).resolve().parent
ROOT = TESTS.parent
MANIFEST = json.loads((TESTS / "restoration_manifest.json").read_text(encoding="utf-8"))
AWAITING = MANIFEST["awaiting_source"]
KNOWN = MANIFEST["known_failures"]


def test_manifest_sections_are_the_expected_ones() -> None:
    assert set(MANIFEST) == {"about", "awaiting_source", "known_failures"}


def test_every_entry_states_what_it_is_waiting_for() -> None:
    assert all(isinstance(needs, list) and needs for needs in AWAITING.values())
    assert all(isinstance(reason, str) and reason.strip() for reason in KNOWN.values())


@pytest.mark.parametrize("name", sorted(AWAITING))
def test_awaiting_source_module_still_cannot_load(name: str) -> None:
    path = TESTS / name
    assert path.is_file(), f"{name} is in awaiting_source but tests/{name} does not exist"
    spec = importlib.util.spec_from_file_location(f"restoration_probe_{path.stem}", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except (ImportError, OSError):
        return
    pytest.fail(
        f"tests/{name} loads now. Remove it from awaiting_source in "
        "tests/restoration_manifest.json so pytest runs it."
    )


@pytest.mark.parametrize("nodeid", sorted(KNOWN))
def test_known_failure_names_an_existing_test(nodeid: str) -> None:
    file_part, *names = nodeid.split("::")
    path = ROOT / file_part
    assert path.is_file(), f"{nodeid}: {file_part} does not exist"
    assert path.name not in AWAITING, f"{nodeid}: {path.name} is also in awaiting_source"
    defined = {
        node.name
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
    }
    for part in names:
        assert part.split("[", 1)[0] in defined, f"{nodeid}: {part} is not defined in {file_part}"
