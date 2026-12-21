#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — 'Telegram kakek'.

Writes exactly one line (no trailing newline) to /output/entry.txt.
Stdlib only. The line is a vintage telegram: news + advice + punchline
in one breath, with STOP as the period — short wins the tie-break.
"""

import os

LINE = "ARRIVED SAFE STOP THE HOTEL LOST MY SUITCASE STOP FOUND IT IN MY ROOM STOP I HAD HIDDEN IT FROM THIEVES STOP LOVE GRANDPA"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
