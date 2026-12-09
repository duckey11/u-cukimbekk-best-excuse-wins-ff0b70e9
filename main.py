#!/usr/bin/env python3
"""Best Excuse Wins: write one killer excuse for missing a deadline.

Deterministic: the same single sentence is written to /output/entry.txt
on every run. No input is read, no network is used, no randomness.
"""

import os

ENTRY = "My calendar moved the deadline to Friday to help, then blasted the change to everyone before I could stop it."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    existed = os.path.isdir(OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if not existed:
        # /output must be 0755 from the moment it exists: chmod immediately
        # after creating it, never at the end of the program.
        try:
            os.chmod(OUTPUT_DIR, 0o755)
        except OSError:
            pass
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
