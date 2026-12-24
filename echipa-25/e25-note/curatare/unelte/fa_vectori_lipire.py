"""Vectorii pasului 18 (§2b, `--lipeste`): texte scrise de program din propozițiile noastre (ruperi de rând, paragrafe,
versuri, liste, dialoguri, pagini cu `\\f`, cratime la capăt de rând, rânduri exact la praguri), trecute prin martor cu
`lipire=True`. Rulare: python3 -I unelte/fa_vectori_lipire.py vectori/ [SĂMÂNȚĂ N]"""
import json, os, random, sys, zlib
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "martor"))
import curata_martor as m
import lipire_martor as LM
src = open(os.path.join(D, "alege_prag_lipire.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(D, "alege_prag_lipire.py")}
exec(src.replace("\nmain()\n", "\n"), ns)
PROP, rupe, document = ns["PROP"], ns["rupe"], ns["document"]

def vector(t, fara):
    o, pasi = m.curata(t, fara, lipire=True)
    return {"intrare": t, "fara": fara, "lipire": "da", "text": o, "jurnal": m.jurnal(pasi), "ambigue": m.ambigue(pasi),
            "rezumat": m.rezumat(t, o, pasi)}

def strica(R, t):
    """Ce poate veni de la un cititor de PDF: \\r\\n, spații la capăt, pagini, cratime la capăt de rând."""
    x = R.random()
    if x < 0.2:
        t = t.replace("\n", "\r\n")
    elif x < 0.35:
        t = t.replace("\n", "  \n")
    elif x < 0.5:
        rs = t.split("\n")
        for _ in range(R.randint(1, 3)):
            i = R.randrange(len(rs))
            rs[i] = rs[i] + "\f"
        t = "\n".join(rs).replace("\f\n", "\f")
    elif x < 0.65:
        ws = t.split(" ")
        for _ in range(R.randint(1, 4)):
            i = R.randrange(len(ws))
            w = ws[i]
            if len(w) > 4 and "\n" not in w:
                k = R.randint(2, len(w) - 2)
                ws[i] = w[:k] + R.choice(["-", "\u00ad", "\u2010"]) + "\n" + R.choice([w[k:], w[k:].capitalize()])
        t = " ".join(ws)
    return t

def la_prag(R):
    """Texte cu rânduri exact la 80 % / 85 % din lățime și cu proporția rândurilor pline lângă 40 %."""
    W = R.randint(40, 90)
    out = []
    for proc in (79, 80, 81, 84, 85, 86):
        L = (proc * W + 99) // 100
        def rand(n, fin="."):
            s = ""
            while len(s) < n:
                s = (s + " " + R.choice(PROP).split()[R.randint(0, 3)]).strip()
            s = s[:n - len(fin)].rstrip() + fin
            while len(s) < n:
                s = s[:-len(fin)] + "a" + fin
            return s
        rs = [rand(W, "a")] * 4 + [rand(L, R.choice([".", "a", "!"])), R.choice(PROP), rand(W, "o"), "Ultimul rând scurt."]
        out.append("\n".join(rs))
    for npline, nscurte in ((2, 3), (2, 4), (4, 6), (3, 5)):          # 40 % pline: exact, sub, peste
        rs = [("x" * (W - 2)) + " a" for _ in range(npline)] + [R.choice(PROP)[:W // 2] for _ in range(nscurte)]
        R.shuffle(rs)
        out.append("\n".join(" ".join(r.split()) if r.strip() else "a b" for r in rs))
    for nr in (4, 5, 6):                                                  # 5 rânduri cu ≥ 2 cuvinte
        out.append("\n".join(("cuvânt " * 12).strip() for _ in range(nr)))
    for w in (38, 39, 40, 41):                                            # lățimea 40
        out.append("\n".join(("ab " * 30)[:w].strip() + "x" * (w - len(("ab " * 30)[:w].strip())) for _ in range(6)))
    return out

def tintite(R):
    """Câte un text pentru fiecare margine a regulii, cu lățimea fixă W (rândurile „pline” au exact W semne)."""
    def rand(n, fin="a"):
        s = ""
        while len(s) < n:
            s = (s + " " + R.choice(["casa", "mere", "drum", "apa", "seara", "carte"])).strip()
        return s[:n - len(fin)].rstrip() + "x" * (n - len(fin) - len(s[:n - len(fin)].rstrip())) + fin
    out = []
    for W in (50, 61, 89, 94):
        corp = [rand(W) for _ in range(5)]
        for proc in (79, 80, 84, 85):
            L = (proc * W + 99) // 100
            for fin in ("a", ".", "…", "!"):
                out.append(("", "\n".join(corp + [rand(L, fin), "Mere " + rand(W - 5), rand(20)])))
        for b in ("1) mere", "2. mere", "— Mere", "– mere", "• mere", "12) mere", "1x mere", "  mere"):
            out.append(("", "\n".join(corp + [b + " " + rand(W - 12), rand(15)])))
        for h in ("-", "\u00ad", "\u2010"):
            for urm in ("Mere", "mere"):
                out.append((R.choice(["", "forma"]), "\n".join(corp[:3] + [rand(W - 1) + h, urm + " " + rand(W - 6), rand(10)])))
        for sep in ("\t", " ", "\t ", ""):
            out.append(("forma", "\n".join(corp[:3] + [sep] + corp[3:] + [rand(12)])))
    return out

def main():
    dest = sys.argv[1]
    sam, n = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (6161, 240)
    R = random.Random(sam)
    texte = ["", "\n", "un rând", "doi\ntrei"] + la_prag(R)
    for _ in range(n):
        t, _ = document(R)
        texte.append(strica(R, t))
    vs = []
    for t in texte:
        vs.append(vector(t, R.choice(["", "", "diacritice", "forma"])))
    for fara, t in tintite(R):
        vs.append(vector(t, fara))
    nume = "lipire.jsonl.z" if len(sys.argv) <= 3 else "lipire_nesalvate.jsonl.z"
    with open(os.path.join(dest, nume), "wb") as f:
        f.write(zlib.compress("".join(json.dumps(v, ensure_ascii=False) + "\n" for v in vs).encode("utf-8"), 9))
    lip = sum(json.loads(v["rezumat"])["reguli"].get("forma.lipire_rand", 0) for v in vs)
    amb = sum(v["ambigue"].count("forma.lipire_rand") for v in vs)
    print(len(vs), "vectori;", lip, "rânduri lipite;", amb, "ambigue")

main()
