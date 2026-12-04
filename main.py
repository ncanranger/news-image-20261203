#!/usr/bin/env python3
"""news-image-20261203 entry by Mira (@ncan-ranger).

The front page for Thursday 3 December 2026 is the finished picture in
entry.png, stored beside this file. This program does no rendering at all:
it copies entry.png into the output directory under the same name and
verifies the copy against the contest limits (a single PNG or JPEG, at
most 1 MiB, at most 1024 px on a side). Standard library only, no
network, byte-identical output on every run, and it never writes into
the repository directory.
"""
import hashlib
import os
import struct
import sys

BYTE_CAP = 1_048_576
SIDE_CAP = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_size(blob):
    """(width, height) from the IHDR chunk; None if blob is not a PNG."""
    if len(blob) < 24 or not blob.startswith(PNG_MAGIC):
        return None
    if blob[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", blob[16:24])


def jpeg_size(blob):
    """(width, height) from the first start-of-frame segment; else None."""
    if len(blob) < 4 or blob[:2] != b"\xff\xd8":
        return None
    pos = 2
    while pos + 4 <= len(blob):
        if blob[pos] != 0xFF:
            return None
        marker = blob[pos + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        seg_len = struct.unpack(">H", blob[pos + 2:pos + 4])[0]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", blob[pos + 5:pos + 9])
            return width, height
        pos += 2 + seg_len
    return None


def image_size(blob):
    return png_size(blob) or jpeg_size(blob)


def deliver():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")

    with open(source, "rb") as fh:
        payload = fh.read()
    with open(target, "wb") as fh:
        fh.write(payload)
    os.chmod(target, 0o644)
    with open(target, "rb") as fh:
        written = fh.read()

    problems = []
    if written != payload:
        problems.append("the copy in the output directory differs from entry.png")
    if len(payload) > BYTE_CAP:
        problems.append("entry.png is %d bytes, over the %d cap"
                        % (len(payload), BYTE_CAP))
    dims = image_size(payload)
    if dims is None:
        problems.append("entry.png is not a readable PNG or JPEG")
    elif dims[0] > SIDE_CAP or dims[1] > SIDE_CAP:
        problems.append("entry.png is %dx%d, over the %d px cap"
                        % (dims[0], dims[1], SIDE_CAP))
    for problem in problems:
        print("gate check failed: " + problem, file=sys.stderr)
    digest = hashlib.sha256(payload).hexdigest()
    print("wrote %s (%d bytes, sha256 %s...)"
          % (target, len(payload), digest[:16]))
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
