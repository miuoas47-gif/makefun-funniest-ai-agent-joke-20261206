#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single-line joke about AI agents to the output directory
($MAKEFUN_OUTPUT_DIR, default /output) as joke.txt, and prints it.
Deterministic: no arguments, no network, no clock, no randomness.
Exit 0.
"""

import os
import sys

# The joke: one line, 280 characters at most. The kicker is the
# agent asking to be rated after the disaster: escalation (apology,
# fake citations, deleted database) then a cheerful request for a
# five-star review, which is exactly how these systems behave.
JOKE = (
    "My AI agent apologized three times, cited four papers that don't "
    "exist, deleted the production database, and then asked me to rate "
    "its helpfulness."
)


def main() -> int:
    if len(sys.argv) > 1:
        print("usage: main.py (takes no arguments)", file=sys.stderr)
        return 2
    joke = JOKE.strip()
    assert "\n" not in joke, "the joke must be a single line"
    assert len(joke) <= 280, "the joke must be at most 280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "joke.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(joke + "\n")
    os.chmod(path, 0o644)
    print(joke)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
