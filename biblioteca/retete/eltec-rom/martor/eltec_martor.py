# Martorul rețetei `eltec-rom` v0 (romanele românești 1840–1920 ale ELTeC-rom). Sesiunea biblioteca, 28 dec 2026.
# Doar Python standard. Folosire: python3 -I eltec_martor.py <dosarul level1> <dosar-iesire>
# EL0: anul morții autorului = ultimul an de 4 cifre după „-” din <author> al <titleStmt> (sursa scrie uneori „l” în loc de
#      „1”: „1819-l872”); intră doar autorii morți până în 1955 (regula celor 70 de ani); fără an → afară („fara_an”).
# EL1: textul = <text> (fără <teiHeader>); <head> și <p> (și <l>, versurile) dau câte un rând; <note>, <pb/>, <milestone/>,
#      <gap/>, <fw> ies; restul etichetelor se scot, textul lor rămâne; entitățile XML de bază se desfac.
# EL2: ş ţ Ş Ţ → ș ț Ș Ț. EL3: spațiile la rând → unul; rândurile goale ies.
import json, os, sys

SED = str.maketrans("şţŞŢ", "șțȘȚ")
AFARA = ("note", "fw")


def an_moarte(autor):
    a = autor.replace("l", "1")
    cifre, ani, i = "0123456789", [], 0
    while i < len(a):
        if a[i] == "-" and a[i + 1:i + 5].isdigit() and len(a[i + 1:i + 5]) == 4:
            ani.append(int(a[i + 1:i + 5]))
        i += 1
    return ani[-1] if ani else None


def text_tei(x):
    a = x.find("<text"); x = x[a:] if a >= 0 else ""
    out, buf, i, sari = [], [], 0, 0
    while i < len(x):
        if x[i] == "<":
            j = x.find(">", i)
            tag = x[i + 1:j]
            nume = tag.strip("/").split()[0] if tag.strip("/") else ""
            inchis = tag.startswith("/")
            gol = tag.endswith("/")
            if nume in AFARA and not gol:
                sari += -1 if inchis else 1
            elif nume in ("p", "head", "l") and not sari:
                if buf:
                    out.append("".join(buf)); buf = []
            i = j + 1
            continue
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


def main():
    src, ies = sys.argv[1], sys.argv[2]
    os.makedirs(ies, exist_ok=True)
    n = {"romane": 0, "intra": 0, "cuvinte": 0, "dupa_1955": 0, "cuvinte_dupa_1955": 0, "fara_an": 0, "cuvinte_fara_an": 0}
    with open(os.path.join(ies, "texte.jsonl"), "w", encoding="utf-8", newline="\n") as o:
        for f in sorted(os.listdir(src)):
            if not f.endswith(".xml"):
                continue
            x = open(os.path.join(src, f), encoding="utf-8").read()
            a = x.find("<titleStmt>"); b = x.find("<author", a); c = x.find(">", b); d = x.find("</author>", c)
            autor = x[c + 1:d].strip()
            t = text_tei(x); k = len(t.split()); n["romane"] += 1
            an = an_moarte(autor)
            if an is None:
                n["fara_an"] += 1; n["cuvinte_fara_an"] += k; continue
            if an > 1955:
                n["dupa_1955"] += 1; n["cuvinte_dupa_1955"] += k; continue
            n["intra"] += 1; n["cuvinte"] += k
            o.write(json.dumps({"id": f[:-4], "autor": autor, "an_moarte": an, "cuvinte": k, "text": t}, ensure_ascii=False) + "\n")
    with open(os.path.join(ies, "numaratori.json"), "w", encoding="utf-8", newline="\n") as g:
        g.write(json.dumps(n, ensure_ascii=False) + "\n")
    print(json.dumps(n, ensure_ascii=False))


main()
