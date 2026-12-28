# Martorul rețetei `eltec-rom` v1 (EL5 în varianta v2): EL0–EL3 (ca în v0, din eltec_martor.py) + EL0b, EL4, EL5 (RETETA.md, „v1”).
# Sesiunea biblioteca, 28 dec 2026. Doar Python standard. Folosire:
#   python3 -I eltec_martor_v1.py <dosarul level1> <dosar-iesire>
import json, os, re, sys, collections, hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SED = str.maketrans("şţŞŢ", "șțȘȚ")
AFARA = ("note", "fw")
SCURT_A = set("s n m l c i v ți mi te se ne vă le îl îi o un a nu de ce ca să și dar într dintr printr pân după".split())
SCURT_B = set("i l o a s ți mi ne vă le au am ai aș ați și un ul lea ului lor ne te se să".split())
LIT = "a-zA-ZăâîșțĂÂÎȘȚáéíóúàèìòùĭŭêôûëïüöÁÉÍÓÚ"
RUPT = re.compile(r"(?<![%s-])([%s]+)-([%s]+)(?![%s-])" % (LIT, LIT, LIT, LIT))
CUV = re.compile(r"[%s]+" % LIT)
PRAG_EL5 = 0.040  # v2 (v1 era 0.015: lăsa 7 din 90, vezi RETETA.md)
MAP = str.maketrans({"ĭ": "i", "é": "e", "è": "e", "ê": "e", "ë": "e", "á": "a", "à": "a", "í": "i", "ì": "i", "ï": "i",
                     "ó": "o", "ò": "o", "ô": "o", "ö": "o", "ú": "u", "ù": "u", "û": "u", "ü": "u", "â": "î"})
CONS = set("bcdfghjklmnpqrstvwxzșț")


def comparat(w):
    """EL5 v2: forma de comparat a unui cuvânt (doar pentru numărat; textul nu se schimbă)."""
    w = w.lower()
    if w.endswith("ŭ") and len(w) > 1 and w[-2] in CONS:
        w = w[:-1]
    return w.replace("ŭ", "u").translate(MAP)


def an_moarte(autor):
    a = autor.replace("l", "1")
    ani = [int(a[i + 1:i + 5]) for i in range(len(a)) if a[i] == "-" and a[i + 1:i + 5].isdigit() and len(a[i + 1:i + 5]) == 4]
    return ani[-1] if ani else None


def text_tei(x):
    a = x.find("<text"); x = x[a:] if a >= 0 else ""
    out, buf, i, sari = [], [], 0, 0
    while i < len(x):
        if x[i] == "<":
            j = x.find(">", i); tag = x[i + 1:j]
            nume = tag.strip("/").split()[0] if tag.strip("/") else ""
            if nume in AFARA and not tag.endswith("/"):
                sari += -1 if tag.startswith("/") else 1
            elif nume in ("p", "head", "l") and not sari and buf:
                out.append("".join(buf)); buf = []
            i = j + 1; continue
        if not sari:
            buf.append(x[i])
        i += 1
    if buf:
        out.append("".join(buf))
    rez = []
    for r in out:
        for e, c in (("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&apos;", "'"), ("&amp;", "&")):
            r = r.replace(e, c)
        r = " ".join(r.split()).translate(SED)
        if r:
            rez.append(r)
    return "\n".join(rez)


def antet(x):
    h = x[:x.find("<text")]
    a = h.find("<titleStmt>"); b = h.find("<author", a); c = h.find(">", b); d = h.find("</author>", c)
    autor = h[c + 1:d].strip()
    sd = h[h.find("<sourceDesc"):h.find("</sourceDesc>")]
    b1 = sd[sd.find("<bibl"):sd.find("</bibl>")]
    ani = re.findall(r"<date[^>]*>\s*(\d{4})", b1)
    return autor, (int(ani[0]) if ani else None)


