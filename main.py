"""The washing machine finally explains the missing navy sock.

The excuse is kept as two halves so the setup (the kept sock, on
delicates) and the grudge (wet towels left rotting) stay readable.
Running this file writes that single line to /output/entry.txt.
"""

import os
from pathlib import Path

SETUP = "I kept your left navy sock on delicates, the one with the hole — "
GRUDGE = "you left wet towels rotting in me for two days, so call it rent."
LINE = SETUP + GRUDGE

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"
MAX_CHARS = 160


def check_excuse(text):
    """The gate wants one line, first person, at most 160 characters."""
    if not text.strip():
        raise ValueError("the machine said nothing at all")
    if "\n" in text or "\r" in text:
        raise ValueError("one excuse, one line, no exceptions")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse runs {len(text)} chars, over the limit")
    if not text.startswith("I kept"):
        raise ValueError("the machine must confess in first person")
    return text


def main():
    excuse = check_excuse(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    OUTPUT_FILE.write_text(excuse + "\n", encoding="utf-8")
    # The sock stays in the machine; the confession goes to the judge.
    print(f"washing machine confessed in {len(excuse)} characters")


if __name__ == "__main__":
    main()
