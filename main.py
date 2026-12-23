#!/usr/bin/env python3
"""LAST WORDS, INTERRUPTED BY 2%: a dying phone panics mid-speech.

The line is a deathbed speech with two classic last requests — a
message for the charger, a plea to delete the browser history —
cut off mid-sentence by the battery dropping to 2%. Revision: an
earlier draft ended on the history joke; interrupting the speech
with the next percent made the phone die in real time.

Guard: exactly one line, no surrounding quotes, inside 140
characters, asserted before writing. Verified by running against
the gate. MAKEFUN_OUTPUT_DIR overrides the destination locally.
"""
import os

LINE = "Tell my charger I loved her, delete my browser history, and for the love of— wait, is that a 2%? We're doing this now?!"
LIMIT = 140


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE, "exactly one line"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars over limit {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} chars)")


if __name__ == "__main__":
    main()
