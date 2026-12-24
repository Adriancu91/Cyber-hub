"""Vectorii crate-ului `curatare` (partea 1): texte de probă scrise de noi, stricate cu codecurile adevărate ale lui
Python; răspunsurile le dă martorul (`martor/curata_martor.py`). Rulare: python3 -I unelte/fa_vectori.py vectori/   (proba nesalvată: ... DOSAR SĂMÂNȚĂ N)
Scrie: vectori/diacritice.jsonl.z (zlib), vectori/tabele_cod.json, vectori/restaurare.json (a doua măsură).
Cuvintele sunt scrise de mână de e25-note (nicio sursă); nu sunt date de antrenare și nici examen.
"""
import json, os, random, sys, unicodedata, zlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import curata_martor as m

RO = ("și în că este ăsta țară mâine pâine câmp școală știință Ștefan Țepeș Înainte Ăsta Âș frumoasă grădină "
      "fețele vânt sârmă întâi răsărit ușă gâscă bănuț Mărțișor Iași Brașov Timișoara Constanța Bârlad Piatra "
      "Neamț oțet castraveți pește brânză mămăligă cântec dimineață seară noapte zi lună an căruță plăcintă "
      "învățătoare elevi caiet carte aș deș să își îți ți ș ț ă Â Î ÎNCEPUT ȘTIRI ȚARA ĂȘTIA").split()
STRAIN = {
    "tr": "şey baş kış dağ çağ ışık İstanbul ğ ı şeker çalış".split(),
    "pt": "não mãe irmã põe maçã ação São Conceição".split(),
    "is": "þú það ðe fjörður Þór bær".split(),
    "fr": "été garçon où français Noël crème".split(),
    "de": "Straße über Mädchen schön Öl".split(),
    "el": "αλφα λόγος Ελλάδα".split(),
    "ru": "дом мир Москва".split(),
    "alt": "nº 1º 2ª Nº ª º".split(),
    "vi": "Việt Nguyễn ạ ỡ".split(),
}
SEMNE = list(" , . ; : ! ? „ ” “ ’ ‘ « » – — … ( ) \" \\ / - 1 2 3 2026 € © ° ·") + ["\n", "\t", "  ", "\r\n", "\x00"]

def text_curat(R, strain=0.0, n=None):
    n = n or R.randint(1, 30)
    out = []
    for _ in range(n):
        x = R.random()
        if x < strain:
            out.append(R.choice(STRAIN[R.choice(list(STRAIN))]))
        elif x < 0.75:
            w = R.choice(RO)
            if R.random() < 0.1: w = w.upper()
            out.append(w)
        else:
            out.append(R.choice(SEMNE))
        out.append(R.choice([" ", " ", " ", "", "\n"]))
    return "".join(out)

ERR = "replace"   # la a doua măsură: "strict" (textele care nu se pot scrie în codare nu se numără)

def strica(R, t, fel):
    if fel == "cp1252":
        return t.encode("utf-8").decode("cp1252", errors=R.choice(["replace", "ignore"]))
    if fel == "cp1252_c1":   # ce face o citire cp1252 care lasă octeții nedefiniți ca semne C1
        return "".join(bytes([b]).decode("cp1252", errors="ignore") or chr(b) for b in t.encode("utf-8"))
    if fel == "latin1":
        return t.encode("utf-8").decode("latin-1")
    if fel == "dublu":
        x = t.encode("utf-8").decode("latin-1")
        return x.encode("utf-8").decode(R.choice(["latin-1", "cp1252"]), errors="replace")
    if fel == "triplu":
        x = t
        for _ in range(3):
            x = x.encode("utf-8").decode("latin-1")
        return x
    if fel == "sedila":
        return t.translate(str.maketrans("șțȘȚ", "şţŞŢ"))
    if fel == "tilda":
        return t.translate(str.maketrans("ăĂ", "ãÃ"))
    if fel == "nfd":
        return unicodedata.normalize("NFD", t)
    if fel == "nfd_virgula":   # s + virgulă dedesubt despărțită, restul neatins
        return t.replace("ș", "s\u0326").replace("ț", "t\u0326")
    if fel == "cp1250_latin1":
        x = t.translate(str.maketrans("șțȘȚ", "şţŞŢ"))
        return x.encode("cp1250", errors=ERR).decode("latin-1")
    if fel == "latin2_latin1":
        x = t.translate(str.maketrans("șțȘȚ", "şţŞŢ"))
        return x.encode("iso8859-2", errors=ERR).decode("latin-1")
    if fel == "bom":
        return "\ufeff" + t
    if fel == "fffd":
        k = R.randrange(len(t) + 1)
        return t[:k] + "\ufffd" + t[k:]
    if fel == "c1":
        k = R.randrange(len(t) + 1)
        return t[:k] + chr(R.randrange(0x80, 0xA0)) + t[k:]
    if fel == "bucati":   # o parte stricată, restul nu
        k = R.randrange(len(t) + 1)
        return t[:k] + strica(R, t[k:], R.choice(["cp1252", "latin1", "sedila", "tilda"]))
    if fel == "zgomot":   # semne alese la întâmplare din zona latin1 / cp1252
        al = [chr(c) for c in range(0x80, 0x250)] + list("€‚ƒ„…†‡ˆ‰Š‹ŒŽ‘’“”•–—˜™š›œžŸ")
        return "".join(R.choice(al) if R.random() < 0.3 else c for c in t)
    return t

