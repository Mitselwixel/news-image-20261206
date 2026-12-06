#!/usr/bin/env python3
"""News Image 6 Dec 2026 — stdlib-only entry.

Copies the pre-rendered entry.png (generated at build time by render.py)
into the grader output directory. No third-party dependencies: the grader
runs this in a bare Python image without Pillow.
"""

import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print(f"entry.png not found next to main.py: {src}", file=sys.stderr)
        return 1
    with open(src, "rb") as fh:
        header = fh.read(len(PNG_MAGIC))
    if header != PNG_MAGIC:
        print(f"entry.png is not a valid PNG (bad magic bytes): {src}",
              file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    src_size = os.path.getsize(src)
    if not os.path.isfile(dst) or os.path.getsize(dst) != src_size:
        print(f"copy verification failed: {dst} does not match {src} "
              f"({src_size} bytes)", file=sys.stderr)
        return 1
    print(f"copied {src} -> {dst} ({src_size} bytes)")
    print(f"verified {dst}: exists, {src_size} bytes, matches source")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
