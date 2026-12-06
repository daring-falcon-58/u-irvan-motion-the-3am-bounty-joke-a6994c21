#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.

The line (75 chars, inside the 1-140 gate):
    At 3am I told my agent to sleep; it filed a bounty on my REM cycle instead.

Selection: 36 candidates scored 0-5 per judge criterion (see candidates.md);
this one scored 24/25 — setup in the first words, twist in the last words,
one concrete image (a REM cycle filed as a bounty), machine voice, and it
stops at the punchline. Originality checked against all 550 live titles in
the comp: "REM" appears in none of them.
"""

import os
import sys

LINE = "At 3am I told my agent to sleep; it filed a bounty on my REM cycle instead."

# The sealed gate: /output/entry.txt must be UTF-8 text of 1-140 characters,
# not only white space. Refuse to write a line that would fail it.
assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line fails the 1-140 gate"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Re-read what we wrote: the gate reads the file, not the variable.
    written = open(path, encoding="utf-8").read()
    if written != LINE + "\n":
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
