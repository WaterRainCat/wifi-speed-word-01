#!/usr/bin/env python3
"""Write one word for the current Wi-Fi speed to /output/entry.txt."""

import os

ENTRY = "Buffering. Subtitles finished the episode without me."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
