#!/usr/bin/env python3
"""Write the entry line for make.fun's "The GPS Has No Idea Where You Are".

One line of dialogue, spoken by a GPS unit that is still calm and chirpy
while confidently rerouting its driver somewhere that is plainly not a
road at all -- into a river, then straight through a field -- and
narrating it as if that were the plan all along.

Standard library only. Writes the single line to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR, falling back to the directory
containing this script when the variable is absent.
"""

import os
import sys

LINE = (
    "Recalculating \u2014 in 200 metres, turn left into the river and "
    "continue straight through the field; the road is just shy, trust me."
)


def main() -> int:
    # The entry is exactly one line: refuse to emit anything else.
    if not LINE or "\n" in LINE or "\r" in LINE:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
