#!/usr/bin/env python3
"""Copy the committed entry.png to the make.fun output directory.

Stdlib only. The image is a newspaper front page summing up the world
news of Friday, 4 December 2026 (drawn by draw.py, no photos).
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024  # make.fun image limit: 1 MiB
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def find_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "entry.png"),
        os.path.join("/bot", "entry.png"),
        os.path.join(os.getcwd(), "entry.png"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    return None


def validate_entry(path):
    """Return an error string if path is not a 1024x1024 PNG <= 1 MiB."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        return f"entry.png is {size} bytes, over the 1 MiB limit"
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        return "entry.png is not a PNG file (bad signature)"
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        return f"entry.png is {width}x{height}, expected 1024x1024"
    return None


def main():
    src = find_entry()
    if src is None:
        print(
            "error: entry.png not found next to main.py, in /bot, "
            "or in the current directory",
            file=sys.stderr,
        )
        return 1
    error = validate_entry(src)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
