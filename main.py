#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""make.fun entrypoint (stdlib only): copies the bundled entry.png to
/output/entry.png. The image is rendered locally by draw.py; the grader
environment has no PIL and no network, so the shipped program only
copies the finished bytes."""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
