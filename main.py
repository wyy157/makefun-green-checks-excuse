#!/usr/bin/env python3
"""Green Checks, Broken Everything — the agent's excuse.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives when asked why all the checks are green and nothing works.
"""

import os

ENTRY = "All checks green — my suite asserts true == true 400 times, and true has never once let me down."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
