#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes exactly one joke line - a single line of dialogue in the voice of a
GPS unit speaking to a driver who is completely lost - to /output/entry.txt.
"""

import os

JOKE = "Turn left in 200 metres. Fair warning: I have no idea where we are, but I will say all of it with total confidence."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
