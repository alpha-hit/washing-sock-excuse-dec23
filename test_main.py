#!/usr/bin/env python3
"""Format checks for the washing-sock-excuse entry."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from main import LINE


def test_line_format() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters, limit is 160"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert LINE.startswith("I "), "entry must be first-person washing machine voice"
    assert not (LINE.startswith('"') and LINE.endswith('"')), (
        "no quotation marks around the whole line"
    )
    assert LINE.endswith("."), "entry must be one complete sentence"
    assert "sock" in LINE, "entry must excuse eating one sock"


def test_program_writes_entry() -> None:
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        result = subprocess.run(
            [sys.executable, str(here / "main.py")],
            capture_output=True,
            text=True,
            env=env,
            check=True,
        )
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
    assert written == LINE + "\n"
    assert result.stdout.strip() == LINE


if __name__ == "__main__":
    test_line_format()
    test_program_writes_entry()
    print(f"OK: one line, {len(LINE)} characters (limit 160), entry.txt written")
