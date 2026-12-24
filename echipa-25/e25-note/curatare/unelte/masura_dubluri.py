"""Cât pierd benzile (LSH) și plafonul listelor (§3b) față de compararea cu toate textele păstrate (nu e prag). Rulare: python3 -I unelte/masura_dubluri.py vectori/"""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import dubluri_martor as d
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori_dubluri.py"), encoding="utf-8").read()
ns = {"__file__": __file__}
exec(src.replace("\nmain()\n", "\n"), ns)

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
        r2 = json.loads(d.dubluri(col, plafon=None, toate=True)[1])
        br["aproape"] += r2["aproape"]
        lsh["cuprinse"] = lsh.get("cuprinse", 0) + r["cuprinse"]; br["cuprinse"] = br.get("cuprinse", 0) + r2["cuprinse"]
    out = {"texte": ndoc, "aproape_cu_benzi": lsh["aproape"], "aproape_cu_toate": br["aproape"],
           "cuprinse_cu_benzi_si_plafon": lsh["cuprinse"], "cuprinse_cu_toate_fara_plafon": br["cuprinse"],
           "comparatii_exacte_cu_benzi": comp}
    with open(os.path.join(sys.argv[1], "dubluri_masura.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(out)

main()
