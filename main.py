#!/usr/bin/env python3
"""Umbrella Broke Excuse: one sentence from the umbrella itself.

Writes a single shameless, almost-reasonable excuse (200 characters or
fewer) to /output/entry.txt. No input, no network, no dependencies.
"""
import os

# Revised: keep the hundred drizzles, the bus-stop gust and the 9am
# meeting, but swap the training complaint for a pettier, more shameless
# punchline -- the umbrella treats flipping inside out as earned leave.
# "9am" also keeps the entry to exactly one full stop, so it can never
# be misread as more than one sentence.
EXCUSE = (
    "Look, after a hundred polite drizzles you sprinted me straight into "
    "a bus-stop gust on the way to your 9am meeting, so I flipped inside "
    "out and took the sick day I had clearly earned."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