FELURI = ["nimic", "cp1252", "cp1252_c1", "latin1", "dublu", "triplu", "sedila", "tilda", "nfd", "nfd_virgula",
          "cp1250_latin1", "latin2_latin1", "bom", "fffd", "c1", "bucati", "zgomot"]

def patru(t):
    for _ in range(4):
        t = t.encode("utf-8").decode("latin-1")
    return t

def vector(t, fara="forma"):
    o, pasi = m.curata(t, fara)
    j = m.jurnal(pasi)
    assert m.intoarce(o, j) == t
    return {"intrare": t, "fara": fara, "text": o, "jurnal": j, "ambigue": m.ambigue(pasi), "rezumat": m.rezumat(t, o, pasi)}

# ---- §2: texte cu pagini, antete, cuvinte rupte, spații ----
COMPUSE = ["nord-vest", "într-un", "s-a", "dintr-o", "printr-un", "l-am", "mi-a", "c-ar", "social-democrat", "Baden-Württemberg",
           "Cluj-Napoca", "bună-dimineața", "n-am", "v-ați"]
ANTETE = ["Titlul cărții", "CAPITOLUL I", "Istoria satului", "Revista de probă 2026"]
NUMERE = ["{n}", "- {n} -", "Pagina {n}", "pag. {n} din 12", "{n}/12"]

def corp(R, nrand):
    rs = []
    for _ in range(nrand):
        ws = []
        for _ in range(R.randint(0, 12)):
            x = R.random()
            if x < 0.08:
                ws.append(R.choice(COMPUSE))
            elif x < 0.12:
                ws.append(R.choice(["cuvântul.Altul", "da,Ion", "sfârșit!Început", "a.B", "U.S.A", "3.5", "etc.Ion", "e:Ana"]))
            elif x < 0.16:
                ws.append(R.choice(["\u00a0", "\u2009", "\u200b", "\u00ad", "\u202f", "\x00", "\x07", "\x1b", "\u2060",
                                    "\ufeff", "\u3000"]))
            else:
                ws.append(R.choice(RO))
        sep = R.choice([" ", " ", " ", "  ", "   ", "\t"])
        lin = sep.join(ws)
        if R.random() < 0.15:
            lin = R.choice(["  ", "\t", "    "]) + lin
        if R.random() < 0.2:
            lin += R.choice([" ", "  ", "\t", " \t "])
        rs.append(lin)
    # cuvinte rupte la capăt de rând
    out = []
    for k, lin in enumerate(rs):
        if k + 1 < len(rs) and R.random() < 0.35:
            w = R.choice(RO + COMPUSE)
            if "-" in w and R.random() < 0.6:
                a, b = w.split("-", 1)
                h = "-"
            elif len(w) >= 2:
                c = R.randint(1, len(w) - 1)
                a, b = w[:c], w[c:]
                h = R.choice(["-", "-", "-", "\u00ad", "\u2010"])
            else:
                out.append(lin); continue
            lin = lin + " " + a + h + R.choice(["", "", " ", "\t"])
            rs[k + 1] = R.choice(["", "", " "]) + b + " " + rs[k + 1]
            if R.random() < 0.3:      # dovada: cuvântul întreg mai apare o dată
                rs[k + 1] += " " + w.replace("-", R.choice(["", "-"]))
        out.append(lin)
    return out

