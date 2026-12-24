"""Proba (A) a §3: asemănarea Jaccard (bucăți de 5 cuvinte) pe perechi de texte de probă scrise de program din cuvintele
noastre. Din ea se alege pragul, care se scrie în REGULI-CURATARE.md §3 și nu se mai schimbă.
Rulare: python3 -I unelte/alege_prag.py vectori/  → vectori/prag_dubluri.json"""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import dubluri_martor as d
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori.py"), encoding="utf-8").read()
ns = {"__file__": __file__}
exec(src.replace("\nmain()\n", "\n"), ns)
RO = ns["RO"]

def text(R, n):
    return " ".join(R.choice(RO) for _ in range(n))

def schimba(R, t, p):
    ws = t.split()
    for i in range(len(ws)):
        if R.random() < p:
            x = R.random()
            if x < 0.4:
                ws[i] = R.choice(RO)
            elif x < 0.7:
                ws[i] = ""
            else:
                ws[i] = ws[i] + " " + R.choice(RO)
    return " ".join(w for w in ws if w)

def main():
    R = random.Random(7676)
    rez = {}
    def adauga(fel, j):
        rez.setdefault(fel, []).append(j)
    for _ in range(200):
        n = R.choice([60, 150, 400, 1000])
        t = text(R, n)
        for p in (0.01, 0.02, 0.05, 0.10, 0.20, 0.30):
            adauga(f"schimbat_{int(p * 100)}%", d.jaccard(t, schimba(R, t, p)))
        adauga("cu_antet_pus", d.jaccard(t, "Titlul cărții Pagina 3\n" + t + "\nPagina 4"))
        adauga("taiat_la_jumatate", d.jaccard(t, " ".join(t.split()[: n // 2])))
        adauga("fara_legatura", d.jaccard(t, text(R, n)))
        comun = text(R, 40)
        adauga("paragraf_comun_40_cuvinte", d.jaccard(comun + " " + text(R, n), comun + " " + text(R, n)))
    out = {}
    for k, v in rez.items():
        v = sorted(v)
        out[k] = {"n": len(v), "min": round(v[0], 4), "p10": round(v[len(v) // 10], 4), "mediana": round(v[len(v) // 2], 4),
                  "p90": round(v[9 * len(v) // 10], 4), "max": round(v[-1], 4)}
    with open(os.path.join(sys.argv[1], "prag_dubluri.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    for k, v in out.items():
        print(f"{k:28s} {v}")

main()
