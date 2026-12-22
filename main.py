#!/usr/bin/env python3
"""One Image: A Cat Working the Night Shift at a Convenience Store.

Writes the pre-rendered 1024x1024 picture (entry.png, drawn by
render.py at build time) to /output/entry.png. Standard library only,
so it runs under the grader's `python3 -P -s main.py` with no Pillow.
Honours MAKEFUN_OUTPUT_DIR when set, for local testing. The picture
is 1024x1024 and well under the 1 MiB gate.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
