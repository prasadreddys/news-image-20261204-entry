"""Hand the finished front page to the grader, byte for byte.

The picture itself lives in entry.png next to this file. This script
only checks that the picture is a complete PNG inside the competition's
size limits, then places an exact copy at /output/entry.png — or in the
folder named by MAKEFUN_OUTPUT_DIR when that is set. It touches no
network and reads nothing outside its own folder, so two runs always
produce the same file.
"""
import binascii
import hashlib
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_SIDE = 1024
MAGIC = b"\x89PNG\r\n\x1a\n"
IEND_TAIL = b"IEND" + bytes.fromhex("ae426082")


def fail(msg):
    raise SystemExit("entry.png failed its check: " + msg)


def inspect(data):
    """Step through the PNG chunks; return its width and height."""
    if len(data) > MAX_BYTES:
        fail("over 1048576 bytes")
    if len(data) < 8 or data[:8] != MAGIC:
        fail("missing PNG signature")
    if not data.endswith(IEND_TAIL):
        fail("missing a proper IEND chunk")
    width = height = None
    pos = 8
    closed = False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        kind = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + length]
        if len(chunk) != length:
            fail("truncated chunk " + kind.decode("latin-1"))
        (crc,) = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])
        if binascii.crc32(kind + chunk) & 0xFFFFFFFF != crc:
            fail("bad CRC in chunk " + kind.decode("latin-1"))
        if kind == b"IHDR":
            (width, height) = struct.unpack(">II", chunk[:8])
            if not width or not height:
                fail("zero dimension")
            if width > MAX_SIDE or height > MAX_SIDE:
                fail("over 1024x1024")
        if kind == b"IEND":
            closed = True
            if pos + 12 + length != len(data):
                fail("bytes after IEND")
            break
        pos += 12 + length
    if width is None:
        fail("no IHDR chunk")
    if not closed:
        fail("no IEND chunk")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png"), "rb") as f:
        blob = f.read()
    width, height = inspect(blob)
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    with open(dest, "wb") as f:
        f.write(blob)
    with open(dest, "rb") as f:
        if f.read() != blob:
            fail("written copy differs from entry.png")
    print("wrote %s (%dx%d, %d bytes, sha256 %s)"
          % (dest, width, height, len(blob),
             hashlib.sha256(blob).hexdigest()[:16]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
