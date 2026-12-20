"""Tests for the birthday-excuse entry."""

import importlib.util
from pathlib import Path


def load_entry() -> str:
    spec = importlib.util.spec_from_file_location(
        "entry_main", Path(__file__).with_name("main.py")
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ENTRY


def test_entry_is_one_valid_line() -> None:
    entry = load_entry()
    assert entry.strip()
    assert "\n" not in entry
    assert 1 <= len(entry) <= 200


def test_entry_is_about_forgetting_a_birthday() -> None:
    entry = load_entry().lower()
    assert "birthday" in entry
    assert "forgot" in entry or "forget" in entry or "memory" in entry
