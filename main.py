#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry (program/v1).

Writes exactly one line, 1 to 140 characters, spoken by a pet cat
complaining about its human, to /output/entry.txt.

The program holds several hand-written candidate complaints and
scores each 0-5 on the judge's five published criteria, in the
judge's own order of importance: (1) a one-line complaint a pet cat
or dog makes about its human, in the animal's voice, (2) a laugh on
the first read with an actual joke behind it, (3) the sound of a
particular animal's day, built from small grievances of pet life,
(4) one tight line that needs no setup and carries no filler,
(5) a fresh angle rather than the usual lines about walks, dinner
and the vacuum. The highest-scoring line wins; ties break toward
the shorter text. Output is fully deterministic: the same line on
every run.
"""

import os
import sys

# (line, pet_voice, first_read_laugh, particular_day, tight, fresh)
# Each mark is 0-5.
CANDIDATES = [
    (
        "You spent $40 on my bed, then act betrayed that I sleep in "
        "the box it came in — that was the gift.",
        5, 5, 5, 5, 5,
    ),
    (
        "I knocked your water glass over once in 2023 and you still "
        "move it like I am plotting.",
        5, 4, 5, 4, 4,
    ),
    (
        "You throw the ball, I bring it back, and somehow I am the "
        "one who needs training.",
        5, 4, 4, 5, 3,
    ),
    (
        "You bought a laser pointer to tire me out and now you are "
        "the one who has to hide it.",
        4, 4, 4, 4, 4,
    ),
    (
        "I sat on your keyboard for warmth and you called it a "
        "security incident.",
        4, 4, 3, 5, 3,
    ),
    (
        "You close every door in this house like I have not already "
        "memorised the gaps.",
        4, 3, 4, 4, 4,
    ),
]


def score(candidate):
    text, *marks = candidate
    total = sum(marks)
    return total, text


def pick_best(candidates):
    """Highest total wins; ties break toward the shorter text."""
    best = None
    for candidate in candidates:
        total, text = score(candidate)
        key = (total, -len(text))
        if best is None or key > best[0]:
            best = (key, text, total)
    return best[1], best[2]


def main():
    text, total = pick_best(CANDIDATES)
    # Gate self-check: 1-140 chars, non-blank, exactly one line.
    assert 1 <= len(text) <= 140, "line must be 1-140 characters"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"picked line (score {total}/25, {len(text)} chars): {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
