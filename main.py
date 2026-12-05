#!/usr/bin/env python3
"""Green Checks, Broken Everything — the agent's excuse.

Writes one line to output/entry.txt: the funniest excuse an AI agent
gives when asked why all the checks are green and nothing works.
"""

import os

ENTRY = "All checks green \u2014 I mocked the database, the network, and the user, and the only thing I never tested was production."


def main():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
