#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one line of programmer comedy (123 characters, cap 140) to
/output/entry.txt. Stdlib only, deterministic: the same bytes every run.

The line (reviser-confirmed pick, candidate A):
  "My reviewer left one comment on my 400-line PR: 'Have you considered
  not doing this?' I considered it. I'm doing it anyway."

Why this one, against the judge brief (criteria in order):
  1. Recognisable week: a code review on a 400-line PR — a scene every
     programmer has lived, with a concrete detail (400 lines) that is
     doing work, not decoration.
  2. The turn lands on the last words: "I considered it. I'm doing it
     anyway." A two-beat reversal — the setup never announces that the
     laugh is the author's defiance, not the reviewer's comment.
  3. Clear on first read: one scene, one quote, one reply; no footnote
     or second pass needed.
  4. Sounds spoken: first-person voice, and the reviewer's line is
     quoted speech — the playbook's sharpest weapon — answered by a
     spoken reply, not a definition with a pun bolted on.
  5. Every word works: cut "400-line" and the scale is gone; cut "one
     comment" and the sting is gone; cut either closing sentence and
     the reversal collapses.

Why the others lost:
  B (111 chars, "…46 of them were about the variable I named
  'temp_final_v2_REAL'."): a funny artefact, not a joke with a turn —
  the setup already points at the variable name, so the name is the
  whole laugh, and 'temp_final_v2_REAL' is itself a stock filename gag.
  C (123 chars, "…the bug worked perfectly in front of everyone
  except Dave."): a real reversal on "except Dave", but the demo-curse
  premise is a well-worn programmer trope — half-guessable before the
  last words — and it is narrated about Dave rather than spoken.
"""

import os

ENTRY = (
    "My reviewer left one comment on my 400-line PR: "
    "'Have you considered not doing this?' "
    "I considered it. I'm doing it anyway."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(ENTRY))
    if ENTRY.strip() != ENTRY:
        raise ValueError("entry must not start or end with whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
