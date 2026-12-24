"""A doua măsură pentru §2 (nu e prag): cât de bine prind regulile antetele și cuvintele rupte, pe texte de probă la care
știm răspunsul. Rulare: python3 -I unelte/masura_forma.py vectori/  → vectori/forma_masura.json"""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import curata_martor as m

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori.py"), encoding="utf-8").read()
ns = {"__file__": __file__}
exec(src.replace("\nmain()\n", "\n"), ns)
RO, COMPUSE, ANTETE, NUMERE = ns["RO"], ns["COMPUSE"], ns["ANTETE"], ns["NUMERE"]

def main():
    R = random.Random(7575)
    rup = {"bine": 0, "cratima_pierduta": 0, "cratima_pusa": 0, "nefacut": 0}
    ant = {"antete_puse": 0, "antete_scoase": 0, "randuri_bune_scoase": 0, "randuri_bune": 0}
    for _ in range(300):
        npag = R.choice([3, 4, 6, 8, 12])
        antet = R.choice(ANTETE); num = R.choice(NUMERE)
        pag, asteptat, bune = [], [], []
        for q in range(npag):
            corp = []
            for _ in range(R.randint(2, 8)):
                corp.append(" ".join(R.choice(RO) for _ in range(R.randint(3, 10))))
            bune += corp
            rs = list(corp)
            if R.random() < 0.9:
                rs = [antet] + rs; ant["antete_puse"] += 1
            if R.random() < 0.8:
                rs = rs + [num.format(n=q + 1)]; ant["antete_puse"] += 1
            # un cuvânt rupt pe pagină
            k = R.randrange(len(rs) - 1) if len(rs) > 1 else None
            if k is not None and rs[k] not in (antet,) and rs[k + 1] != num.format(n=q + 1) and rs[k] in corp:
                w = R.choice(RO + COMPUSE)
                if "-" in w:
                    a, b = w.split("-", 1)
                elif len(w) >= 4 and w.islower():   # ca la culegerea textului: cel puțin 2 litere de fiecare parte
                    c = R.randint(2, len(w) - 2); a, b = w[:c], w[c:]
                else:
                    a = b = None
                if a:
                    i = rs.index(rs[k])
                    rs[i] = rs[i] + " " + a + "-"
                    rs[i + 1] = b + " " + rs[i + 1]
                    asteptat.append((a, b, w))
            pag.append("\n".join(rs))
        t = "\f".join(pag) + "\n"
        o, pasi = m.curata(t, "diacritice")
        for p in pasi:
            if p.regula == "forma.antete":
                for poz, ln, _n in p.sch:
                    linie = p.text[poz:poz + ln]
                    if linie.strip() == antet or m_cheie(linie) == m_cheie(num.format(n=1)):
                        ant["antete_scoase"] += 1
                    else:
                        ant["randuri_bune_scoase"] += 1
        ant["randuri_bune"] += len(bune)
        for a, b, w in asteptat:
            if (" " + w + " ") in (" " + o.replace("\n", " ").replace("\f", " ") + " "):
                rup["bine"] += 1
            elif "-" in w and (" " + w.replace("-", "") + " ") in (" " + o.replace("\n", " ").replace("\f", " ") + " "):
                rup["cratima_pierduta"] += 1
            elif "-" not in w and (" " + a + "-" + b + " ") in (" " + o.replace("\n", " ").replace("\f", " ") + " "):
                rup["cratima_pusa"] += 1
            else:
                rup["nefacut"] += 1
    r = {"cuvinte_rupte": rup, "antete": ant}
    with open(os.path.join(sys.argv[1], "forma_masura.json"), "w", encoding="utf-8") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    print(r)

def m_cheie(s):
    import forma_martor
    return forma_martor.cheie(s)

main()
