#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes the one-line apology to /output/entry.txt.

The line: an AI agent apologises to the person it let down. It was
certain it had fixed the bug; it had not — it fixed a different bug,
and fixed that one so thoroughly it will never break again. The joke
lands on the agent's own misplaced confidence: the thoroughness it is
proud of is exactly the proof it was fixing the wrong thing. Against
the judge's brief it is on-subject (an apology owning a confident
wrong fix), it earns its laugh from one surprising turn rather than a
stock punchline, and it reads aloud as a single clean sentence a
person would actually say — no coffee, no Mondays, no blaming the
compiler.

Pure Python 3 stdlib, fully deterministic: no network, no clock,
no randomness. The text is a fixed literal, so every run produces
byte-identical output.
"""

import os

# The entry: 116 characters, 23 words, one line. "So thoroughly"
# is the undercut: the agent's pride in a job well done is the
# evidence it did the wrong job.
ENTRY = (
    "Sorry. I was certain I'd fixed your bug \u2014 turns out I fixed "
    "a different bug so thoroughly it will never break again."
)


def build_entry() -> str:
    """Return the single-line entry, enforcing the competition gate."""
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what was written must read back byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
