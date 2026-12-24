# e25-sim-c, SIM-MA: reface tabelul și verdictul DOAR din fișierele de cifre (rezultate/simMA/*.json, rezultate/simT/A-s*.json).
#   python3 analizaMA.py
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")
def j(p):
    return json.load(open(os.path.join(B, p)))
fin = [j(f"simT/A-s{s}.json")["nota_finala"] for s in (1, 2)]
z = abs(fin[0] - fin[1])
print(f"zgomotul |A-s1 - A-s2| = {z:.4f}; 2 x zgomotul = {2 * z:.4f}")
for brat in ("A", "Ap"):
    M = []
    for s in (1, 2):
        f = os.path.join(B, f"simMA/media-{brat}-s{s}.json")
        if os.path.exists(f):
            M.append(json.load(open(f)))
    if len(M) < 2:
        print(brat, ": lipsesc mediile"); continue
    print(f"\n{brat}: | pasul | s1 | s2 |")
    for p in M[0]["puncte"]:
        print(f"| {p} | {M[0]['puncte'][p]:.4f} | {M[1]['puncte'][p]:.4f} |")
    for k in ("media_3", "media_5"):
        d = [m[k] - m["final"] for m in M]
        dm = sum(d) / 2
        print(f"| {k} | {M[0][k]:.4f} | {M[1][k]:.4f} |  {k} - final: {d[0]:+.4f}, {d[1]:+.4f}, media {dm:+.4f}"
              + (f" -> PRAG: {'AJUTA' if dm <= -2 * z else 'NU AJUTA'}" if brat == "A" else " (fara prag)"))
