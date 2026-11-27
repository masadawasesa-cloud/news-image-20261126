#!/usr/bin/env python3
"""Entry for make.fun news-image-20261126 — "The World in One Day".

The newspaper page for Thursday 26 November 2026 is drawn ahead of time
and shipped in this repository as entry.png. This program's only job is
to place those exact bytes at the output location the runner asks for:
MAKEFUN_OUTPUT_DIR when set, otherwise /output. Standard library only,
no network, deterministic — two runs produce byte-identical output.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