def text_forma(R):
    npag = R.choice([0, 1, 2, 3, 4, 5, 6, 8, 10])
    antet, antet2 = R.sample(ANTETE, 2)
    alterneaza = R.random() < 0.3          # pe paginile pare alt antet (37–50 % din pagini fiecare)
    num = R.choice(NUMERE)
    num_sus = R.random() < 0.25            # numărul paginii deasupra antetului (trebuie două runde)
    p_antet = R.choice([0.85, 0.85, 0.4])  # uneori antetul e doar pe o parte din pagini
    pag = []
    for q in range(max(npag, 1)):
        rs = corp(R, R.randint(0, 8))
        a = antet2 if (alterneaza and q % 2) else antet
        if npag and R.random() < p_antet:
            rs = [R.choice(["", " ", "  "]) + a + R.choice(["", " "])] + R.choice([[], [""]]) + rs
        if npag and num_sus:
            rs = [num.format(n=q + 1)] + rs
        elif npag and R.random() < 0.8:
            rs = rs + R.choice([[], [""], ["", ""]]) + [num.format(n=q + 1)]
        if R.random() < 0.3:
            rs = R.choice([[""], ["", ""], ["", "", ""]]) + rs
        if R.random() < 0.3:
            k = R.randrange(len(rs) + 1)
            rs = rs[:k] + [""] * R.randint(1, 4) + rs[k:]
        pag.append("\n".join(rs))
    t = "\f".join(pag)
    x = R.random()
    if x < 0.2:
        t = t.replace("\n", "\r\n")
    elif x < 0.25:
        t = t.replace("\n", R.choice(["\r", "\u2028", "\u2029"]))
    if R.random() < 0.4:
        t += R.choice(["\n", "\n\n", "\n\n\n", "\f", "\r\n\r\n"])
    return t

