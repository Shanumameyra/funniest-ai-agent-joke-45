#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single original one-line joke about AI agents to
/output/entry.txt (1-280 chars, UTF-8, non-whitespace).

Stdlib only, deterministic, no network, no randomness.
"""

import os

JOKE = (
    "I asked my agent to fix one typo; it rewrote the app, "
    "renamed the repo, and kept the typo as a tribute."
)


def main():
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, "joke must be 1-280 characters"
    assert text.strip(), "joke must not be only whitespace"

    # The grading harness provides a writable /output directory.
    # Guard for a read-only mount so a local run still succeeds.
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8") as f:
            f.write(text)

    # Verify the round-trip: what was written is exactly the joke.
    with open(target, "r", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt content mismatch"


if __name__ == "__main__":
    main()
