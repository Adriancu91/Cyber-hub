#!/usr/bin/env python3
"""Compară perechile scrise de `perechi_ro --scrie A` cu cele ale martorului (`martor.py --scrie B`), rând cu rând, ca
obiecte JSON (nu ca octeți: scrierea semnelor poate diferi). Tipărește câte rânduri are fiecare fișier și câte diferă;
iese cu 1 la prima nepotrivire de număr sau la orice rând diferit. Folosire: python3 -I compara_scrise.py A B"""
import json, os, sys

a, b = sys.argv[1], sys.argv[2]
rau = 0
for f in ("definitii.jsonl", "proverbe.jsonl", "teatru.jsonl"):
    fa, fb = os.path.join(a, f), os.path.join(b, f)
    if not os.path.exists(fa) and not os.path.exists(fb):
        continue
    la = [json.loads(x) for x in open(fa, encoding="utf-8")] if os.path.exists(fa) else []
    lb = [json.loads(x) for x in open(fb, encoding="utf-8")] if os.path.exists(fb) else []
    dif = sum(1 for x, y in zip(la, lb) if x != y) + abs(len(la) - len(lb))
    print("%s: %d / %d rânduri, %d diferite" % (f, len(la), len(lb), dif))
    rau += dif
print("LA FEL" if rau == 0 else "DIFERĂ")
sys.exit(1 if rau else 0)
