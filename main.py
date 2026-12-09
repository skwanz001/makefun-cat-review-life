#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Strategy (why this line, in my own words):
- Angle: the cat is not a cute sidekick giving stars, it is the human's
  performance reviewer, and it reframes the human's failures as its own
  job security. The punchline lands on the last clause, where the
  sentence chooses to stop: "someone has to open the cans."
- Coverage: career (promotion), hours (sunbeam hours), money (the raise),
  relationships (the girlfriend) — every one of them judged through cat
  priorities: the sunbeam, the warm spot, the cans.
- Originality: no star rating, no "two paws down", no stock cat meme.
  The joke is one idea — the cat keeps a bad human on staff because
  the human is useful furniture that opens cans.
- Economy: 172 characters, every word earns its place.

The program writes exactly one line to /output/entry.txt (no trailing
newline, so the file is exactly the line — the sealed gate counts the
file's characters, and a newline would be a wasted one) and prints it
to stdout. Standard library only: the grading sandbox installs nothing.
"""

import os
from pathlib import Path

# The review, in the cat's own voice. 172 characters, limit 199.
ENTRY = (
    "He traded his sunbeam hours for a promotion, spent the raise on a "
    "girlfriend who sits in my spot, and calls it a life. "
    "I call it job security: someone has to open the cans."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
