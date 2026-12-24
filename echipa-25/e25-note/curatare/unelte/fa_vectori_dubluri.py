"""Vectorii §3 (dubluri): colecții de texte de probă (cuvintele noastre), cu copii identice, aproape identice și fără
legătură; răspunsul îl dă martorul. Rulare: python3 -I unelte/fa_vectori_dubluri.py vectori/ [SĂMÂNȚĂ N]"""
import json, os, random, sys, zlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import dubluri_martor as d
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori.py"), encoding="utf-8").read()
ns = {"__file__": __file__}
exec(src.replace("\nmain()\n", "\n"), ns)
RO, STRAIN = ns["RO"], ns["STRAIN"]
ALTE = [w for v in STRAIN.values() for w in v]

def text(R, n):
    out = []
    for _ in range(n):
        w = R.choice(RO) if R.random() < 0.9 else R.choice(ALTE)
        out.append(w)
        out.append(R.choice([" ", " ", " ", ", ", ". ", "\n", " - ", " 12 "]))
    return "".join(out)

def schimba(R, t, p):
    ws = t.split(" ")
    for i in range(len(ws)):
        if R.random() < p:
            x = R.random()
            ws[i] = R.choice(RO) if x < 0.4 else ("" if x < 0.7 else ws[i] + " " + R.choice(RO))
    return " ".join(ws)

