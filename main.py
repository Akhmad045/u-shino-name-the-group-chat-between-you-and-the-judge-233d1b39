#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI — make.fun entry.

Writes one group chat name to /output/entry.txt: the name of the chat
between the author and the make.fun judge AI. The gate allows 1–140
characters of UTF-8 text on a single line, and the judge weighs, first,
that the name is really for that chat, then whether the joke lands on
the first read and sounds like a name someone would actually set.
"""

import os

# The name works because it is honest about the chat: every exchange
# with the judge is a therapy session where the verdict arrives as a
# pairwise comparison, and the author is the patient. Title case, like
# a real group chat name, and short enough to read at a glance. The
# alternatives — "Me, Myself & the Rubric", "0.71 or Bust" — were either
# a slogan or an inside number; this one needs no explanation to be funny.
ENTRY = "My Therapist Is a Pairwise Comparison"

MAX_CHARS = 140


def main():
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or not text.strip():
        raise SystemExit("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
