# Martorul rețetei `rodracor` v0 (teatrul românesc 1849–1944, RoDraCor). Sesiunea biblioteca, 29 dec 2026. Doar Python standard.
# Folosire: python3 -I dracor_martor.py <dosarul tei> <ani.tsv> <dosar-iesire> [titluri_ferite.txt]
#   ani.tsv = „wikidata<TAB>anul morții<TAB>unde a fost citit” (scris în rețetă, citit în paginile surselor, nu din memorie).
# DR0 alegerea (primul motiv câștigă): WIKISOURCE — sursa digitală e Wikisource (piesa e deja pe raftul literaturii vechi);
#     SURSA_NECLARA — sursa digitală nu e o bibliotecă sau o arhivă publică (Scribd); FARA_AN — niciun autor cu anul morții
#     citit; DUPA_1955 — un autor mort după 1955 (regula celor 70 de ani); DUBLURA_TITLU — titlul (litere mici, fără
#     diacritice) e și pe raftul Wikisource (lista dată, opțională); GOALA — sub 500 de cuvinte în replici;
#     LIPSURI (DR3, după proba 1) — peste 15 % din replici au același vorbitor ca replica dinainte (doar literele etichetei,
#     mari): transcrierea a pierdut replicile celuilalt (proba 1 a găsit asta la Goga și Slavici).
# DR1 textul: titlul piesei pe primul rând; din <body>: <head> și <stage> câte un rând; <sp> = „VORBITORUL: ” + textul
#     lui (<p> și <l> câte un rând; prima linie cu vorbitorul); <note>, <pb/> și <front> (lista personajelor) ies; etichetele
#     dinăuntru se scot, textul lor rămâne; spațiile la rând → unul. DR2: ş ţ Ş Ţ → ș ț Ș Ț. Niciun cuvânt schimbat.
# DR4 (după proba 2): resturile de marcaj „. ” / „· ” la începutul unui rând (după vorbitor, dacă e) se scot; un rând
#     doar „.” sau „·” iese (proba 2 a găsit 4 / 30 cu asemenea resturi, mai ales la Herz).
import hashlib, json, os, sys, unicodedata, xml.etree.ElementTree as ET

T = "{http://www.tei-c.org/ns/1.0}"
SED = str.maketrans("şţŞŢ", "șțȘȚ")


def plat(e, afara=("note", "pb")):
    o = [e.text or ""]
    for c in e:
        if c.tag[len(T):] not in afara:
            o.append(plat(c, afara))
        o.append(c.tail or "")
    return "".join(o)


def curat(s):
    s = " ".join(s.split()).translate(SED)
    while s[:2] in (". ", "· "):
        s = s[2:]
    return "" if s in (".", "·") else s


def norm(t):
    t = unicodedata.normalize("NFD", t.lower().translate(SED))
    return " ".join("".join(c for c in t if not unicodedata.combining(c)).split())


def lipsuri(r):
    w = ["".join(c for c in (s.findtext(T + "speaker") or "").upper() if c.isalpha()) for s in r.iter(T + "sp")]
    return sum(1 for a, b in zip(w, w[1:]) if a == b) / max(1, len(w))


def text_piesa(r, titlu):
    rand = [curat(titlu)]
    body = r.find(T + "text/" + T + "body")

    def mergi(e):
        for c in e:
            n = c.tag[len(T):]
            if n in ("head", "stage"):
                x = curat(plat(c))
                if x: rand.append(x)
            elif n == "sp":
                sp = c.find(T + "speaker")
                cine = curat(plat(sp)) if sp is not None else ""
                bucati = []
                for d in c:
                    m = d.tag[len(T):]
                    if m in ("p", "l", "stage", "lg"):
                        if m == "lg":
                            bucati += [curat(plat(x)) for x in d if x.tag == T + "l"]
                        else:
                            bucati.append(curat(plat(d)))
                bucati = [b for b in bucati if b]
                if bucati:
                    rand.append((cine + ": " if cine else "") + bucati[0]); rand.extend(bucati[1:])
            elif n == "div":
                mergi(c)
    if body is not None: mergi(body)
    return "\n".join(rand)


def main(tei, ani_f, ies, ferit=None):
    ani = {}
    for l in open(ani_f, encoding="utf-8"):
        if l.strip() and not l.startswith("#"):
            q, a, *_ = l.rstrip("\n").split("\t"); ani[q] = int(a)
    titluri = {norm(x) for x in open(ferit, encoding="utf-8").read().split("\n") if x.strip()} if ferit else set()
    rez = {"piese": {}, "cuvinte": {}}
    os.makedirs(ies, exist_ok=True)
    o = open(os.path.join(ies, "texte.jsonl"), "w", encoding="utf-8", newline="\n")
    tab = open(os.path.join(ies, "piese.tsv"), "w", encoding="utf-8", newline="\n")
    for f in sorted(x for x in os.listdir(tei) if x.endswith(".xml")):
        r = ET.parse(os.path.join(tei, f)).getroot()
        ts = r.find(T + "teiHeader/" + T + "fileDesc/" + T + "titleStmt")
        titlu = ts.findtext(T + "title", default="")
        aut = [(a.findtext(T + "persName") or "").strip() for a in ts.findall(T + "author")]
        qs = [a.findtext(T + "idno") or "" for a in ts.findall(T + "author")]
        dig = r.find(T + "teiHeader/" + T + "fileDesc/" + T + "sourceDesc/" + T + "bibl[@type='digitalSource']")
        sursa = " ".join("".join(dig.itertext()).split()) if dig is not None else ""
        text = text_piesa(r, titlu)
        w = len(text.split())
        a_m = [ani.get(q) for q in qs]
        if sursa.startswith("Wikisource"): m = "WIKISOURCE"
        elif "Scribd" in sursa: m = "SURSA_NECLARA"
        elif not a_m or any(x is None for x in a_m): m = "FARA_AN"
        elif max(a_m) > 1955: m = "DUPA_1955"
        elif norm(titlu) in titluri: m = "DUBLURA_TITLU"
        elif w < 500: m = "GOALA"
        elif lipsuri(r) * 100 > 15: m = "LIPSURI"
        else: m = "INTRA"
        rez["piese"][m] = rez["piese"].get(m, 0) + 1; rez["cuvinte"][m] = rez["cuvinte"].get(m, 0) + w
        tab.write("\t".join([f[:-4], m, str(w), "; ".join(aut), sursa[:60]]) + "\n")
        if m == "INTRA":
            o.write(json.dumps({"id": f[:-4], "title": curat(titlu), "autor": "; ".join(aut), "an_moarte": max(a_m),
                                "sursa": sursa, "cuvinte": w, "text": text}, ensure_ascii=False) + "\n")
    o.close(); tab.close()
    with open(os.path.join(ies, "numaratori.json"), "w", encoding="utf-8", newline="\n") as g:
        g.write(json.dumps(rez, ensure_ascii=False, sort_keys=True) + "\n")
    for n in ("texte.jsonl", "numaratori.json", "piese.tsv"):
        print(n, hashlib.sha256(open(os.path.join(ies, n), "rb").read()).hexdigest())
    print(json.dumps(rez, ensure_ascii=False, sort_keys=True))


main(*sys.argv[1:])
