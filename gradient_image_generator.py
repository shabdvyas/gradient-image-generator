#!/usr/bin/env python3
"""
gradient_image_generator.py - Generate gradient images (PPM and PNG).

Gradient types: horizontal, vertical, diagonal, radial.
Colours are given as hex codes, e.g. #ff0000 #0000ff.
Writes PPM by default, or PNG with --format png (zlib + struct, stdlib only).

Usage:
    python3 gradient_image_generator.py out.ppm --from #ff0000 --to #0000ff --type diagonal
    python3 gradient_image_generator.py out.png --format png --type radial --size 200x200
    python3 gradient_image_generator.py --demo
"""
import argparse
import math
import struct
import sys
import zlib


def parse_hex(s):
    s = s.lstrip("#")
    if len(s) != 6:
        raise ValueError(f"Colour must be #rrggbb, got {s!r}")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def generate(width, height, c1, c2, kind):
    pixels = []
    cx, cy = width / 2, height / 2
    max_dist = math.hypot(cx, cy) or 1
    for y in range(height):
        for x in range(width):
            if kind == "horizontal":
                t = x / max(width - 1, 1)
            elif kind == "vertical":
                t = y / max(height - 1, 1)
            elif kind == "diagonal":
                t = (x + y) / max(width + height - 2, 1)
            else:  # radial
                t = min(math.hypot(x - cx, y - cy) / max_dist, 1.0)
            pixels.append(lerp(c1, c2, t))
    return pixels


def write_ppm(path, width, height, pixels):
    with open(path, "wb") as f:
        f.write(f"P6\n{width} {height}\n255\n".encode())
        f.write(bytes(b for px in pixels for b in px))


def write_png(path, width, height, pixels):
    def chunk(ctype, cdata):
        return (struct.pack(">I", len(cdata)) + ctype + cdata +
                struct.pack(">I", zlib.crc32(ctype + cdata) & 0xFFFFFFFF))
    raw = b"".join(b"\x00" + bytes(b for px in pixels[y * width:(y + 1) * width]
                                  for b in px) for y in range(height))
    out = bytearray(b"\x89PNG\r\n\x1a\n")
    out += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    out += chunk(b"IDAT", zlib.compress(raw))
    out += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(bytes(out))


def main(argv=None):
    p = argparse.ArgumentParser(description="Generate a gradient image.")
    p.add_argument("output", nargs="?", help="Output file (.ppm or .png)")
    p.add_argument("--from", dest="c1", default="#ff0000", help="Start colour #rrggbb")
    p.add_argument("--to", dest="c2", default="#0000ff", help="End colour #rrggbb")
    p.add_argument("--type", dest="kind", default="horizontal",
                   choices=["horizontal", "vertical", "diagonal", "radial"])
    p.add_argument("--size", default="120x80", help="WxH, e.g. 200x200")
    p.add_argument("--format", choices=["ppm", "png"], default=None)
    p.add_argument("--demo", action="store_true")
    args = p.parse_args(argv)

    try:
        width, height = (int(v) for v in args.size.lower().split("x"))
    except ValueError:
        p.error("--size must be WxH, e.g. 200x200")
    if width < 1 or height < 1:
        p.error("--size dimensions must be positive")

    if args.demo or not args.output:
        dst = args.output or "demo_gradient.png"
        fmt = args.format or ("png" if dst.endswith(".png") else "ppm")
        print("Demo: diagonal gradient #ff8800 -> #0044ff, 120x80")
        c1, c2, kind = parse_hex("#ff8800"), parse_hex("#0044ff"), "diagonal"
    else:
        dst = args.output
        fmt = args.format or ("png" if dst.endswith(".png") else "ppm")
        c1, c2, kind = parse_hex(args.c1), parse_hex(args.c2), args.kind

    pixels = generate(width, height, c1, c2, kind)
    if fmt == "png":
        write_png(dst, width, height, pixels)
    else:
        write_ppm(dst, width, height, pixels)
    print(f"Gradient ({kind}, #{c1[0]:02x}{c1[1]:02x}{c1[2]:02x} -> "
          f"#{c2[0]:02x}{c2[1]:02x}{c2[2]:02x}) {width}x{height} -> {dst} ({fmt})")
    print(f"Corner pixels: top-left {pixels[0]}, bottom-right {pixels[-1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
