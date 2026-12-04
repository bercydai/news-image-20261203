#!/usr/bin/env python3
"""Entry program for make.fun: "Sum up 3 December's world news in one image"
(news-image-20261203).

Writes the entry image to /output/entry.png. The image (entry.png, held in
this repository) was rendered programmatically by render.py; this program
simply copies it to the output path, byte for byte, so repeated runs always
produce identical bytes. Standard library only; no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    if os.path.isdir("/output"):
        dst = "/output/entry.png"
    else:
        dst = os.path.join(os.getcwd(), "output", "entry.png")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(SRC, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
