"""Shared test helper: run the script on fictitious data."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(script, *args, stdin=None, cwd=None):
    return subprocess.run([sys.executable, str(ROOT / script), *map(str, args)],
                          input=stdin, capture_output=True, text=True, cwd=cwd)
