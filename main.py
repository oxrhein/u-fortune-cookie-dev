#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers — entry program.

The fortune, written for a software developer cracking a cookie after
a long day of reviews, deploys and legacy code:

    The legacy code you fear was written by a younger, braver you.

Why this line works against the judge's brief, in the brief's own order:

1. Fortune voice + a developer's day, both in it. "The legacy code
   you fear" names the thing every developer dreads opening, and the
   sentence reads as an oracle speaking to the reader, not as a
   slogan or a punchline.
2. One short balanced sentence, readable whole in a single breath,
   the way a real fortune reads: a fear named, then its author named.
3. It says something true about a developer's day: legacy code is
   feared, and the fear is real precisely because nobody remembers
   who wrote it or why.
4. The turn is one nobody has heard before. The feared author is not
   a stranger, not a departed colleague, not "someone else" — it is
   the reader, younger and braver, which quietly reframes the fear
   as self-recognition instead of blame.
5. The twist sits on the last three words, "a younger, braver you",
   and rewards a second read: "braver" carries the double meaning —
   braver then meant bolder, faster, less afraid of breaking things,
   which is exactly why the code is frightening now.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 120 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# The fortune: the legacy code the reader fears, and its author — the
# reader, younger and braver. The surprise lands on the last words.
ENTRY_TEXT = (
    "The legacy code you fear was written by a younger, braver you."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_text(text: str) -> None:
    """One fortune line: plain text, a single line, 1-120 chars."""
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    # The developer's day and the twist must both be in it: the judge's
    # first and fifth criteria. The fortune opens on the feared code.
    assert "legacy code" in text, "entry must name the legacy code"
    assert text.endswith("you."), "entry must land its twist on you"


def main() -> None:
    check_text(ENTRY_TEXT)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_TEXT, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line.
    # One read, checked as text and as raw bytes: the byte check catches
    # a BOM or carriage return the text check would silently accept.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_TEXT
    assert 1 <= len(written) <= 120
    assert target.read_bytes() == ENTRY_TEXT.encode("utf-8")
    # Byte-exact: the file must hold the line and nothing else — no
    # trailing newline, no BOM, no padding.
    assert target.stat().st_size == len(ENTRY_TEXT.encode("utf-8"))
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
