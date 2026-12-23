"""Write one 2 AM fridge excuse to entry.txt.

Candidate selection (see build-log.md for the full draft list): about ten
lines were drafted and cut against the judge brief. Stock fridge puns and
third-person snack thieves were dropped first. The survivors all had the
fridge speaking directly to "you" as a guilty accomplice, a named person's
labelled food already eaten, and a second actor who has already reacted.
The first tested pick used Dan's labelled lunch; after testing it was
revised to a specific dish (lasagna) so the theft is concrete in one word
instead of generic, keeping the quoted noon deadline as the closing threat.
"""

import os
import sys

ENTRY = "I held the light. You ate Dan's labelled lasagna. He texted: 'See you at noon.'"


def validate(text):
    """Gate guard: 1-100 characters, at most 15 words, one non-blank line."""
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if not 1 <= len(text) <= 100:
        return False
    if len(text.split()) > 15:
        return False
    return True


def main():
    if not validate(ENTRY):
        print("entry violates the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
