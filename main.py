#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261203.

Writes the pre-built front-page image (entry.png, bundled in this
repository) to /output/entry.png. The copy is byte-for-byte identical
on every run. Standard library only; no network access.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
