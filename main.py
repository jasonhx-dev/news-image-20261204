#!/usr/bin/env python3
"""Hand-in program for the make.fun news-image bounty
"Sum up 4 December's world news in one image".

Copies the finished image (entry.png, drawn by draw.py from verified
4 December 2026 news) into the output directory as entry.png.
Python 3.13, standard library only; run it with MAKEFUN_OUTPUT_DIR
set to the output directory, or it writes /output.

    rm -rf out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # The grader mounts the output directory and runs with cwd /:
    # never remove the output directory itself, only write into it.
    OUT.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    dst = OUT / "entry.png"
    shutil.copyfile(src, dst)
    print(f"ok: entry written to {dst} ({dst.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
