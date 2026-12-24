#!/usr/bin/env python3
"""The square to scan (imperechere/src/qr.rs) read by a reader that is not ours, straight and photographed badly on purpose.

  cargo build --release && python3 proba_patrat.py

The reader: the Python package `zxing-cpp`, only for this proof, never part of the project. The prediction: ../predictii/T5b.md, B1.
"""
import os
import random
import subprocess
import sys

import numpy as np
import zxingcpp
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "target", "release", "patrat")
QUIET = 4


def squares(texts):
    out = subprocess.run([TOOL], input="".join(f"q {t.hex()}\n" for t in texts), capture_output=True, text=True, check=True).stdout.split("\n")
    return [None if ln == "-" else np.array([[c == "1" for c in row] for row in ln.split("/")]) for ln in out[:len(texts)]]


def picture(square, scale):
    wide = np.pad(square, QUIET)
    return Image.fromarray(np.where(np.kron(wide, np.ones((scale, scale), dtype=bool)), 16, 240).astype(np.uint8))


def bad(img, dice):
    """Seen from the side, turned, out of focus, with noise, like a hand-held phone in front of a monitor."""
    w, h = img.size
    big = Image.new("L", (w * 2, h * 2), 60)
    big.paste(img, (w // 2, h // 2))
    img = big.rotate(dice.uniform(-25, 25), Image.BICUBIC, fillcolor=60)
    k = dice.uniform(-0.00025, 0.00025), dice.uniform(-0.00025, 0.00025)
    img = img.transform(img.size, Image.PERSPECTIVE, (1 + k[0] * w, dice.uniform(-.08, .08), 0, dice.uniform(-.08, .08), 1 + k[1] * h, 0, *k), Image.BICUBIC, fillcolor=60)
    img = img.filter(ImageFilter.GaussianBlur(dice.uniform(0.5, 2.0)))
    noise = np.random.default_rng(dice.randrange(1 << 30)).normal(0, 14, (img.size[1], img.size[0]))
    return Image.fromarray(np.clip(np.asarray(img) + noise, 0, 255).astype(np.uint8))


def read(img):
    found = zxingcpp.read_barcodes(img, formats=zxingcpp.BarcodeFormat.QRCode)
    return bytes(found[0].bytes) if found else None


def main():
    dice = random.Random(24)
    # Every length once, then the addresses that will really be there.
    texts = [bytes(dice.randrange(256) for _ in range(n)) for n in range(1, 181)]
    texts += [f"https://{'a' * dice.randrange(5, 60)}.example/telecomanda.html#cod={''.join(dice.choices('0123456789ABCDEFGHJKMNPQRSTVWXYZ', k=12))}".encode() for _ in range(120)]
    all_of_them = squares(texts)
    sizes = sorted({len(s) for s in all_of_them})
    straight = sum(read(picture(s, 4)) == t for s, t in zip(all_of_them, texts))
    photos = [(s, t) for s, t in zip(all_of_them, texts) if t.startswith(b"https")]
    seen = sum(read(bad(picture(s, 8), dice)) == t for s, t in photos)
    # Up to 15 % of the area may be lost: a patch over it must not matter.
    patched = 0
    for s, t in photos:
        s = s.copy()
        a = int((0.05 * s.size) ** 0.5)
        x, y = dice.randrange(9, len(s) - 9 - a), dice.randrange(9, len(s) - 9 - a)
        s[y:y + a, x:x + a] = True
        patched += read(picture(s, 4)) == t
    addresses = sorted({(len(t), len(s)) for s, t in photos})
    print(f"proba: marimi {sizes}; o adresa de {addresses[0][0]}-{addresses[-1][0]} de semne: {addresses[0][1]}-{addresses[-1][1]} de patratele pe latura")
    ok = straight == len(texts) and seen >= 0.95 * len(photos) and squares([b"x" * 181]) == [None]
    print(f"proba: B1 drepte {straight} din {len(texts)}; strambe si neclare {seen} din {len(photos)}; cu o pata de 5 % {patched} din {len(photos)}: {'DA' if ok else 'NU'}")
    sys.exit(not ok)


if __name__ == "__main__":
    main()
