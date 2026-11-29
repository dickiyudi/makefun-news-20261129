"""Entry for make.fun: Sum up 29 November's world news in one image.

Deterministic and offline: it only copies the image this repo holds
(image.png, built by make_image.py) to /output/entry.png.
It writes the same bytes on every run. The picture itself is the
entry; this program just delivers it, unchanged, to the judge.
"""
import os
import shutil

SOURCE = "image.png"
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
