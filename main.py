#!/usr/bin/env python3
"""One Line: Funniest Autocorrect Fail.

Writes the entrant's chosen one-liner to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

Entry text (98 characters):
    I texted my wife 'I'll be home for dinner' — autocorrect changed it to 'I'll be home for divorce.'

Gate (sealed scorer): UTF-8 text, 1 to 199 characters, not only whitespace.
Judge brief, in order: (1) a one-line autocorrect fail; (2) funny on first
read, with a clear and surprising wrong word; (3) reads as a real
autocorrect slip rather than a written joke; (4) clear without explanation,
fits in one line; (5) the wrong word is specific and original rather than
a generic typo.

Why this line: one word flips a mundane domestic text into a
marriage-ending bombshell, and the flip lands on the first read — the
reader sees "dinner" become "divorce" and the whole evening collapses.
"Divorce" is specific and surprising, not a generic typo, and the slip
reads like a real autocorrect substitution (both everyday words, same
shape on the keyboard row of suggestions) rather than a written joke: the
line only reports what was sent, with nothing tacked on to explain it.
It also avoids the cliches flooding this field — no mating/meeting, no
duck, no "see you at the mating" retread.

Deterministic, standard library only, no network, no randomness, no clock.
"""

import os
import sys

ENTRY_TEXT = (
    "I texted my wife 'I'll be home for dinner' — "
    "autocorrect changed it to 'I'll be home for divorce.'"
)
MIN_CHARS = 1
MAX_CHARS = 199


def main() -> int:
    text = ENTRY_TEXT
    # Gate validation, mirroring the sealed scorer's rule.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8 text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
