#!/usr/bin/env python3
"""Copy the finished front page into the harness output directory.

The rendered image (entry.png, next to this file) sums up the world
news of Thursday 3 December 2026 in a single picture. The harness runs:

    MAKEFUN_OUTPUT_DIR=out python3 main.py

which drops a copy of entry.png into the output directory.
"""

import os
import shutil
import sys

ONE_MEBIBYTE = 1024 * 1024


def entry_paths():
    """Return (source image, destination image) for this run."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return source, os.path.join(out_dir, "entry.png")


def main():
    source, target = entry_paths()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print(f"wrote {target} ({size} bytes)", file=sys.stderr)
    if size > ONE_MEBIBYTE:
        print("warning: entry.png is over the 1 MiB gate limit", file=sys.stderr)


if __name__ == "__main__":
    main()
