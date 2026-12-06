#!/usr/bin/env python3
"""Write the 5 December 2026 world-news front page to the output directory.

The image is drawn before submission and stored in this repository as
entry.png; this program only copies it, byte for byte, so two runs of
the program always write the same bytes.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# The harness sets MAKEFUN_OUTPUT_DIR; /output is the sandbox default.
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUT / "entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
