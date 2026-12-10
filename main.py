#!/usr/bin/env python3
"""Write the late-excuse entry to entry.txt in the output directory.

One line, 110 characters: a dry, specific excuse for being late. The
elevator stalls between floors, the only other passenger is a mime, and
the punchline lands on the one thing a mime cannot do -- explain
anything. The joke is specific (a stalled elevator, a mime), surprising
(the passenger who cannot speak is the only witness), and human (being
late through no fault of your own, then unable to even explain why).

Output directory: $MAKEFUN_OUTPUT_DIR when set (local runs and test
harness), otherwise /output, which is where the grader reads
entry.txt. The file holds exactly the excuse: no trailing newline, no
second line, nothing else.
"""

import os

EXCUSE = (
    "The elevator stopped between floors and the only other "
    "passenger was a mime, so nobody could explain anything."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def build_entry() -> str:
    """Return the single-line excuse, validated against the gate."""
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry is {len(text)} chars, must be 1-120")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    text = build_entry()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: the grader gates on the file as written, so what is
    # on disk must be byte-for-byte the excuse we validated above.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError(f"{path} does not match the entry text")


if __name__ == "__main__":
    main()
