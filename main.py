#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

One original line of English, 160 characters or fewer, in the washing
machine's own first-person voice, excusing why it ate one sock.

Three original candidates were drafted:
  1. I kept your left grey sock because you've stuffed me past my MAX line
     every Sunday since 2021 — read the door sticker and the hostage
     comes home.
  2. The blue sock begged for witness protection after you wore it three
     days straight, so I hid it in my pump filter and I am not saying
     which Tuesday.
  3. I only take one sock per load because pairs make you smug, and the
     striped one from the 40-degree wash owed me for the coin left in
     your jeans.

Candidate 1 is the entry: the most specific grudge (the MAX fill line on
the door sticker, ignored every Sunday since 2021), the freshest twist
(the missing sock is not lost or eaten but held hostage), and the
punchline lands in the back half, on the ransom terms.
"""

import os
from pathlib import Path

LINE = (
    "I kept your left grey sock because you've stuffed me past my MAX "
    "line every Sunday since 2021 — read the door sticker and the "
    "hostage comes home."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters, limit is 160"
    assert "\n" not in LINE, "entry must be a single line"
    assert not (LINE.startswith('"') and LINE.endswith('"')), (
        "no quotation marks around the whole line"
    )
    assert LINE.startswith("I "), "entry must be in the machine's first-person voice"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
