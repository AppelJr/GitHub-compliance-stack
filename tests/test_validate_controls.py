#!/usr/bin/env python3
"""
Minimal dependency-free regression tests for validate_controls.py.
Run: python -m pytest tests/test_validate_controls.py -q
or:  python tests/test_validate_controls.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_controls.py"


def run_validator(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )


def test_schema_only_runs() -> None:
    """Validator must execute and exit 0 or 1 cleanly in schema-only mode."""
    result = run_validator("--schema-only")
    assert result.returncode in (0, 1), f"unexpected exit: {result.returncode}\n{result.stdout}\n{result.stderr}"
    assert "PASS" in result.stdout or "FAIL" in result.stdout


def test_manifest_present() -> None:
    """ownership-manifest.json must exist for any meaningful validation."""
    manifest = ROOT / "provenance" / "ownership-manifest.json"
    assert manifest.is_file(), "provenance/ownership-manifest.json missing"


def test_script_exists() -> None:
    assert SCRIPT.is_file(), "scripts/validate_controls.py missing"


if __name__ == "__main__":
    # Simple runner without pytest dependency
    failures = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS {name}")
            except AssertionError as e:
                print(f"FAIL {name}: {e}")
                failures += 1
    sys.exit(1 if failures else 0)
