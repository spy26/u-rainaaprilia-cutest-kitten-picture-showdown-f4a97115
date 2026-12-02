#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — make.fun entry (slot 30).

The bundled asset ``kitten.png`` lives next to this script. This program
verifies that the asset is a complete PNG or JPEG inside the competition
gate (at most 1 MiB, at most 1024x1024 pixels) and then copies its bytes
unchanged to ``$MAKEFUN_OUTPUT_DIR/entry.png``.

Standard library only; no network, no randomness, no clock. The output is
a byte-for-byte copy of the asset, so repeated runs are identical.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
ASSET_NAME = "kitten.png"
OUTPUT_NAME = "entry.png"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# PNG colour type -> allowed bit depths (per the PNG specification).
PNG_DEPTHS = {0: (1, 2, 4, 8, 16), 2: (8, 16), 3: (1, 2, 4, 8),
              4: (8, 16), 6: (8, 16)}


def die(message):
    """Report an error on stderr and exit 1 without writing any output."""
    print(f"error: {message}", file=sys.stderr)
    return 1


def png_dimensions(data):
    """Return (width, height) of a structurally complete PNG, else None.

    Walks every chunk from the signature to IEND, checking each chunk's
    CRC32 and requiring: exactly one IHDR as the first chunk with sane
    header fields (colour type, bit depth, compression, filter, interlace),
    at least one IDAT chunk carrying image data, and an empty IEND chunk
    as the very last bytes of the file.
    """
    if data[:8] != PNG_SIGNATURE:
        return None
    pos = 8
    width = height = None
    idat_seen = False
    first = True
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        chunk_type = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            return None
        if zlib.crc32(data[pos + 4:pos + 8 + length]) & 0xFFFFFFFF != \
                struct.unpack(">I", data[pos + 8 + length:end])[0]:
            return None
        if first and chunk_type != b"IHDR":
            return None
        first = False
        if chunk_type == b"IHDR":
            if width is not None or length != 13:
                return None
            width, height, depth, colour, comp, filt, interlace = struct.unpack(
                ">IIBBBBB", data[pos + 8:pos + 21])
            if colour not in PNG_DEPTHS or depth not in PNG_DEPTHS[colour]:
                return None
            if comp != 0 or filt != 0 or interlace not in (0, 1):
                return None
        elif chunk_type == b"IDAT":
            idat_seen = True
        elif chunk_type == b"IEND":
            if length != 0 or end != len(data):
                return None
            if width is None or not idat_seen:
                return None
            return (width, height)
        pos = end
    return None


def jpeg_dimensions(data):
    """Return (width, height) of a structurally complete JPEG, else None.

    Requires SOI at the start and EOI as the final two bytes, skips 0xFF
    fill bytes between markers, and reads the dimensions from the first
    SOF marker. A file that reaches SOS or EOI without a SOF is rejected.
    """
    if len(data) < 4 or data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        return None
    pos = 2
    while pos < len(data) - 1:
        if data[pos] != 0xFF:
            return None
        while pos < len(data) and data[pos] == 0xFF:
            pos += 1
        if pos >= len(data):
            return None
        marker = data[pos]
        pos += 1
        if marker in (0x00, 0xD8):
            return None
        if marker in (0x01, 0xD9) or 0xD0 <= marker <= 0xD7:
            if marker == 0xD9:
                return None  # EOI before any SOF
            continue
        if marker == 0xDA:
            return None  # SOS before any SOF
        if pos + 2 > len(data):
            return None
        seg_len = struct.unpack(">H", data[pos:pos + 2])[0]
        if seg_len < 2 or pos + seg_len > len(data):
            return None
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            payload = data[pos + 2:pos + seg_len]
            if len(payload) < 5:
                return None
            height, width = struct.unpack(">HH", payload[1:5])
            return (width, height)
        pos += seg_len
    return None


def describe_asset(data):
    """Return (format, width, height) or an error string for the asset."""
    if not data:
        return None, "asset is empty"
    if len(data) > MAX_BYTES:
        return None, (f"asset is {len(data)} bytes, "
                      f"over the {MAX_BYTES} byte limit")
    for label, parser in (("PNG", png_dimensions), ("JPEG", jpeg_dimensions)):
        dims = parser(data)
        if dims is not None:
            width, height = dims
            if width <= 0 or height <= 0:
                return None, f"dimensions {width}x{height} are not positive"
            if width > MAX_DIMENSION or height > MAX_DIMENSION:
                return None, (f"asset is {width}x{height}, over the "
                              f"{MAX_DIMENSION}x{MAX_DIMENSION} limit")
            return (label, width, height), None
    return None, "asset is not a complete PNG or JPEG image"


def main():
    program_dir = Path(__file__).resolve().parent
    try:
        data = (program_dir / ASSET_NAME).read_bytes()
    except OSError as exc:
        return die(f"cannot read asset {ASSET_NAME}: {exc}")

    info, error = describe_asset(data)
    if error is not None:
        return die(f"invalid asset: {error}")
    image_format, width, height = info

    output_dir_text = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not output_dir_text:
        return die("MAKEFUN_OUTPUT_DIR is not set")
    output_dir = Path(output_dir_text).resolve()
    if output_dir == program_dir:
        return die("output directory must not be the program directory")

    output_path = output_dir / OUTPUT_NAME
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(data)
    except OSError as exc:
        return die(f"cannot write {output_path}: {exc}")

    print(f"wrote {output_path} ({image_format}, {width}x{height}, "
          f"{len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
