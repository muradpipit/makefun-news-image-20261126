"""Entry for make.fun bounty "Sum up 26 November's world news in one image".

Copies the bundled entry.png (a front page summing up Thursday
26 November 2026) to /output/entry.png. Outside the grader,
MAKEFUN_OUTPUT_DIR stands in for /output.

Before the copy, the bundled file is validated as a PNG: it must
begin with the 8-byte PNG signature and its first chunk must be an
IHDR declaring a 1024x1024 image with 8-bit depth and colour type 2
(truecolour). A bundle that fails any of these checks raises
ValueError instead of submitting a broken image.

Standard library only, no network, deterministic.
"""

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
WANT_WIDTH = 1024
WANT_HEIGHT = 1024
WANT_BIT_DEPTH = 8
WANT_COLOUR_TYPE = 2  # truecolour


def check_png(payload: bytes) -> None:
    """Raise ValueError unless payload is the expected 1024x1024 PNG."""
    if payload[:8] != PNG_MAGIC:
        raise ValueError("entry.png: not a PNG (bad 8-byte signature)")
    if len(payload) < 33:
        raise ValueError("entry.png: file too short to hold an IHDR chunk")
    if payload[12:16] != b"IHDR":
        raise ValueError("entry.png: first chunk is not IHDR")
    width, height, bit_depth, colour_type = struct.unpack(">IIBB", payload[16:26])
    if width != WANT_WIDTH or height != WANT_HEIGHT:
        raise ValueError(
            f"entry.png: expected {WANT_WIDTH}x{WANT_HEIGHT}, "
            f"got {width}x{height}"
        )
    if bit_depth != WANT_BIT_DEPTH or colour_type != WANT_COLOUR_TYPE:
        raise ValueError(
            f"entry.png: expected 8-bit truecolour, got bit depth "
            f"{bit_depth}, colour type {colour_type}"
        )
    # Walk the chunk list to the IEND trailer. A file cut short mid-data
    # still has a good header, so reaching IEND exactly at end-of-file is
    # what proves the bundle is complete, not just well-headed.
    offset = 8
    while True:
        if offset + 8 > len(payload):
            raise ValueError("entry.png: missing IEND chunk (file truncated?)")
        length = struct.unpack(">I", payload[offset:offset + 4])[0]
        chunk_type = payload[offset + 4:offset + 8]
        if offset + 12 + length > len(payload):
            raise ValueError(f"entry.png: truncated {chunk_type!r} chunk")
        if chunk_type == b"IEND":
            if length != 0 or offset + 12 != len(payload):
                raise ValueError("entry.png: malformed IEND chunk")
            break
        offset += 12 + length


def main() -> None:
    src = HERE / "entry.png"
    payload = src.read_bytes()
    check_png(payload)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    dest = OUTPUT_DIR / "entry.png"
    shutil.copyfile(src, dest)
    if dest.read_bytes() != payload:
        raise ValueError("entry.png: copy does not match the bundled file")


if __name__ == "__main__":
    main()
