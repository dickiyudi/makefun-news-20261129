"""Entry program for make.fun bounty "Sum up 29 November's world news in one image".

Copies the pre-built image.png that sits next to this file to the
grader's output location. Deterministic, offline, stdlib only.

The source image is resolved from this file's own directory, never
from the current working directory, so the program works no matter
where the grader runs it from. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable when set, otherwise it
defaults to /output.
"""

import os
import shutil

# Source image: always next to this file, independent of cwd.
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png")

# Output: MAKEFUN_OUTPUT_DIR/entry.png, defaulting to /output/entry.png.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> None:
    """Copy the entry image to the output path, creating dirs as needed.

    A plain byte-for-byte copy: running it twice writes the exact same
    bytes both times, with no network, randomness, or timestamps involved.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
