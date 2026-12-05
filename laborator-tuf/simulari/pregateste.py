"""Builds the bench data: local text only (man pages, Python's own library, /usr/share/doc), split by document.

Output in date/: train.bin / val.bin (raw bytes, documents separated by 0x1e), docs-train.npy (start offsets).
Validation = every 20th document (fixed, never trained on). Byte-level: bpb = loss / ln 2, no tokenizer needed.
"""
import hashlib
import random
import re
from pathlib import Path

import numpy as np

D = Path(__file__).parent / "date"
SEP = b"\x1e"


def docs():
    for name in ("man.txt", "py.txt", "doc.txt"):
        for part in (D / name).read_bytes().split(b"\n" + SEP + b"\n"):
            part = re.sub(rb"[ \t]+\n", b"\n", part)
            part = re.sub(rb"\n{3,}", b"\n\n", part).strip()
            if len(part) >= 200:
                yield part


def main():
    all_docs = list(docs())
    random.Random(1234).shuffle(all_docs)
    val = [d for i, d in enumerate(all_docs) if i % 20 == 0]
    train = [d for i, d in enumerate(all_docs) if i % 20 != 0]
    for name, part in (("train", train), ("val", val)):
        buf = bytearray()
        starts = []
        for d in part:
            starts.append(len(buf))
            buf += d + SEP
        (D / f"{name}.bin").write_bytes(bytes(buf))
        np.save(D / f"docs-{name}.npy", np.array(starts + [len(buf)], dtype=np.int64))
        print(name, len(part), "documente", len(buf), "octeti")
    # exact duplicates in train, for L4
    seen = {}
    dup = 0
    for d in train:
        h = hashlib.blake2b(d, digest_size=16).digest()
        dup += h in seen
        seen[h] = 1
    print("duplicate exacte in train:", dup)


if __name__ == "__main__":
    main()
