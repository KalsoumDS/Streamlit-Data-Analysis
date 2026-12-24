"""Smoke tests — l'app est un script Streamlit minimal."""
import py_compile
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_application_compiles():
    py_compile.compile(str(ROOT / "Application.py"), doraise=True)


def test_theme_integration_present():
    src = (ROOT / "Application.py").read_text(encoding="utf-8")
    assert "inject_theme" in src
    assert "hero(" in src
    assert "theme_kit" in src


def test_entrypoint_runs_without_syntax_errors():
    result = subprocess.run(
        [sys.executable, "-m", "py_compile", str(ROOT / "Application.py")],
        capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
