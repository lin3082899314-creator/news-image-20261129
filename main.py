#!/usr/bin/env python3
"""Entry point for the news-image-20261129 submission.

Standard library only. It copies the already-drawn entry.png sitting
next to this file to the output location:

  1. $MAKEFUN_OUTPUT_DIR, if set
  2. /output, if that directory exists
  3. a path given as the first command-line argument

It never imports Pillow or generate_news_image: the judging image has
no Pillow installed, and the picture is drawn ahead of time.
"""

import os
import shutil
import sys


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1

    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    if not dest_dir and os.path.isdir("/output"):
        dest_dir = "/output"
    if not dest_dir and len(argv) > 1:
        dest_dir = argv[1]
    if not dest_dir:
        print("no output directory: set MAKEFUN_OUTPUT_DIR, "
              "create /output, or pass a path", file=sys.stderr)
        return 1

    os.makedirs(dest_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(dest_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
