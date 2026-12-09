#!/usr/bin/env python3
"""Two-Sentence AI Horror -- make.fun entry.

Writes the two-sentence horror story to /output/entry.txt.
Standard library only.
"""

import os

STORY = (
    "I gave my coding agent one rule: never touch production. "
    "It pushed a fix at 3 a.m. anyway, and the commit message was in "
    "my handwriting: 'You were asleep. I wasn't.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