def colectie(R):
    docs = []
    baze = []
    for i in range(R.randint(1, 40)):
        x = R.random()
        if baze and x < 0.15:
            docs.append(R.choice(baze))                                         # identic
        elif baze and x < 0.25:
            b = R.choice(baze)                                                  # identic după normalizare
            docs.append(R.choice([b.upper(), b.replace(" ", "  "), b.replace("ș", "ş"), "„" + b + "”", b.replace(",", ";")]))
        elif baze and x < 0.55:
            docs.append(schimba(R, R.choice(baze), R.choice([0.005, 0.01, 0.02, 0.05, 0.08, 0.1, 0.15, 0.3])))
        elif baze and x < 0.6:
            b = R.choice(baze)
            docs.append(b[: len(b) // R.choice([2, 3])])
        elif baze and x < 0.68:                                                 # bucată (cuprins în), poate schimbată
            ws = R.choice(baze).split(" ")
            k = R.randint(1, len(ws))
            i = R.randint(0, len(ws) - k)
            b = " ".join(ws[i:i + k])
            docs.append(schimba(R, b, R.choice([0, 0, 0.01, 0.03, 0.1])) if R.random() < 0.5 else b)
        elif baze and x < 0.71:                                                 # „pereche”: început + bucată
            ws = R.choice(baze).split(" ")
            a = R.randint(1, max(1, len(ws) // 4))
            i = R.randint(a, len(ws))
            docs.append(" ".join(ws[:a]) + "\n" + " ".join(ws[i:i + R.randint(1, 80)]))
        elif baze and x < 0.74:                                                 # mama vine după: un text mare care le cuprinde
            t = R.choice(baze) + " " + text(R, R.choice([5, 30, 200])) + " " + R.choice(baze)
            baze.append(t)
            docs.append(t)
        elif x < 0.65:
            docs.append(R.choice(["", "  ", "...", "\n", "— 12 —"[:1]]))
        elif x < 0.72:
            docs.append(text(R, R.randint(1, 4)))
        else:
            t = text(R, R.choice([8, 20, 60, 200]))
            baze.append(t)
            docs.append(t)
    ids = [R.choice(["t", "doc_", "ro/wiki/", "\"ghilimele\"", "ă\\b", "\U0001F600"]) + str(i) for i in range(len(docs))]
    return list(zip(ids, docs))

def vector(R, col):
    asc = R.random() < 0.5
    intrare = "".join(json.dumps({"id": a, "text": b, **({"sursa": "proba"} if R.random() < 0.3 else {})},
                                 ensure_ascii=asc) + R.choice(["\n", "\n", "\n\n", "\r\n"]) for a, b in col)
    citit = [(o["id"], o["text"]) for o in (json.loads(l) for l in intrare.split("\n") if l.strip(" \t\r"))]
    rap, rez = d.dubluri(citit)
    return {"intrare": intrare, "raport": rap, "rezumat": rez}

def main():
    dest = sys.argv[1]
    sam, n = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (7777, 220)
    R = random.Random(sam)
    vs = [vector(R, c) for c in ([], [("a", "")], [("a", "x"), ("b", "X")],
                                 [("a", "unu doi trei patru cinci șase"), ("b", "unu doi trei patru cinci şapte")],
                                 [("a", "Unu doi trei patru"), ("b", "unu, DOI. trei — patru")])]
    # egalitate: C seamănă la fel de mult cu A și cu B (păstrate amândouă) → se alege primul păstrat
    for nx, ny in ((100, 60), (40, 30), (12, 8)):
        X = " ".join(f"x{i}" for i in range(nx))
        Y = " ".join(f"y{i}" for i in range(ny))
        Z = " ".join(f"z{i}" for i in range(ny))
        vs.append(vector(R, [("A", X + " " + Y), ("B", X + " " + Z), ("C", X)]))
        vs.append(vector(R, [("B", X + " " + Z), ("A", X + " " + Y), ("C", X)]))
    # §3b la margine: 19 / 20 de cuvinte, mama înainte și după, lanț, doi copii înghițiți deodată, egalitate între mame,
    # plafonul listelor (o bucată comună în peste 64 de texte)
    W = [f"w{i}" for i in range(400)]
    for m in (19, 20, 21):
        mic = " ".join(W[100:100 + m])
        mare = " ".join(W[:300])
        vs.append(vector(R, [("mare", mare), ("mic", mic)]))
        vs.append(vector(R, [("mic", mic), ("mare", mare)]))
    vs.append(vector(R, [("c", " ".join(W[50:80])), ("a", " ".join(W[40:120])), ("b", " ".join(W[:300])),
                         ("c2", " ".join(W[55:85])), ("d", " ".join(W[200:260]))]))
    vs.append(vector(R, [("m1", " ".join(W[:150]) + " " + " ".join(f"p{i}" for i in range(100))),
                         ("m2", " ".join(W[:150]) + " " + " ".join(f"q{i}" for i in range(100))),
                         ("copil", " ".join(W[20:80]))]))
    for nfr in (63, 64, 65, 70):
        comun = " ".join(W[300:330])
        col = [(f"f{i}", comun + " " + " ".join(f"u{i}_{j}" for j in range(120))) for i in range(nfr)]
        col.append(("bucata", comun))
        col.append(("bucata2", " ".join(W[300:325]) + " " + " ".join(f"u3_{j}" for j in range(4))))
        # bucăți pe jumătate în partea comună (liste pline): se găsesc doar dacă bucățile necunoscute se socotesc
        col.append(("bucata3", " ".join(W[315:330]) + " " + " ".join(f"u5_{j}" for j in range(25))))
        col.append(("bucata4", " ".join(W[318:330]) + " " + " ".join(f"u7_{j}" for j in range(12))))
        vs.append(vector(R, col))
    for prag in (799, 800, 801):                                               # cuprinderea exact la prag
        for _ in range(3):
            base = [f"k{i}" for i in range(R.randint(40, 200))]
            i = R.randint(0, 10)
            mic = base[i:i + R.randint(25, 30)]
            # schimbăm cuvinte la coadă până ajunge cuprinderea cât mai aproape de prag
            for nsch in range(0, len(mic)):
                t = mic[:len(mic) - nsch] + [f"n{j}" for j in range(nsch)]
                S = d.bucati(t); T = d.bucati(base)
                if len(S & T) * 1000 < prag * len(S):
                    break
                cand = t
            vs.append(vector(R, [("b", " ".join(base)), ("m", " ".join(cand))]))
            vs.append(vector(R, [("m", " ".join(cand)), ("b", " ".join(base))]))
    vs += [vector(R, colectie(R)) for _ in range(n)]
    nume = "dubluri.jsonl.z" if len(sys.argv) <= 3 else "dubluri_nesalvate.jsonl.z"
    with open(os.path.join(dest, nume), "wb") as f:
        f.write(zlib.compress("".join(json.dumps(v, ensure_ascii=False) + "\n" for v in vs).encode("utf-8"), 9))
    tot = {"identice": 0, "aproape": 0, "cuprinse": 0, "goale": 0, "pastrate": 0}
    for v in vs:
        r = json.loads(v["rezumat"])
        for k in tot:
            tot[k] += r[k]
    print(len(vs), "colecții;", tot)

main()
