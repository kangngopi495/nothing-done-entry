#!/usr/bin/env python3
"""Nothing Done, Beautifully Explained — make.fun entry.

Writes one line to /output/entry.txt: an engineer's daily standup update
after a day of getting nothing done. Standard library only.
"""

import os

ENTRY = (
    "Yesterday I sat through four hours of sprint planning, renamed ticket "
    "OPS-1147 twice and re-estimated it once, and closed my laptop having "
    "moved exactly one card "
    "\u2014 from 'In Progress' to 'In Progress, but louder'."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
