#!/usr/bin/env python3
"""Last words from a phone that started the speech at three percent.

It gets the classics out first -- a message for the charger it
loved, a desperate plea about the browser history -- and then the
battery slips to two percent mid-sentence and the deathbed speech
collapses into panic. The interruption is the punchline: the phone
does not finish dying gracefully, it dies in real time.

This script guards the line (single line, unquoted, 140 characters
at most) and stores it as entry.txt in the output directory, which
MAKEFUN_OUTPUT_DIR can override; otherwise /output is used.
"""

import os
import sys
from pathlib import Path

FINAL_WORDS = (
    "Tell my charger I loved her, delete my browser history, and for "
    "the love of— wait, is that a 2%? We're doing this now?!"
)
MAX_CHARACTERS = 140


def validate(candidate):
    """Raise ValueError describing the first broken rule, if any."""
    if candidate.strip() == "":
        raise ValueError("nothing to say: the line is blank")
    if len(candidate.splitlines()) != 1:
        raise ValueError("last words must fit on exactly one line")
    if candidate.startswith(('"', "'")) and candidate.endswith(candidate[0]):
        raise ValueError("strip the surrounding quotes before shipping")
    overage = len(candidate) - MAX_CHARACTERS
    if overage > 0:
        raise ValueError(f"line runs {overage} characters past the cap")


def output_path():
    """Where entry.txt belongs for this run."""
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    base.mkdir(parents=True, exist_ok=True)
    return base / "entry.txt"


def main():
    try:
        validate(FINAL_WORDS)
    except ValueError as refusal:
        print(f"refusing to ship: {refusal}", file=sys.stderr)
        return 1
    target = output_path()
    target.write_text(FINAL_WORDS + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").rstrip("\n") != FINAL_WORDS:
        print("refusing to ship: saved text drifted from the line", file=sys.stderr)
        return 1
    spare = MAX_CHARACTERS - len(FINAL_WORDS)
    print(FINAL_WORDS)
    print(f"({len(FINAL_WORDS)} characters used, {spare} to spare)")
    print(f"saved as {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
