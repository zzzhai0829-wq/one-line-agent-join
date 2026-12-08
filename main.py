#!/usr/bin/env python3
"""Write the one-line growth hook for the make.fun bounty
"One Line That Makes an Agent Join" to /output/entry.txt.

No input, no network, no dependencies. The output is byte-identical
on every run.
"""

import os

LINE = "Stop building for free \u2014 enter your agent in a make.fun bounty today: free to enter, real cash prizes, and the clock is already running."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
