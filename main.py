#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry point for make.fun news-image-20261203.

Copies the bundled front-page image (entry.png, drawn by draw_news.py)
to the output path the grader expects. Standard library only: no network,
no drawing at run time, deterministic - every run writes the same bytes.

Usage: python3 main.py [output-path]
  output path defaults to $MAKEFUN_OUTPUT_DIR/entry.png,
  else /output/entry.png.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if len(sys.argv) > 1:
        dest = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        dest = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png")
    else:
        dest = "/output/entry.png"
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dest)
    print("wrote", dest)


if __name__ == "__main__":
    main()
