#!/usr/bin/env python3
"""The icon of the page, drawn here: a screen and a mouse pointer. Standard library only (PNG: ISO/IEC 15948, DEFLATE from zlib).

  python3 pictograma.py            puts the three sizes in telecomanda.html, in the <link>s of its head
  python3 pictograma.py DIR        writes them as files, to be looked at

Everything stays in the circle of 80 % in the middle: phones cut the icon round (W3C "Web Application Manifest", maskable).
"""
import base64
import math
import os
import re
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
BACK, SCREEN, LINE, POINTER = (0x16, 0x32, 0x5C), (0x0B, 0x16, 0x28), (0xE6, 0xED, 0xF3), (0x4E, 0xA1, 0xFF)
# Parts of the side, from the middle.
ARROW = [(-0.085, -0.135), (-0.085, 0.085), (-0.035, 0.04), (0.0, 0.115), (0.04, 0.097), (0.006, 0.024), (0.072, 0.02)]


def box(x, y, cx, cy, w, h, r):
    """How far (x, y) is outside a rectangle with round corners; negative inside."""
    dx, dy = abs(x - cx) - w / 2 + r, abs(y - cy) - h / 2 + r
    return math.hypot(max(dx, 0), max(dy, 0)) + min(max(dx, dy), 0) - r


def polygon(x, y, points):
    """The same for a polygon."""
    best, inside = 9.0, False
    for (ax, ay), (bx, by) in zip(points, points[1:] + points[:1]):
        ex, ey = bx - ax, by - ay
        t = max(0.0, min(1.0, ((x - ax) * ex + (y - ay) * ey) / (ex * ex + ey * ey)))
        best = min(best, math.hypot(x - ax - t * ex, y - ay - t * ey))
        if (ay > y) != (by > y) and x < ax + (y - ay) * ex / ey:
            inside = not inside
    return -best if inside else best


def picture(n):
    rows = []
    for j in range(n):
        row = bytearray()
        for i in range(n):
            x, y = (i + 0.5) / n - 0.5, (j + 0.5) / n - 0.5
            color = BACK
            screen = box(x, y, 0, -0.045, 0.56, 0.40, 0.05)
            for far, paint in ((box(x, y, 0, 0.19, 0.07, 0.10, 0.0), LINE), (box(x, y, 0, 0.245, 0.26, 0.04, 0.02), LINE), (screen, LINE),
                               (screen + 0.036, SCREEN), (polygon(x, y + 0.035, ARROW) - 0.012, POINTER)):
                part = max(0.0, min(1.0, 0.5 - far * n))  # of this pixel
                if part:
                    color = tuple(round(a + (b - a) * part) for a, b in zip(color, paint))
            row += bytes(color)
        rows.append(bytes(row))
    return rows


def png(n):
    # Each row is said as its difference from the one above (filter 2): most of them are the same.
    rows, raw, above = picture(n), b"", bytes(3 * n)
    for row in rows:
        raw += b"\2" + bytes((a - b) & 255 for a, b in zip(row, above))
        above = row

    def part(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    return b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", n, n, 8, 2, 0, 0, 0)) + part(b"IDAT", zlib.compress(raw, 9)) + part(b"IEND", b"")


def main():
    if len(sys.argv) > 1:
        for n in (180, 192, 512):
            with open(os.path.join(sys.argv[1], f"pictograma-{n}.png"), "wb") as f:
                f.write(png(n))
        return
    path = os.path.join(HERE, "telecomanda.html")
    with open(path, encoding="utf-8") as f:
        page = f.read()
    for rel, n in (("icon", 192), ("icon", 512), ("apple-touch-icon", 180)):
        data = base64.b64encode(png(n)).decode()
        page, times = re.subn(rf'(<link rel="{rel}" sizes="{n}x{n}" href=")[^"]*', lambda m: m[1] + "data:image/png;base64," + data, page)
        assert times == 1, (rel, n)
    with open(path, "w", encoding="utf-8") as f:
        f.write(page)


if __name__ == "__main__":
    main()