def main():
    src, ies = sys.argv[1], sys.argv[2]
    os.makedirs(ies, exist_ok=True)
    romane = []
    for f in sorted(os.listdir(src)):
        if f.endswith(".xml"):
            x = open(os.path.join(src, f), encoding="utf-8").read()
            autor, editie = antet(x)
            romane.append({"id": f[:-4], "autor": autor, "editie": editie, "text": text_tei(x)})
    # EL0 + EL0b
    for r in romane:
        an = an_moarte(r["autor"]); r["an_moarte"] = an
        anonim = r["autor"].strip() == "Anonymous" or "[pseudo]" in r["autor"]
        if an is not None:
            r["el0"] = "intra" if an <= 1955 else "dupa_1955"
        elif anonim and r["editie"] is not None and r["editie"] <= 1955:
            r["el0"] = "intra_anonim"
        elif anonim:
            r["el0"] = "deoparte_editie_noua"
        else:
            r["el0"] = "afara_nume_fara_an"
    # EL4: numărătorile pe toată colecția (cele 100), apoi lipirea
    forme = collections.Counter(); rupte = collections.Counter()
    for r in romane:
        for w in CUV.findall(r["text"]):
            forme[w.lower()] += 1
        for m in RUPT.finditer(r["text"]):
            rupte[(m.group(1) + "-" + m.group(2)).lower()] += 1

    def lipeste(m):
        a, b = m.group(1), m.group(2)
        if len(a) < 2 or a.lower() in SCURT_A or b.lower() in SCURT_B:
            return m.group(0)
        ab = (a + b).lower()
        if forme[ab] >= 2 and forme[ab] >= 2 * rupte[(a + "-" + b).lower()]:
            lipeste.n += 1
            return a + b
        return m.group(0)

    for r in romane:
        lipeste.n = 0
        r["text"] = RUPT.sub(lipeste, r["text"]); r["lipiri"] = lipeste.n
    # EL5: formele care apar o singură dată în toată colecția (după EL4)
    tot = collections.Counter()
    curat = lambda t: CUV.findall(t.replace("′", "").replace("’", "").replace("'", ""))
    for r in romane:
        for w in curat(r["text"]):
            if len(w) >= 3:
                tot[comparat(w)] += 1
    for r in romane:
        ws = [comparat(w) for w in curat(r["text"]) if len(w) >= 3]
        nec = sum(1 for w in ws if tot[w] == 1)
        r["rata_el5"] = nec / len(ws) if ws else 1.0
        r["cuvinte"] = len(r["text"].split())
    n = collections.Counter(); c = collections.Counter()
    with open(os.path.join(ies, "texte.jsonl"), "w", encoding="utf-8", newline="\n") as o, \
         open(os.path.join(ies, "romane.tsv"), "w", encoding="utf-8", newline="\n") as t:
        t.write("id\tel0\teditie\tan_moarte\tcuvinte\tlipiri\trata_el5_la_mie\tintra\n")
        for r in romane:
            intra = r["el0"] in ("intra", "intra_anonim") and r["rata_el5"] <= PRAG_EL5
            fel = r["el0"] if r["el0"] not in ("intra", "intra_anonim") else ("intra" if intra else "afara_el5")
            n[fel] += 1; c[fel] += r["cuvinte"]
            if r["el0"] == "intra_anonim" and intra:
                n["din_care_anonime"] += 1; c["din_care_anonime"] += r["cuvinte"]
            if r["el0"] in ("intra", "intra_anonim"):
                n["lipiri"] += r["lipiri"]
            t.write("%s\t%s\t%s\t%s\t%d\t%d\t%.1f\t%s\n" % (r["id"], r["el0"], r["editie"], r["an_moarte"], r["cuvinte"], r["lipiri"], r["rata_el5"] * 1000, intra))
            if intra:
                o.write(json.dumps({"id": r["id"], "autor": r["autor"], "an_moarte": r["an_moarte"], "editie": r["editie"], "cuvinte": r["cuvinte"], "text": r["text"]}, ensure_ascii=False) + "\n")
    rez = {"romane": dict(n), "cuvinte": dict(c), "prag_el5": PRAG_EL5}
    with open(os.path.join(ies, "numaratori.json"), "w", encoding="utf-8", newline="\n") as g:
        g.write(json.dumps(rez, ensure_ascii=False, sort_keys=True) + "\n")
    for nume in ("texte.jsonl", "numaratori.json", "romane.tsv"):
        print(nume, hashlib.sha256(open(os.path.join(ies, nume), "rb").read()).hexdigest())
    print(json.dumps(rez, ensure_ascii=False, sort_keys=True))


main()
