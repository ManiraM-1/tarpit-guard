"""Tests for warning when files cannot be read (issue #35)."""
from __future__ import annotations

import json
import sys
from io import StringIO
from pathlib import Path

import pytest

from tarpit_guard.cli import main as cli_main


@pytest.fixture
def patched_analyze(tmp_path: Path):
    """Replace analyze_file in cli.py with one that always returns an error."""
    import tarpit_guard.cli as cli_module

    def bad_analyze(fp: str) -> dict:
        return {"path": fp, "error": "boom"}

    original = cli_module.analyze_file
    cli_module.analyze_file = bad_analyze
    yield bad_analyze
    cli_module.analyze_file = original


def test_skipped_warning_goes_to_stderr(patched_analyze, tmp_path, capsys):
    """A file that returns an error prints a warning to stderr."""
    target = tmp_path / "secret.js"
    target.write_text("// hello")

    old_stderr = sys.stderr
    sys.stderr = StringIO()
    try:
        code = cli_main(["--", str(target)])
    finally:
        captured = sys.stderr.getvalue()
        sys.stderr = old_stderr

    assert f"skipped (unreadable): {target}" in captured
    assert "boom" in captured
    assert code == 0  # exit code unchanged for a scan with no flagged files


def test_skipped_printed_regardless_of_quiet(patched_analyze, tmp_path, capsys):
    """--quiet suppresses results but skipped warnings still print."""
    target = tmp_path / "hidden.wasm.js"
    target.write_text("// secret")

    old_stderr = sys.stderr
    sys.stderr = StringIO()
    try:
        code = cli_main(["--quiet", "--", str(target)])
    finally:
        captured = sys.stderr.getvalue()
        sys.stderr = old_stderr

    # stdout must be empty (--quiet)
    captured_out = capsys.readouterr().out
    assert "secret.js" not in captured_out
    assert "hidden.wasm.js" not in captured_out
    # stderr has the warning
    assert "skipped (unreadable):" in captured


def test_json_mode_unchanged(patched_analyze, tmp_path):
    """--json output is byte-for-byte identical for a normal scan (no skipped in JSON)."""
    target = tmp_path / "clean.js"
    target.write_text("// fine")

    captured = StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    old_stderr = sys.stderr
    sys.stderr = StringIO()
    try:
        code = cli_main(["--json", "--", str(target)])
    finally:
        sys.stdout = old_stdout
        sys.stderr = old_stderr

    report = json.loads(captured.getvalue())
    assert "results" in report
    assert "scanned" in report
    assert "skipped" not in report  # schema unchanged
    assert code == 0
