"""§5 (sita): alegerea pragului MARCAJ pe `dev` și proba pe `test`. Textele bune: UD_Romanian-RRT și
UD_Romanian-Nonstandard (CC BY-SA 4.0), propozițiile lipite în texte de 60–800 de cuvinte, câte un document (`newdoc`)
la rând, cu paragrafe de 3–6 propoziții. Stricăciunile le face programul (marcaj pus, tăiere, diacritice scoase, lacune,
pagini de sensuri scrise din cuvintele noastre); limbile străine: UD_English-EWT, UD_French-GSD, UD_Portuguese-Bosque (CC BY-SA 4.0), UD_Spanish-AnCora (CC BY 4.0). Textul
rămâne în afara hub-ului; în hub intră doar cifrele.
„dev” = împărțirea `train` a UD (doar pentru alegerea pragului MARCAJ, care nu ține de limbă; tabelele §4 sunt făcute
tot din `train`, deci `LIMBA` se citește doar pe „test”); „test” = `dev` + `test` ale UD, neatinse până la probă.
Rulare: python3 -I unelte/proba_sita.py DOSAR_UD (dev|test)  → vectori/sita_proba_<împărțire>.json"""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import sita_martor as S
from dubluri_martor import cuvinte_norm
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori.py"), encoding="utf-8").read()
ns = {"__file__": __file__}
exec(src.replace("\nmain()\n", "\n"), ns)
RO = ns["RO"]

UD = {"rrt": "UD_Romanian-RRT/ro_rrt", "nonstd": "UD_Romanian-Nonstandard/ro_nonstandard",
      "en": "UD_English-EWT/en_ewt", "fr": "UD_French-GSD/fr_gsd", "es": "UD_Spanish-AnCora/es_ancora",
      "pt": "UD_Portuguese-Bosque/pt_bosque"}

def documente(ud, cheie, imp, R):
    """Texte de 60–800 de cuvinte, din propoziții la rând (fără să treacă peste granița unui document)."""
    docs, cur = [], []
    def gata():
        if cur:
            docs.append(cur[:])
        cur.clear()
    for fis in (["train"] if imp == "dev" else ["dev", "test"]):
        with open(os.path.join(ud, UD[cheie] + f"-ud-{fis}.conllu"), encoding="utf-8") as f:
            for l in f:
                if l.startswith("# newdoc"):
                    gata()
                elif l.startswith("# text = "):
                    cur.append(l[9:].rstrip("\n"))
        gata()
    out = []
    for d in docs:
        i = 0
        while i < len(d):
            tinta = R.randint(60, 800)
            buc, n = [], 0
            while i < len(d) and n < tinta:
                buc.append(d[i]); n += len(d[i].split()); i += 1
            if n < 60:
                continue
            par, t = [], []
            for p in buc:
                t.append(p)
                if len(t) >= R.randint(3, 6):
                    par.append(" ".join(t)); t = []
            if t:
                par.append(" ".join(t))
            out.append("\n".join(par))
    return out

def pune_marcaj(R, t, f):
    """Pune marcaj până ajunge la ~f din semnele textului."""
    ws = t.split(" ")
    tot = sum(len(w) for w in ws)
    tinta = f * tot / (1 - f) if f < 1 else tot
    pus = 0
    feluri = ["[[{}]]", "{{{{Format|{}}}}}", "<ref>{}</ref>", "''{}''", "{}&nbsp;", "<span class=\"x\">{}</span>"]
    while pus < tinta:
        i = R.randrange(len(ws))
        fel = R.choice(feluri + ["TAB"])
        if fel == "TAB":
            ws[i] = ws[i] + "\n|-\n| " + R.choice(RO) + " || " + R.choice(RO) + "\n"
            pus += 12
        else:
            nou = fel.format(ws[i])
            pus += len(nou) - len(ws[i])
            ws[i] = nou
    return " ".join(ws)

