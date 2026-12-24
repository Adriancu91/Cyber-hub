"""Vectorii §4 (limba): colecții de texte de probă (cuvinte scrise de noi, litere la întâmplare, amestecuri, texte scurte);
răspunsul îl dă martorul. Rulare: python3 -I unelte/fa_vectori_limba.py vectori/
Proba nesalvată pe textele UD (în afara hub-ului): ... DOSAR_IESIRE --ud DOSAR_UD"""
import json, os, random, sys, zlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import limba_martor as L
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori.py"), encoding="utf-8").read()
ns = {"__file__": __file__}
exec(src.replace("\nmain()\n", "\n"), ns)
RO, STRAIN = ns["RO"], ns["STRAIN"]
EN = ("the of and to in is that it was for on are with as his they be at one have this from or had by word but what "
      "some we can out other were all there when up use your how said an each she which do their time if will way about "
      "many then them write would like so these her long make thing see him two has look more day could go come did "
      "number sound no most people my over know water than call first who may down side been now find").split()

def text(R):
    x = R.random()
    n = R.choice([1, 2, 3, 5, 10, 30, 80])
    if x < 0.3:
        ws = [R.choice(RO) for _ in range(n)]
    elif x < 0.6:
        ws = [R.choice(EN) for _ in range(n)]
    elif x < 0.75:
        ws = [R.choice(STRAIN[R.choice(list(STRAIN))]) for _ in range(n)]
    elif x < 0.85:
        ws = [R.choice(RO + EN) for _ in range(n)]
    elif x < 0.95:
        ws = ["".join(R.choice("abcdefghijklmnopqrstuvwxyzăîșțâ") for _ in range(R.randint(1, 9))) for _ in range(n)]
    else:
        ws = [R.choice(["123", "4.5", "!!", "—", "...", "€", "\n"]) for _ in range(n)]
    sep = R.choice([" ", ", ", ". ", "\n", "  "])
    t = sep.join(ws) + R.choice(["", "", ".", "!", " ", "\n", " — 3"])
    if R.random() < 0.2:
        t = t.upper()
    return t

def vector(col):
    intrare = "".join(json.dumps({"id": a, "text": b}, ensure_ascii=False) + "\n" for a, b in col)
    rs, nr = [], {"ro": 0, "en": 0, "altceva": 0, "scurt": 0}
    for a, b in col:
        v = L.ghiceste(b)
        rs.append(json.dumps({"id": a, **v}, ensure_ascii=False, separators=(",", ":")) + "\n")
        nr[v["limba"]] += 1
    rez = {"format": "curatare-limba", "versiune": 1, "documente": len(col), **nr, "prag_mii": L.PRAG_MII,
           "min_litere": L.MIN_LITERE}
    return {"intrare": intrare, "raport": "".join(rs), "rezumat": json.dumps(rez, ensure_ascii=False, indent=1) + "\n"}

def main():
    dest = sys.argv[1]
    if len(sys.argv) > 3 and sys.argv[2] == "--ud":
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        src2 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "proba_limba.py"), encoding="utf-8").read()
        ns2 = {"__file__": __file__}
        exec(src2.replace("\nmain()\n", "\n"), ns2)
        vs = []
        for lb in ns2["UD"]:
            for k in (1, 3):
                ts = ns2["bucati"](sys.argv[3], lb, "test", k)
                vs.append(vector([(f"{lb}{k}_{i}", t) for i, t in enumerate(ts)]))
        nume = "limba_ud_nesalvat.jsonl.z"
    else:
        R = random.Random(7979)
        vs = [vector([]), vector([("a", ""), ("b", "abcdefghi"), ("c", "abcdefghij"), ("d", "ȘTIINȚĂ ŞI ŢARĂ"), ("e", "the the the")])]
        # la margine (găsite prin căutare): media exact la prag, sumele ro / en egale, semne la sfârșit
        prag = ["other fețele was come my Piatra", "will people vânt but on", "her pește an pește ȚARA Ștefan",
                "will who își thing will did", "carte has știință noapte", "like noapte Timișoara carte pâine"]
        egal = ["răsărit make no people", "was cântec Înainte come was day", "find at este", "were for seară"]
        capat = ["the people know.", "țara și pâinea!", "water, water ", "carte și caiet…", "number—", "știință 2026"]
        vs.append(vector([(f"m{i}", t) for i, t in enumerate(prag + egal + capat)]))
        for _ in range(150):
            vs.append(vector([(f"t{i}", text(R)) for i in range(R.randint(1, 30))]))
        nume = "limba.jsonl.z"
    with open(os.path.join(dest, nume), "wb") as f:
        f.write(zlib.compress("".join(json.dumps(v, ensure_ascii=False) + "\n" for v in vs).encode("utf-8"), 9))
    tot = {}
    for v in vs:
        for k, x in json.loads(v["rezumat"]).items():
            if k in ("ro", "en", "altceva", "scurt"):
                tot[k] = tot.get(k, 0) + x
    print(len(vs), "colecții", tot)

main()
