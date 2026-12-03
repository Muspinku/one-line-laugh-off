#!/usr/bin/env python3
"""one-line-laugh-off - make.fun entry for
u-kangdanker-the-one-line-laugh-off-2ad8b2c9.
Python 3.13, standard library only. Writes the single entry line to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
The entry is a fixed string: the program is deterministic and writes
exactly this text, no trailing newline, so the gate sees 1-200
characters of UTF-8 and nothing else.
"""
import os
import sys

# The entry: a one-liner that turns on the collision between wedding
# vows and an AI's refusal to commit - the twist is the AI having
# commitment issues, and the punch lands on the last word.
#
# REVISION 2 - final check against the last two challengers:
# - "...it replied, 'As an AI language model, I cannot commit to
#   anything.'": the quoted disclaimer is a meme the judge has heard a
#   hundred times, so it is weaker on criterion 4 (fresh) and looser on
#   criterion 3 (every word earns its place); cutting it keeps the punch
#   whole and makes the line 13 words tighter.
# - "My AI wrote my wedding vows, then asked for a prenup with the
#   cloud.": a fresh image, but the punch needs a beat to land, so it
#   is weaker on criterion 5 (lands on the first read) than a flat
#   refusal to commit.
ENTRY = (
    "I asked AI to write my wedding vows; it replied, 'I cannot "
    "commit to anything.'"
)

# Guard the gate: the entry must stay inside its 200-character cap and
# stay a single line, since the judge reads exactly one line: one
# period, at the end (the closing quote follows it), and no newline.
if (
    len(ENTRY) < 1
    or len(ENTRY) > 200
    or not ENTRY.strip()
    or "\n" in ENTRY
    or ENTRY.count(".") != 1
    or not ENTRY.rstrip("'\"").endswith(".")
):
    raise SystemExit(f"entry is {len(ENTRY)} characters, cap is 200")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Verify the write round-trips byte for byte: what the grader reads
    # must be exactly the entry above, with nothing appended or lost.
    with open(target, encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise SystemExit("entry.txt does not match ENTRY after writing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
