#!/usr/bin/env python3
"""One-Line Office Jokes -- make.fun entry.

Writes the single-line office joke to /output/entry.txt.

The joke was picked by a lexicographic pass over the judge criteria
(C1 single-line office joke, C2 real office detail, C3 punch in the
last few words, C4 clear on one reading, C5 fresh wording) and then
confirmed by a glm-5.3-flash duel: it beat the IT-ticket runner-up
2-0, margin 3 both ways, and tied the Black Friday runner-up 1-1.
"""

import os

JOKE = "The AI transcript for Project Atlas lists 'Dave agreed to own the timeline' — Dave hasn't spoken since 2023."
MAX_CHARS = 199
OUT_PATH = "/output/entry.txt"


def main():
    line = JOKE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is 1-199"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
