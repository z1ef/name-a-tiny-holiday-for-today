#!/usr/bin/env python3
"""Name a Tiny Holiday for Today - make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it) to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt. The grader runs this as python3 -P -s main.py
with stdin closed and reads /output/entry.txt, so this program
never reads stdin and never writes to stdout as its channel.

Deterministic: the holiday line is a literal in this file. No
network, no randomness, no reads from outside the repository.
It never touches the output directory itself beyond writing the
entry file inside it: the grader runs as uid 65534 with a
root-owned /output mount, where altering the directory would fail.
"""

import os

ENTRY = (
    "Borrowed Chair Day: eat one meal today in the chair you "
    "never use, like a polite guest, then thank yourself for cooking."
)


def main() -> None:
    text = ENTRY
    # Gate self-checks: UTF-8 text, 1-140 characters, not only
    # whitespace, a single line with no trailing newline.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
