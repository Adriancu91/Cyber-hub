"""Pașii 6–8: valori de probă scoase din Python 3.12 (doar biblioteca standard), pentru părțile crate-ului care trebuie să
scrie la fel ca Python: `repr` pe numere reale, `format(x, "g")`, `json.dumps(…, ensure_ascii=False, indent=1)` și
generatorul `random.Random(samanta)` (`getrandbits`, `randint`, `sample`). Scrie `../pachet_kronos/tests/aur/python.txt`.

    python3.12 -I valori_python.py
"""
import json
import math
import random
import struct
import sys
from pathlib import Path

IESIRE = Path(__file__).resolve().parent / "../pachet_kronos/tests/aur/python.txt"
r = []


def hx(x: float) -> str:
    return struct.pack("<d", x).hex()


# numere reale: repr și %g
real = [0.0, -0.0, 1.0, -1.0, 0.1, 0.0006, 1e-05, 1e-08, 6e-4, 1.3, 2280.0, 15.2 * 60.0, 1.9 * 60.0, 9.5 * 60.0,
        1e16, 1e15, 9999999999999998.0, 123456789012345678.0, 1e-4, 0.00011, 1e-07, 5e-324, 1.7976931348623157e308,
        math.inf, -math.inf, math.nan, 2.5, 12.5, 10.0, 50.0, 90.0, 87.5, 33.333333333333336, 1 / 3, 2 / 3, 0.5e-4,
        123456.5, 1234567.0, 999999.5, 9999995.0, 0.000123456789, 100.0 - 12.5, 1e22, 1e21, 3.0e-5, 52 / 40]
gen = random.Random(1)
for _ in range(300):
    e = gen.randint(-30, 30)
    real.append(gen.random() * 10.0 ** e)
    real.append(float(gen.randint(0, 10 ** 8)) / 10 ** gen.randint(0, 9))
    real.append(struct.unpack("<d", gen.getrandbits(64).to_bytes(8, "little"))[0])
for x in real:
    if math.isfinite(x):
        r.append(f"repr {hx(x)} {x!r}")
        r.append(f"g {hx(x)} {format(x, 'g')}")
    else:
        r.append(f"repr {hx(x)} {json.dumps(x)}")

# json.dumps pe texte (ensure_ascii=False) și pe structuri (indent=1)
texte = ["", "a", "ă ș ț î â", 'ghilimele " și \\ bară', "\n\r\t\b\f", "\x00\x01\x1f\x7f", "\u2028\u2029", "…→",
         "😀 \U0001F600", "<|endoftext|>", "C:\\Windows\\x"]
for t in texte:
    r.append("text " + t.encode("utf-8").hex() + " " + json.dumps(t, ensure_ascii=False).encode("utf-8").hex())
structuri = [{}, [], {"a": []}, {"a": {}}, [1, [2, []], {"b": None}], {"x": True, "y": False, "z": None, "n": -5,
             "r": 0.5, "l": [1.0, 2, "t"], "d": {"k": {"k2": [{}]}}}, [[[]]], 7, "s", None, 12345678901234567]
for s in structuri:
    r.append("struct " + json.dumps(s, separators=(",", ":")).encode().hex() + " "
             + json.dumps(s, ensure_ascii=False, indent=1).encode("utf-8").hex())

# random.Random(samanta)
for samanta in [0, 1, 2219, -77, 5, 2**32, 2**32 + 1, 2**63 - 1, -(2**40) - 3, 4242]:
    g = random.Random(samanta)
    r.append(f"bits {samanta} " + " ".join(str(g.getrandbits(k)) for k in [1, 5, 31, 32, 33, 50, 63, 64]))
    g = random.Random(samanta)
    r.append(f"randint {samanta} " + " ".join(str(g.randint(a, b)) for a, b in
                                              [(0, 0), (0, 1), (5, 9), (-3, 3), (2714, 3701), (0, 2**33), (10, 10 + 2**40)]))
    for n, k in [(10, 0), (10, 10), (96, 10), (96, 48), (360, 36), (180, 90), (312, 39), (100000, 700), (1000, 400), (5, 2),
                 (86, 10), (85, 10), (277, 48), (278, 48)]:
        g = random.Random(samanta)
        s = g.sample(range(n), k)
        r.append(f"sample {samanta} {n} {k} " + ",".join(map(str, s)) + " dupa " + str(g.getrandbits(32)))

IESIRE.write_text(f"# Python {sys.version.split()[0]}\n" + "\n".join(r) + "\n", encoding="utf-8")
print(len(r), "rânduri")
