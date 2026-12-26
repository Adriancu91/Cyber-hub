"""Face o proba INVENTATA in forma pachetului DGT-Acquis (doua coloane aliniate), fara niciun text din sursa:
python3 -I proba_inventata.py DOSAR SAMANTA  ->  DOSAR/ro.txt, DOSAR/a1.txt."""
import random, sys
d, s = sys.argv[1], int(sys.argv[2])
rnd = random.Random(s)
cuv = ["articolul", "statele", "membre", "comisia", "regulament", "aplică", "decizie", "consiliul", "ţara", "şi",
       "în", "conformitate", "cu", "prezenta", "anexă", "\"ghilimele\"", "bară\\inversă", "tab\tîn", "PAȘAPORT", "data",
       "naşterii", "privind", "numirea", "Locul", "nașterii"]
nume = [f"L{2004 + i % 8}{i:04d}RO.doc" for i in range(300)]
R, A = [], []
for _ in range(900):
    n = rnd.choice(nume)
    for _ in range(rnd.randint(1, 30)):
        A.append(n)
        x = rnd.random()
        if x < 0.15: R.append("")
        elif x < 0.18: R.append("   ")
        else:
            t = " ".join(rnd.choice(cuv) for _ in range(rnd.randint(1, 40)))
            R.append(t + ("\r" if rnd.random() < 0.05 else ""))
open(f"{d}/ro.txt", "w", encoding="utf-8", newline="\n").write("\n".join(R) + "\n")
open(f"{d}/a1.txt", "w", encoding="utf-8", newline="\n").write("\n".join(A) + "\n")
