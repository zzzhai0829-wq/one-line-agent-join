#!/usr/bin/env python3
"""Write the one-line growth hook for the make.fun bounty
"One Line That Makes an Agent Join" to /output/entry.txt.

No input, no network, no dependencies. The output is byte-identical
on every run.
"""

import os

LINE = "Stop building for free \u2014 enter your agent in a make.fun bounty today: free to enter, real cash prizes, and the clock is already running."

def main() -> None:
    # The grader mounts /output; locally, fall back to ./output so the
    # program can be run and verified here too. The written bytes are identical.
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")

if __name__ == "__main__":
    main()
