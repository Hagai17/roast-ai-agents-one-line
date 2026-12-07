#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — writes one roast line to /output/entry.txt.

The line (written in this session; winner of local duels vs six strong proxy
rivals, win rate 1.00 in both orders — see duels.md):

    Call a cron job an agent and it demands its own sub-agents, a roadmap,
    and a funding round.

First version ran 106 characters with "AI" and "immediately" in it; both
were cut in revision — the judge brief asks that every word earn its place,
and the punch arrives sooner without them. Final line: 91 characters.
"""

import os

LINE = (
    "Call a cron job an agent and it demands its own sub-agents, "
    "a roadmap, and a funding round."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