def main():
    dest = sys.argv[1]
    if len(sys.argv) > 3:      # proba nesalvată: python3 -I unelte/fa_vectori.py DOSAR SĂMÂNȚĂ N
        R = random.Random(int(sys.argv[2]))
        vs = []
        for i in range(int(sys.argv[3])):
            t = text_curat(R, strain=R.choice([0.0, 0.0, 0.1, 0.3, 0.8]))
            vs.append(vector(strica(R, t, FELURI[i % len(FELURI)])))
        for i in range(int(sys.argv[3])):
            t = text_forma(R)
            if R.random() < 0.3:
                t = strica(R, t, R.choice(["cp1252", "sedila", "tilda", "nfd", "latin1"]))
            vs.append(vector(t, R.choice(["", "", "diacritice"])))
        with open(os.path.join(dest, "diacritice.jsonl.z"), "wb") as f:
            f.write(zlib.compress("".join(json.dumps(v, ensure_ascii=False) + "\n" for v in vs).encode("utf-8"), 9))
        print(len(vs), "vectori nesalvați")
        return
    R = random.Random(7171)
    vs = []
    # cazuri scrise de mână (marginile)
    for t in ["", "\ufeff", "\ufeff\ufeff", "Ã", "Ã©", "â€", "â€\ufffd", "\n\nÈ™", "ºi", "aº", "nº", "þ", "Ãla", "mãe",
              "ţ", "ş", "şi ă", "şi ğ", "s\u0327i ă", "a\u0306", "\u0326", "\x81", "\x80", "Â\x80", "Ã\xa0", "ð ºi",
              "ÅŸi Äƒ", "ðŸ˜€", "\xf0\x9f\x98", "Ã¢â‚¬Å¾", "\"\\\x01\x1f\x7f", "a\nb\rc\td", "Ǝ ºa", "º" * 3,
              "à€€ È™ Äƒ", "í\xa0€ Äƒ", "ô\x90\x80\x80 Äƒ", "ÄƒÈ™ \u2028\x85 ă"] + [patru(x) for x in ("ăș â€", "Și ț", "”ăș")] + [patru("ș") + " â€ x Ã"] + [
              "Á¿ Äƒ", "À€ Äƒ", "ÃªTIA Ãsta", "Ãª Ã©", "ÃˆÂ©", "ºi Äƒ", "aºa È™", "Ạş ă", "ăş Ỡ", "donâ€™t", "Ωş ă", "Жţ", "ӯş ă", "Ԯţ"]:
        vs.append(vector(t))
    for i in range(560):
        fel = FELURI[i % len(FELURI)]
        t = text_curat(R, strain=R.choice([0.0, 0.0, 0.1, 0.3, 0.8]))
        vs.append(vector(strica(R, t, fel)))
    with open(os.path.join(dest, "diacritice.jsonl.z"), "wb") as f:
        f.write(zlib.compress("".join(json.dumps(v, ensure_ascii=False) + "\n" for v in vs).encode("utf-8"), 9))
    # §2: forma (cu și fără §1)
    R3 = random.Random(7474)
    vf = []
    for t in ["", "\n", "\n\n\n", "\f", "\f\f\f", "a\fb\fc", "A\fA\fA", "A\nx\fA\ny\fA\nz", "1\na\f2\nb\f3\nc",
              "cuvân-\ntul", "cuvân-\nTul", "cuvân- \n  tul cuvântul", "s-\na", "nord-\nvest nord-vest", "a\u00ad\nb", "a\u00adb",
              "x-\n", "-\nab", "ab-\n-cd", "e.Ana", "ab.Cd", "aB.Cd", "a  b", "  a", "a  \n", "\ta  b\t", "a\r\rb", "a\r\n\r\nb",
              "\x00\x01\x1f", "a\n\n\n\n\fb", "a\f\n\nb", "  \n  \n\n\nb"]:
        for fara in ("", "diacritice"):
            vf.append(vector(t, fara))
    for i in range(400):
        t = text_forma(R3)
        if R3.random() < 0.3:
            t = strica(R3, t, R3.choice(["cp1252", "sedila", "tilda", "nfd", "latin1"]))
        vf.append(vector(t, R3.choice(["", "", "diacritice"])))
    with open(os.path.join(dest, "forma.jsonl.z"), "wb") as f:
        f.write(zlib.compress("".join(json.dumps(v, ensure_ascii=False) + "\n" for v in vf).encode("utf-8"), 9))
    print(len(vf), "vectori pentru forma")
    # tabelele de codare: semnul fiecărui octet 0x80–0xFF (null = nu se poate citi)
    tab = {}
    for nume, cod in (("cp1250", "cp1250"), ("latin2", "iso8859-2"), ("latin1", "latin-1")):
        r = []
        for b in range(0x80, 0x100):
            try:
                r.append(bytes([b]).decode(cod))
            except UnicodeDecodeError:
                r.append("\x00")      # nedefinit (niciun octet de la 0x80 nu dă U+0000)
        tab[nume] = "".join(r)
    js = "".join(chr(c) for c in range(0x30)) + "\"\\/\x7f\x85\u2028ăș\U0001F600"
    tab["json_in"] = js
    tab["json_out"] = json.dumps(js, ensure_ascii=False)
    with open(os.path.join(dest, "tabele_cod.json"), "w", encoding="utf-8") as f:
        json.dump(tab, f, ensure_ascii=False)
    # a doua măsură: texte românești curate, un singur fel de stricare, câte ies înapoi exact
    global ERR
    ERR = "strict"
    R2 = random.Random(7272)
    rest = {}
    for fel in ["cp1252", "cp1252_c1", "latin1", "dublu", "sedila", "tilda", "nfd", "cp1250_latin1", "latin2_latin1"]:
        ok = tot = 0
        for _ in range(300):
            t = text_curat(R2, strain=0.0, n=R2.randint(5, 40)).replace("\x00", "")
            try:
                s = strica(random.Random(R2.random()), t, fel)
            except UnicodeEncodeError:
                continue
            tot += 1
            ok += m.curata(s, "forma")[0] == t
        rest[fel] = [ok, tot]
    with open(os.path.join(dest, "restaurare.json"), "w", encoding="utf-8") as f:
        json.dump(rest, f, ensure_ascii=False, indent=1)
    print(len(vs), "vectori;", "restaurare:", rest)

main()
