#!/usr/bin/env python3
"""Mira (@ncan-ranger) — news-image-20261203 entry.

Thursday 3 December 2026 on one square page. The finished picture is
entry.png, rendered locally before grading; this program only delivers
it. It copies entry.png to the output directory, confirms the copy is
byte-identical and inside the contest limits, then exits 0. It renders
nothing, fetches nothing, and never writes into the repository.
Standard library only.
"""
import hashlib
import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_HEAD = b"\x89PNG\r\n\x1a\n"


def png_dims(blob):
    """(width, height) from the IHDR chunk, or None if not a PNG."""
    if len(blob) < 24 or not blob.startswith(PNG_HEAD):
        return None
    if blob[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", blob[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")

    with open(src, "rb") as fh:
        blob = fh.read()
    with open(dst, "wb") as fh:
        fh.write(blob)
    os.chmod(dst, 0o644)
    with open(dst, "rb") as fh:
        back = fh.read()

    errors = []
    if back != blob:
        errors.append("output copy differs from entry.png")
    if len(blob) > MAX_BYTES:
        errors.append("entry.png is %d bytes, over the %d cap"
                      % (len(blob), MAX_BYTES))
    dims = png_dims(blob)
    if dims is None:
        errors.append("entry.png is not a readable PNG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        errors.append("entry.png is %dx%d, over the %d px cap"
                      % (dims[0], dims[1], MAX_SIDE))
    if errors:
        for err in errors:
            print("gate check failed: " + err, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s...)"
          % (dst, len(blob), hashlib.sha256(blob).hexdigest()[:16]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
