#!/usr/bin/env python3
"""47 Tabs, One Typo - make.fun entry.

Writes one line: the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo. Python 3.13 stdlib only, no network.
"""

from pathlib import Path

LINE = "The typo was in tab 1. The other 46 tabs are character witnesses."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
