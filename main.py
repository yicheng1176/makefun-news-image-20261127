#!/usr/bin/env python3
"""News image entry: sum up 27 November 2026's world news in one image.

Copies the poster (entry.png, rendered by draw_poster.py) to the output
path the grader reads.
"""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, out)
    # the grader reads the output as another user: make it world-readable
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
