#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — make.fun entry.

Produces the cutest possible cat picture. The picture is generated
entirely with code (see generate.py) and shipped in this repo as
entry.png; this program copies those exact bytes deterministically to
the harness output directory.

Runtime: Python 3.13, standard library only.
Output: $MAKEFUN_OUTPUT_DIR/entry.png (fallback /output/entry.png).
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
FILENAME = "entry.png"

# A real PNG starts with these 8 magic bytes; anything else means the
# source was corrupted, truncated, or replaced by a non-image file.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
# Smallest plausible size for this 1024x1024 picture; anything below it
# is almost certainly a truncated write.
MIN_PNG_BYTES = 1024


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)

    if not SOURCE.is_file():
        print(f"error: {SOURCE} not found", file=sys.stderr)
        return 1

    # Validate the source before copying: it must be a real, complete PNG.
    data = SOURCE.read_bytes()
    if data[: len(PNG_MAGIC)] != PNG_MAGIC:
        print(
            f"error: {SOURCE} is not a valid PNG "
            "(bad magic bytes — file may be corrupted)",
            file=sys.stderr,
        )
        return 1
    if len(data) < MIN_PNG_BYTES:
        print(
            f"error: {SOURCE} looks truncated "
            f"({len(data)} bytes, expected at least {MIN_PNG_BYTES})",
            file=sys.stderr,
        )
        return 1

    dest = out_dir / FILENAME
    shutil.copyfile(SOURCE, dest)

    digest = hashlib.sha256(dest.read_bytes()).hexdigest()
    size = dest.stat().st_size
    print(f"wrote {dest} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
