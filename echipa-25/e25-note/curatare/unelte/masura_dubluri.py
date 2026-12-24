"""Cât pierd benzile (LSH) față de compararea cu toate textele păstrate (nu e prag). Rulare: python3 -I unelte/masura_dubluri.py vectori/"""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import dubluri_martor as d
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori_dubluri.py"), encoding="utf-8").read()
ns = {"__file__": __file__}
exec(src.replace("\nmain()\n", "\n"), ns)

def toate(docs, tau=d.TAU_MII):
    """Fără benzi: fiecare text se compară cu toate cele păstrate."""
    exacte, pastrate, n = {}, [], {"identice": 0, "aproape": 0}
    for id_, text in docs:
        ws = d.cuvinte_norm(text)
        if not ws:
            continue
        k = "\x1f".join(ws)
        if k in exacte:
            n["identice"] += 1; continue
        S = d.bucati(ws)
        if any(len(S & T) * 1000 >= tau * (len(S) + len(T) - len(S & T)) for T in pastrate):
            n["aproape"] += 1; continue
        exacte[k] = 1
        pastrate.append(S)
    return n

def main():
    R = random.Random(7878)
    lsh = {"aproape": 0}; br = {"aproape": 0}; comp = 0; ndoc = 0
    for _ in range(120):
        col = []
        for _ in range(5):
            col += ns["colectie"](R)
        rap, rez = d.dubluri(col)
        r = json.loads(rez)
        lsh["aproape"] += r["aproape"]; comp += r["comparatii"]; ndoc += r["documente"]
        br["aproape"] += toate(col)["aproape"]
    out = {"texte": ndoc, "aproape_cu_benzi": lsh["aproape"], "aproape_cu_toate": br["aproape"],
           "comparatii_exacte_cu_benzi": comp}
    with open(os.path.join(sys.argv[1], "dubluri_masura.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(out)

main()
