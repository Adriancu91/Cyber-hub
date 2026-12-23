"""Scoate din PyTorch (procesor) valori de referință pentru generatorul crate-ului: randint pe mai multe intervale
(și în jurul pragului de 2^28 / 2^32), rand float64 și multinomial cu înlocuire. Scrie ../pachet_kronos/tests/aur/generator.txt.
Rulat: python3 -I valori_generator.py (PyTorch 2.14.1+cpu)."""
import sys
import torch

out = []
def linie(*x):
    out.append(" ".join(str(v) for v in x))

linie("torch", torch.__version__)
SEMINTE = [0, 1, 5, 1163, 1164, 2**32 - 1, 2**40 + 7, 20261028]
INTERVALE = [1, 2, 1000, 2**28 - 1, 2**28, 2**28 + 1, 600_000_000, 2**31, 2**32 - 1, 2**32, 2**32 + 1,
             1_350_000_000, 5_000_000_000, 2**62 + 3]
for s in SEMINTE:
    for r in INTERVALE:
        g = torch.Generator().manual_seed(s)
        v = torch.randint(r, (640,), generator=g).tolist()  # 640 > 624: trece prin răsucire
        linie("randint", s, r, len(v), *v)
    g = torch.Generator().manual_seed(s)
    v = torch.rand(400, generator=g, dtype=torch.float64).tolist()
    linie("rand64", s, len(v), *[x.hex() for x in v])
PONDERI = [[0.4, 0.2, 0.0, 0.0, 0.0, 0.3, 0.1], [1.0], [0.0, 1.0], [1e-9, 1 - 1e-9], [3.0, 1.0, 0.0, 2.0],
           [1/7] * 7, [0.0, 0.0, 0.5, 0.0, 0.5, 0.0, 0.0]]
for s in SEMINTE[:5]:
    for p in PONDERI:
        for n in (2, 12, 700):
            g = torch.Generator().manual_seed(s)
            v = torch.multinomial(torch.tensor(p, dtype=torch.float64), n, replacement=True, generator=g).tolist()
            dupa = torch.rand(3, generator=g, dtype=torch.float64).tolist()  # cât a consumat multinomial
            linie("multinomial", s, n, ",".join(x.hex() for x in p), len(v), *v, "|", *[x.hex() for x in dupa])
open(sys.argv[1] if len(sys.argv) > 1 else "../pachet_kronos/tests/aur/generator.txt", "w").write("\n".join(out) + "\n")
