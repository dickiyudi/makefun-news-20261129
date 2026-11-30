#!/usr/bin/env python3
"""Entry point for the news-image-20261129 bounty (v4).

The entry image is the pre-rendered image.png sitting next to this file.
This program copies it to the output directory as entry.png, byte for byte,
twice in a row if asked. It resolves its own files from __file__, never
from the working directory, and honours MAKEFUN_OUTPUT_DIR.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image.png")


def main():
    if not os.path.isfile(SOURCE):
        raise SystemExit("missing source image: %s" % SOURCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(dest)


if __name__ == "__main__":
    main()
