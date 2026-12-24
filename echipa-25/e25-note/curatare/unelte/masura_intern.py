"""Măsurătoarea semnului `INTERN` (runda R8, pasul 4): cât de bine îl recunoaște un program din (a) legăturile spre spații
de nume și marcajul de wiki, (b) cuvintele de lucru ale site-ului. Doar măsurătoare și propunere — hotărârea e a bibliotecii.
Rulare:  python3 -I unelte/masura_intern.py vectori/intern_exemple.jsonl      (exemplele inventate; scrie cifrele)
         python3 -I unelte/masura_intern.py --tuf CITITE.jsonl                  (pe TUF: rânduri {"id","text","cod"} cu
         verdictul cititorului; scrie DOAR numere, niciun text)
         python3 -I unelte/masura_intern.py --ud DOSAR_UD                      (texte românești adevărate, niciunul
         `INTERN`: câte ar fi luate drept `INTERN`; UD_Romanian-RRT și -Nonstandard, CC BY-SA 4.0, în afara hub-ului)"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
from dubluri_martor import cuvinte_norm

SPATII = ("Wikipedia", "WP", "Utilizator", "Discuție Utilizator", "Discuţie Utilizator", "Discuție", "Discuţie", "Format",
          "Special", "Categorie", "Fișier", "Fişier", "Imagine", "Portal", "Proiect", "Ajutor", "MediaWiki", "Modul", "User",
          "Talk", "Template", "Category", "File")
RE_SPATIU = re.compile(r"(?<![\w])(" + "|".join(re.escape(s) for s in SPATII) + r"):\S")
RE_MARCAJ = re.compile(r"\[\[|\{\{|~~~~")
# cuvinte de lucru (începutul cuvântului normalizat: litere mici, ș ț cu virgulă); fiecare rădăcină se numără o dată
RADACINI = ("articol", "pagin", "administr", "admin", "șter", "sters", "redirec", "format", "categori", "utilizat",
            "notabil", "surs", "referinț", "referint", "vandal", "bloc", "debloc", "protej", "reveni", "revert", "editor",
            "editar", "modific", "robot", "interwiki", "wikidata", "wiki", "commons", "ciot", "enciclopedic", "neutral",
            "consens", "vot", "arhiv", "semnează", "semneaza", "tild", "cutie", "parametr", "ciorn", "promov", "licenț",
            "licent", "cafenea", "dezambiguiz", "contribuț", "contributi", "ip", "cont", "verificar", "politic")

def masuri(t):
    ws = cuvinte_norm(t)
    rad = set()
    lov = 0
    for w in ws:                      # un cuvânt numără o singură rădăcină: cea mai lungă care se potrivește
        rs = [r for r in RADACINI if w.startswith(r)]
        if rs:
            rad.add(max(rs, key=len))
            lov += 1
    rad = sorted(rad)
    return {"spatii": len(RE_SPATIU.findall(t)), "marcaj": len(RE_MARCAJ.findall(t)), "radacini": rad, "cuvinte": len(ws),
            "lovituri": lov}

REGULI = {
    "a: legături / marcaj": lambda m: m["spatii"] + m["marcaj"] > 0,
    "b1: ≥ 1 cuvânt de lucru": lambda m: len(m["radacini"]) >= 1,
    "b2: ≥ 2 cuvinte de lucru": lambda m: len(m["radacini"]) >= 2,
    "b3: ≥ 3 cuvinte de lucru": lambda m: len(m["radacini"]) >= 3,
    "a sau b2": lambda m: m["spatii"] + m["marcaj"] > 0 or len(m["radacini"]) >= 2,
    "a sau b3": lambda m: m["spatii"] + m["marcaj"] > 0 or len(m["radacini"]) >= 3,
    "c5: ≥ 2 rădăcini și ≥ 5 la suta de cuvinte": lambda m: len(m["radacini"]) >= 2 and m["lovituri"] * 100 >= 5 * m["cuvinte"],
    "c8: ≥ 2 rădăcini și ≥ 8 la suta de cuvinte": lambda m: len(m["radacini"]) >= 2 and m["lovituri"] * 100 >= 8 * m["cuvinte"],
    "a sau c8": lambda m: m["spatii"] + m["marcaj"] > 0 or (len(m["radacini"]) >= 2 and m["lovituri"] * 100 >= 8 * m["cuvinte"]),
}

def main():
    if sys.argv[1] == "--ud":
        import random
        d = os.path.dirname(os.path.abspath(__file__))
        ns = {"__file__": os.path.join(d, "proba_sita.py")}
        exec(open(os.path.join(d, "proba_sita.py"), encoding="utf-8").read().replace("\nmain()\n", "\n"), ns)
        R = random.Random(9393)
        out = {}
        for k in ("rrt", "nonstd"):
            ds = ns["documente"](sys.argv[2], k, "dev", R) + ns["documente"](sys.argv[2], k, "test", R)
            out[k] = {"texte": len(ds), **{nume: sum(1 for t in ds if f(masuri(t))) for nume, f in REGULI.items()}}
        dest = os.path.join(d, "..", "vectori", "intern_ud.json")
        with open(dest, "w", encoding="utf-8") as fo:
            json.dump(out, fo, ensure_ascii=False, indent=1)
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return
    if sys.argv[1] == "--tuf":
        rs = [json.loads(l) for l in open(sys.argv[2], encoding="utf-8") if l.strip()]
        out = {}
        for nume, f in REGULI.items():
            c = {"INTERN_prins": 0, "INTERN_scapat": 0, "altul_luat_drept_INTERN": 0, "altul_lasat": 0}
            for r in rs:
                e = "INTERN" in str(r.get("cod", ""))
                p = f(masuri(r["text"]))
                c[("INTERN_prins" if p else "INTERN_scapat") if e else ("altul_luat_drept_INTERN" if p else "altul_lasat")] += 1
            out[nume] = c
        print(json.dumps({"texte": len(rs), "pe_regula": out}, ensure_ascii=False, indent=1))
        return
    rs = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    out = {"exemple": {f: sum(1 for r in rs if r["fel"] == f) for f in ("intern", "subiect", "capcana")}, "pe_regula": {}}
    for nume, f in REGULI.items():
        c = {fel: sum(1 for r in rs if r["fel"] == fel and f(masuri(r["text"]))) for fel in ("intern", "subiect", "capcana")}
        out["pe_regula"][nume] = {"INTERN_prinse": c["intern"], "subiect_luate_drept_INTERN": c["subiect"],
                                  "capcane_cazute": c["capcana"]}
    dest = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "intern_masura.json")
    with open(dest, "w", encoding="utf-8") as fo:
        json.dump(out, fo, ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))

main()
