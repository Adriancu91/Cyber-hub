"""Măsura §3b (nu e prag): (1) cât pierde plafonul listelor de căutare (64) față de căutarea fără plafon; (2) pe o colecție
ca la bibliotecă — fire de discuție cu un subsol comun tuturor, perechi întrebare–răspuns tăiate din fire literă cu literă,
articole și „știri preluate” lipite într-o pagină mai mare, texte fără legătură — câte bucăți sunt găsite, câte mame
sunt cele bune și câte texte fără legătură ar fi scoase. Texte scrise de program din cuvintele noastre.
Rulare: python3 -I unelte/masura_cuprins.py vectori/  → vectori/cuprins_masura.json"""
import json, os, random, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import dubluri_martor as d
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori.py"), encoding="utf-8").read()
ns = {"__file__": __file__}
exec(src.replace("\nmain()\n", "\n"), ns)
RO = ns["RO"]
SUBSOL = "Răspunde Citează Raportează mesajul Mergi sus la începutul paginii Toate orele sunt în fusul orar al Bucureștiului"

def text(R, n):
    return " ".join(R.choice(RO) for _ in range(n))

def colectie(R):
    docs, adev = [], {}          # adev: id -> id-ul mamei așteptate (sau None)
    fire = []
    for i in range(R.randint(30, 80)):
        mes = [text(R, R.randint(20, 200)) for _ in range(R.randint(2, 8))]
        t = "\n".join(m + "\n" + SUBSOL for m in mes)
        fire.append((f"fir{i}", mes))
        docs.append((f"fir{i}", t)); adev[f"fir{i}"] = None
    for j in range(R.randint(30, 120)):              # perechile: întrebarea (primul mesaj) + un răspuns, literă cu literă
        fid, mes = R.choice(fire)
        k = R.randint(1, len(mes) - 1)
        docs.append((f"pereche{j}", mes[0] + "\n" + mes[k])); adev[f"pereche{j}"] = fid
    for a in range(R.randint(10, 40)):               # articole; unele preluate întregi într-o pagină mai mare, după ele
        t = text(R, R.randint(60, 800))
        docs.append((f"art{a}", t)); adev[f"art{a}"] = None
        if R.random() < 0.5:
            pg = "Știri Acasă Sport Vremea " + text(R, R.randint(10, 300)) + " " + t + " Comentarii " + text(R, 30)
            docs.append((f"pagina{a}", pg)); adev[f"pagina{a}"] = None; adev[f"art{a}"] = f"pagina{a}"
    for u in range(R.randint(20, 60)):               # fără legătură, dar cu subsolul comun (ca mesajele scurte)
        docs.append((f"altul{u}", text(R, R.randint(20, 120)) + " " + SUBSOL)); adev[f"altul{u}"] = None
    R.shuffle(docs)
    return docs, adev

def main():
    R = random.Random(8383)
    tot = {"colectii": 0, "texte": 0, "asteptate_cuprinse": 0, "gasite_cu_mama_buna": 0, "gasite_cu_alta_mama": 0,
           "scapate": 0, "scoase_fara_motiv": 0, "decizii_diferite_plafon_64_fata_de_fara": 0,
           "comparatii_cuprins_plafon_64": 0, "comparatii_cuprins_fara_plafon": 0, "secunde_plafon_64": 0.0,
           "secunde_fara_plafon": 0.0}
    for _ in range(12):
        docs, adev = colectie(R)
        t0 = time.time(); rap, rez = d.dubluri(docs); t1 = time.time()
        rap2, rez2 = d.dubluri(docs, plafon=None); t2 = time.time()
        tot["secunde_plafon_64"] += t1 - t0; tot["secunde_fara_plafon"] += t2 - t1
        tot["comparatii_cuprins_plafon_64"] += json.loads(rez)["comparatii_cuprins"]
        tot["comparatii_cuprins_fara_plafon"] += json.loads(rez2)["comparatii_cuprins"]
        if rap != rap2:
            a = set(rap.splitlines()); b = set(rap2.splitlines())
            tot["decizii_diferite_plafon_64_fata_de_fara"] += len(a ^ b)
        gasit = {}
        for r in rap.splitlines():
            o = json.loads(r)
            gasit[o["id"]] = o.get("mama") or o.get("dublura_lui")
        tot["colectii"] += 1; tot["texte"] += len(docs)
        def radacina(x):            # urmăm lanțul (pereche → pereche identică → fir) până la un text păstrat
            vazut = 0
            while x in gasit and vazut < 100:
                x = gasit[x]; vazut += 1
            return x
        # o pereche cu mama „fir”: bună dacă mama e firul ei (sau o dublură a lui — nu apar aici)
        for i, m in adev.items():
            if m is not None:
                tot["asteptate_cuprinse"] += 1
                if i not in gasit:
                    tot["scapate"] += 1
                elif radacina(i) == radacina(m):
                    tot["gasite_cu_mama_buna"] += 1
                else:
                    tot["gasite_cu_alta_mama"] += 1
            elif i in gasit:
                tot["scoase_fara_motiv"] += 1
    tot["secunde_plafon_64"] = round(tot["secunde_plafon_64"], 2)
    tot["secunde_fara_plafon"] = round(tot["secunde_fara_plafon"], 2)
    with open(os.path.join(sys.argv[1], "cuprins_masura.json"), "w", encoding="utf-8") as f:
        json.dump(tot, f, ensure_ascii=False, indent=1)
    print(tot)

main()
