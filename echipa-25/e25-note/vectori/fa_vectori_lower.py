"""e25-note: `str.lower()` + `normal()` ale lui Python 3.12 pe 4.000 de texte scurte făcute de program (`random.Random(3131)`):
litere din toate scripturile cu majuscule, Σ între caractere ignorabile (apostrof, semne combinate, `\\u00ad`), İ, spații
Unicode. Testul `note_r4/tests/lower.rs` cere aceleași rezultate. Date inventate; nu sunt date de antrenare.

    python3.12 -I vectori/fa_vectori_lower.py <dosarul examene/ din hub> vectori/r4_lower.json
"""
import importlib
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve() / "r4" / "program"))
scurgeri = importlib.import_module("scurgeri")
R = random.Random(3131)
CUL = [c for c in map(chr, range(0x20, 0x2C00)) if c.lower() != c or c.upper() != c][:3000] + list("ΣΣΣΣ'’.:·\u0345\u0301\u00ad\u200d ")
ALTE = ["\u00a0", "\u2003", "\n", "\r", "\x1c", "\u0130", "ẞ", "𐐀", "𞤀", "ǅ", "ﬀ", "\u10d0", "ᏸ", "Ꭰ", "😀", "ş", "Ţ", "\U0001e900"]
texte = []
for _ in range(4000):
    t = "".join(R.choice(CUL) if R.random() < 0.8 else R.choice(ALTE) for _ in range(R.randint(0, 12)))
    texte.append([t, t.lower(), scurgeri.normal(t)])
Path(sys.argv[2]).write_text(json.dumps(texte, ensure_ascii=False) + "\n", encoding="utf-8")
