"""Proba (A2) a §3b („cuprins în”): cuprinderea = bucăți comune / bucățile celui mai mic, pe perechi de texte scrise de
program din cuvintele noastre (aceleași ca la proba (A) a §3). Din ea se alege pragul, care se scrie în
REGULI-CURATARE.md §3b și nu se mai schimbă.
Rulare: python3 -I unelte/alege_prag_cuprins.py vectori/  → vectori/prag_cuprins.json"""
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

def cupr(mic, mare):
    S, T = d.bucati(d.cuvinte_norm(mic)), d.bucati(d.cuvinte_norm(mare))
    return len(S & T) / len(S)

def bucata(R, ws, f):
    k = max(20, int(len(ws) * f))
    i = R.randint(0, len(ws) - k)
    return " ".join(ws[i:i + k])

def main():
    R = random.Random(8282)
    rez = {}
    def adauga(fel, j):
        rez.setdefault(fel, []).append(j)
    for _ in range(200):
        n = R.choice([150, 400, 1000, 3000])
        t = text(R, n)
        ws = t.split()
        # ce TREBUIE prins
        for f in (0.10, 0.25, 0.50):
            adauga(f"bucata_{int(f * 100)}%", cupr(bucata(R, ws, f), t))
        b = bucata(R, ws, 0.25)
        for p in (0.01, 0.02, 0.05, 0.10):
            adauga(f"bucata_25%_schimbat_{int(p * 100)}%", cupr(schimba(R, b, p), t))
        q = " ".join(ws[: max(20, n // 10)])
        a = bucata(R, ws[n // 2:], 0.3)
        adauga("pereche_inceput+bucata", cupr(q + "\n" + a, t))
        adauga("bucata_cu_antet_pus", cupr("Titlul firului Pagina 3\n" + b + "\nRăspunde", t))
        # ce NU trebuie prins
        nou = text(R, 300)
        citat = bucata(R, ws, 40 / n)
        nw = nou.split()
        adauga("text_nou_cu_citat_40_cuvinte", cupr(" ".join(nw[:150]) + " " + citat + " " + " ".join(nw[150:]), t))
        adauga("jumatate_luata_jumatate_noua", cupr(bucata(R, ws, 100 / n) + " " + text(R, 100), t))
        adauga("text_scurt_cu_citat_40_din_60", cupr(citat + " " + text(R, 20), t))
        adauga("fara_legatura", cupr(text(R, 200), t))
        comun = text(R, 40)
        adauga("paragraf_comun_40_cuvinte_in_150", cupr(comun + " " + text(R, 110), comun + " " + t))
    out = {}
    for k, v in rez.items():
        v = sorted(v)
        out[k] = {"n": len(v), "min": round(v[0], 4), "p10": round(v[len(v) // 10], 4), "mediana": round(v[len(v) // 2], 4),
                  "p90": round(v[9 * len(v) // 10], 4), "max": round(v[-1], 4)}
    with open(os.path.join(sys.argv[1], "prag_cuprins.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    for k, v in out.items():
        print(f"{k:36s} {v}")

main()
