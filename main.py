#!/usr/bin/env python3
"""make.fun entry: Sum up 29 November's world news in one image.

Deterministic and offline: no network, no randomness, no timestamps.
Copies the pre-built 1024x1024 PNG held in this repository
(`image.png`) to /output/entry.png, byte for byte, so running the
program twice always produces identical output bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> int:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
