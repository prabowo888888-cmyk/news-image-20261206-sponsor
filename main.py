#!/usr/bin/env python3
"""Copy the rendered front page to the grader output directory.

The image is rendered at build time and shipped as entry.png next to this
script. At run time this program only copies that file into
MAKEFUN_OUTPUT_DIR (default /output). It writes nothing beside itself,
uses only the standard library, and needs no network.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src) or os.path.getsize(src) == 0:
        print("entry.png is missing or empty", file=sys.stderr)
        return 1
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        print("copy size mismatch", file=sys.stderr)
        return 1
    print("wrote " + dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
