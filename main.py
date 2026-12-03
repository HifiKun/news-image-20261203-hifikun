#!/usr/bin/env python3
"""Entry program for news-image-20261203: copy the entry image to the output dir.

The image (entry.png beside this file) sums up the world news of
Thursday 3 December 2026 in one picture. Run:
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)

size = os.path.getsize(DST)
print(f"wrote {DST} ({size} bytes)", file=sys.stderr)
if size > 1048576:
    print("warning: entry.png is over the 1 MiB gate limit", file=sys.stderr)
