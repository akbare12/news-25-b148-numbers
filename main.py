#!/usr/bin/env python3
"""Entry point for the make.fun grader (standard library only).

Copies the pre-rendered entry.png next to this file into the output
directory the grader provides via MAKEFUN_OUTPUT_DIR.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote " + dst)
    print("bytes: %d" % os.path.getsize(dst))


if __name__ == "__main__":
    main()