def taie(R, t):
    return t[:R.randint(len(t) // 4, len(t) - 1)]

FARA = str.maketrans("ăâîșțşţĂÂÎȘȚŞŢ", "aaistscAAISTST")

def lacune(R, t):
    ws = t.split(" ")
    for _ in range(max(3, len(ws) // 60)):
        i = R.randrange(len(ws))
        ws[i] = R.choice(["( )", "de  " + R.choice(RO), "()", R.choice(RO) + " ,", "(, )"])
    return " ".join(ws)

def pagina_sensuri(R):
    titlu = R.choice(RO).capitalize()
    rand = [f"{titlu} se poate referi la:" if R.random() < 0.8 else f"{titlu} (dezambiguizare)"]
    for _ in range(R.randint(3, 25)):
        rand.append("* " + " ".join(R.choice(RO) for _ in range(R.randint(2, 12))))
    if R.random() < 0.3:
        rand.append("Vezi și " + R.choice(RO))
    return "\n".join(rand)

def main():
    ud, imp = sys.argv[1], sys.argv[2]
    R = random.Random(9191 if imp == "dev" else 9292)
    bune = {k: documente(ud, k, imp, R) for k in ("rrt", "nonstd")}
    straine = {k: documente(ud, k, imp, R) for k in ("en", "fr", "es", "pt")}
    out = {"impartire": imp, "texte_bune": {}, "stricaciuni": {}}
    # 1. textele bune: câte ar fi puse deoparte / cu semn, pe reguli
    for k, ds in bune.items():
        pe = {}
        ver = {"trece": 0, "semn": 0, "deoparte": 0}
        for t in ds:
            v, r, c = S.judeca(t)
            ver[v] += 1
            for x in r:
                pe[x] = pe.get(x, 0) + 1
        out["texte_bune"][k] = {"texte": len(ds), "cuvinte": sum(len(cuvinte_norm(t)) for t in ds), **ver, "pe_reguli": pe}
    toate_bune = bune["rrt"] + bune["nonstd"]
    # 2. marcajul pus: distribuția marcaj_mii, ca să se aleagă pragul
    for f in (0.02, 0.05, 0.10, 0.20, 0.40):
        vs = []
        for t in R.sample(toate_bune, min(300, len(toate_bune))):
            mar, sem = S.marcaj(pune_marcaj(R, t, f))
            vs.append(mar * 1000 // sem)
        vs.sort()
        out["stricaciuni"][f"marcaj_pus_{int(f * 100)}%"] = {"n": len(vs), "min": vs[0], "p10": vs[len(vs) // 10],
                                                            "mediana": vs[len(vs) // 2], "p90": vs[9 * len(vs) // 10],
                                                            "max": vs[-1],
                                                            "prinse_MARCAJ": sum(1 for x in vs if x >= S.PRAG_MARCAJ_MII)}
    vs = sorted(S.marcaj(t)[0] * 1000 // S.marcaj(t)[1] for t in toate_bune)
    out["stricaciuni"]["marcaj_in_textele_bune"] = {"n": len(vs), "max": vs[-1], "nenule": sum(1 for x in vs if x)}
    def prinse(texte, regula):
        return {"n": len(texte), "prinse": sum(1 for t in texte if regula in S.judeca(t)[1])}
    for k, ds in straine.items():
        out["stricaciuni"][f"limba_{k}"] = prinse(ds, "LIMBA")
    out["stricaciuni"]["sensuri_scrise_de_noi"] = prinse([pagina_sensuri(R) for _ in range(300)], "SENSURI")
    out["stricaciuni"]["taiat_la_intamplare"] = prinse([taie(R, t) for t in R.sample(toate_bune, min(300, len(toate_bune)))], "TAIAT")
    out["stricaciuni"]["diacritice_scoase"] = prinse([t.translate(FARA) for t in R.sample(bune["rrt"], min(300, len(bune["rrt"])))], "FARA_DIACRITICE")
    out["stricaciuni"]["lacune_puse"] = prinse([lacune(R, t) for t in R.sample(toate_bune, min(300, len(toate_bune)))], "LACUNE")
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vectori", f"sita_proba_{imp}.json")
    with open(dest, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))

main()
