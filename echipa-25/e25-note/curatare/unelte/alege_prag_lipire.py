"""Proba pasului 18 (lipirea rândurilor): texte scrise de program din propozițiile noastre (`fa_vectori_sita.py`), rupte
la o lățime, cu paragrafe despărțite prin rând gol, prin retragere sau doar prin rândul scurt de la sfârșit (ca la PDF),
plus versuri, liste, dialoguri și titluri. Pentru fiecare `\\n` știm dacă e o rupere de rând (trebuie lipit) sau o
graniță (trebuie lăsat). Proba (A) alege pragul „plin”, proba (B) — altă sămânță — îl verifică, neschimbat.
Rulare: python3 -I unelte/alege_prag_lipire.py vectori/  → vectori/prag_lipire.json"""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import lipire_martor as LM
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori_sita.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori_sita.py")}
exec(src.replace("\nmain()\n", "\n"), ns)
PROP = ns["PROP_RO"]

def rupe(cuv, W, retras=""):
    """Rupere lacomă: rânduri de cel mult W semne (un cuvânt mai lung rămâne singur)."""
    rs, cur = [], retras
    for w in cuv:
        if cur.strip() and len(cur) + 1 + len(w) > W:
            rs.append(cur); cur = w
        else:
            cur = (cur + " " + w) if cur.strip() else (cur + w)
    rs.append(cur)
    return rs

def document(R):
    """Întoarce (textul, lista de etichete pentru fiecare „\\n”: (trebuie_lipit, felul))."""
    W = R.randint(45, 95)
    stil = R.choice(["gol", "retras", "nimic"])
    rand, et = [], []          # rânduri; et[i] = eticheta „\n”-ului de după rândul i
    def adauga(rs, fel_rupere, fel_granita):
        for i, r in enumerate(rs):
            rand.append(r)
            et.append((i + 1 < len(rs), fel_rupere if i + 1 < len(rs) else fel_granita))
    def separa():
        if stil == "gol" and rand:
            rand.append(""); et.append((False, "rand_gol"))
    poezie = R.random() < 0.15
    for _ in range(R.randint(2, 9)):
        x = R.random()
        if poezie or x < 0.08:                                    # versuri: strofe de 3–8 rânduri scurte
            separa()
            for _ in range(R.randint(3, 8)):
                ws = " ".join(R.sample(PROP, 1)).split()
                i = R.randrange(len(ws)); k = R.randint(3, 8)
                v = " ".join(ws[i:i + k]).rstrip(".,")
                v = v[:1].upper() + v[1:]
                rand.append(v + R.choice([",", "", ".", ";"])); et.append((False, "vers"))
        elif x < 0.16:                                            # listă
            separa()
            for _ in range(R.randint(2, 6)):
                ws = R.choice(PROP).split()
                rand.append(R.choice(["- ", "* ", "• ", "1. "]) + " ".join(ws[:R.randint(2, 9)]).rstrip("."))
                et.append((False, "lista"))
        elif x < 0.26:                                            # dialog: replici care se pot rupe și ele
            separa()
            for _ in range(R.randint(2, 5)):
                ws = ("— " + " ".join(R.sample(PROP, R.randint(1, 2)))).split()
                adauga(rupe(ws, W), "rupere_dialog", "dialog")
        else:                                                     # paragraf de proză, uneori cu un titlu înainte
            separa()
            if R.random() < 0.15:
                ws = R.choice(PROP).split()
                rand.append(" ".join(ws[:R.randint(2, 5)]).rstrip(".,").capitalize()); et.append((False, "titlu"))
                if stil == "gol":
                    rand.append(""); et.append((False, "rand_gol"))
            ws = " ".join(R.sample(PROP, R.randint(1, 8))).split()
            adauga(rupe(ws, W, " " * R.randint(2, 5) if stil == "retras" else ""), "rupere", "paragraf")
    et[-1] = None
    t = "\n".join(rand)
    return t, et[:-1]

def masoara(R, nd, prag, fraza=85, proza=50):
    LM.PRAG_PLIN_PROC, LM.PRAG_FRAZA_PROC, LM.PROZA_PROC = prag, fraza, proza
    tot = {}
    for _ in range(nd):
        t, et = document(R)
        p = LM.pas_lipire(t)
        lipite = {poz for poz, _, _ in p.sch}
        pozitii = [i for i, c in enumerate(t) if c == "\n"]
        assert len(pozitii) == len(et)
        for poz, (trebuie, fel) in zip(pozitii, et):
            d = tot.setdefault(fel, {"n": 0, "lipite": 0})
            d["n"] += 1
            d["lipite"] += poz in lipite
    bune = sum(v["lipite"] if f.startswith("rupere") else v["n"] - v["lipite"] for f, v in tot.items())
    n = sum(v["n"] for v in tot.values())
    return {"hotarari_bune": bune, "hotarari": n, "pe_fel": dict(sorted(tot.items()))}

def main():
    """Alegerea pe (A): cele mai multe hotărâri bune, cu condiția (scrisă înainte de (B)) ca versurile lipite greșit să fie
    sub 2 %. Prima formă a regulii (criteriul „proză” pe bloc, fără semnul frazei) a dat 11.919 / 12.573 la pragul 75."""
    out = {"A": {}, "B": {}}
    for prag in (70, 75, 80, 85, 90):
        for fraza in (0, 85, 90, 95):
            for proza in (40, 50, 60):
                out["A"][f"{prag}/{fraza}/{proza}"] = masoara(random.Random(1818), 400, prag, fraza, proza)
    def vers_ok(v):
        x = v["pe_fel"]["vers"]
        return x["lipite"] * 100 < 2 * x["n"]
    best = max((k for k, v in out["A"].items() if vers_ok(v)), key=lambda k: out["A"][k]["hotarari_bune"])
    out["ales"] = best
    p, f, z = (int(x) for x in best.split("/"))
    out["B"][best] = masoara(random.Random(2828), 400, p, f, z)
    with open(os.path.join(sys.argv[1], "prag_lipire.json"), "w", encoding="utf-8") as fo:
        json.dump(out, fo, ensure_ascii=False, indent=1)
    for k, v in sorted(out["A"].items(), key=lambda kv: -kv[1]["hotarari_bune"])[:6]:
        print("A", k, v["hotarari_bune"], "/", v["hotarari"], {f: (x["lipite"], x["n"]) for f, x in v["pe_fel"].items()})
    print("ales", best)
    v = out["B"][best]
    print("B", best, v["hotarari_bune"], "/", v["hotarari"], {f: (x["lipite"], x["n"]) for f, x in v["pe_fel"].items()})

main()
