"""Vectorii §5 (sita): colecții de texte de probă scrise de program din cuvintele noastre, cu fiecare regulă împinsă la
margine; răspunsul îl dă martorul. Rulare: python3 -I unelte/fa_vectori_sita.py vectori/ [SĂMÂNȚĂ N]
   sau: python3 -I unelte/fa_vectori_sita.py --ud DOSAR_UD DEST   (textele UD, nesalvate în hub)"""
import json, os, random, sys, zlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "martor"))
import sita_martor as S
from curata_martor import e_litera
from dubluri_martor import cuvinte_norm
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fa_vectori.py"), encoding="utf-8").read()
ns = {"__file__": __file__}
exec(src.replace("\nmain()\n", "\n"), ns)
RO, STRAIN = ns["RO"], ns["STRAIN"]
EN = ("the of and to in is that it was for on are with as his they be at one have this from or had by word but what "
      "some we can out other were all there when up use your how said an each she which do their time if will way "
      "about many then them write would like so these her long make thing see him two has look more day could go come").split()
# Propoziții scrise de mână de e25-note pentru probă (nicio sursă; nu sunt date de antrenare și nici examen).
PROP_RO = """Dimineața am plecat devreme spre gară, fiindcă trenul spre Iași pleca la șapte.
Bunica ne-a pus în traistă pâine caldă, brânză și câteva mere din grădină.
Pe drum am văzut o căruță încărcată cu lemne, trasă de doi cai obosiți.
Învățătoarea le-a cerut elevilor să scrie o compunere despre iarnă.
Copiii au alergat pe câmp până când s-a lăsat seara peste sat.
În piața orașului se vindeau castraveți murați, ceapă și ardei iuți.
Profesorul a explicat de ce apa fierbe mai repede la munte decât la mare.
Am citit cartea într-o singură noapte, deși avea aproape trei sute de pagini.
Vecinul nostru repară biciclete și știe pe de rost fiecare șurub al lor.
Ploaia a ținut toată ziua, așa că am rămas în casă și am jucat șah.
Primăria a anunțat că strada principală va fi închisă pentru lucrări.
Muzeul din Brașov are o sală întreagă cu unelte vechi de țesut.
Fratele meu a învățat să înoate abia la doisprezece ani, dar acum înoată bine.
Seara, la gura sobei, bunicul ne spunea povești despre vremurile de demult.
Dacă amesteci făina cu apă și puțină sare, obții un aluat simplu.
Magazinul de la colț se deschide la opt și se închide la nouă seara.
Râul a crescut după ploile din primăvară și a acoperit podul de lemn.
Pisica doarme pe pervaz, la soare, și nu se sinchisește de nimeni.
Am trimis scrisoarea prin poștă, cu o timbru frumos cu flori de câmp.
Orașul Timișoara are multe clădiri vechi, cu ferestre înalte și balcoane.
Medicul i-a spus să se odihnească trei zile și să bea multe lichide.
La școală s-a organizat un concurs de matematică pentru clasele mici.
Toamna, pădurea se umple de frunze galbene, roșii și maronii.
Am găsit în pod un caiet cu rețete scrise de mână de străbunica.
Echipa satului a câștigat meciul în ultimul minut, cu un gol de cap.
Trenul a întârziat o oră din cauza zăpezii căzute peste noapte.
Ea a pictat un tablou cu marea, valurile și un far alb în depărtare.
Fiecare elev a primit câte un caiet nou și un creion ascuțit.""".split("\n")
PROP_EN = """We left early in the morning because the train was due at seven.
The old man fixed the fence and then sat down to rest in the shade.
She wrote a long letter to her sister who lived across the sea.
The children played in the field until it was too dark to see the ball.
He could not find his keys, so he waited for his wife to come home.
The museum has a large room full of old tools and farm machines.
It rained all day, and the river rose higher than anyone had seen.
They opened a small shop that sells bread, cheese and fresh apples.""".split("\n")
FARA = str.maketrans("ăâîșțşţĂÂÎȘȚŞŢ", "aaistscAAISTST")
SEMNE = [" ", " ", " ", " ", ", ", ". ", "\n", "; ", ": ", " - ", "! ", "? ", "\t", "\u00a0", "\r\n"]
MARC = ["[[", "]]", "{{", "}}", "{|", "|}", "''", "'''", "<ref>", "</ref>", "<br/>", "&nbsp;", "&#123;", "&#x1F;",
        "&amp;", "https://ro.example.org/x", "www.exemplu.ro", "\n| a || b\n", "\n|-\n", "\n! antet\n", "\n  {| class\n",
        "<", ">", "&", "&;", "&#;", "&abcdefghi;", "<1>", "</", "a<b", "x&y;", "ahttp://x", "'", "|", "!"]

def cuvinte(R, n, strain=0.0, en=0.0):
    out = []
    for _ in range(n):
        x = R.random()
        if x < en:
            out.append(R.choice(EN))
        elif x < en + strain:
            out.append(R.choice(STRAIN[R.choice(list(STRAIN))]))
        else:
            out.append(R.choice(RO).lower() if R.random() < 0.8 else R.choice(RO))
    return out

def proza(R, n, en=0.0):
    """Cel puțin n cuvinte din propozițiile noastre, în paragrafe."""
    out, m = [], 0
    while m < n:
        p = R.choice(PROP_EN if R.random() < en else PROP_RO)
        out.append(p); m += len(p.split())
    par = []
    while out:
        k = R.randint(1, 4)
        par.append(" ".join(out[:k])); out = out[k:]
    return "\n".join(par)

def text(R, n, **k):
    if R.random() < 0.7 and not k.get("strain"):
        return proza(R, n, en=k.get("en", 0.0))
    ws = cuvinte(R, n, **k)
    o = []
    for w in ws:
        o.append(w)
        o.append(R.choice(SEMNE))
    t = "".join(o).rstrip()
    return t + R.choice([".", ".", "!", "", ":", " ;", "”", ")", "»", "…", "\n"])

def cu_marcaj(R, t, p):
    ws = t.split(" ")
    for i in range(len(ws)):
        if R.random() < p:
            m = R.choice(MARC)
            ws[i] = R.choice([m + ws[i], ws[i] + m, m])
    return " ".join(ws)

def sensuri(R, nlinii, lung):
    t = R.choice(RO).capitalize()
    r = [R.choice([f"{t} se poate referi la:", f"{t} se mai poate referi la", f"{t} (dezambiguizare)",
                   f"{t} se pot referi la:", f"{t} SE POATE REFERI LA:", f"{t} se poate  referi, la", f"{t} referi la"])]
    for _ in range(nlinii):
        r.append(R.choice(["* ", "- ", "", "# "]) + " ".join(cuvinte(R, R.choice([lung, lung, 3, 16, 15]))))
    return "\n".join(r)

def lista(R, n_corp, n_lista):
    corp = [" ".join(cuvinte(R, R.randint(16, 40))) + "." for _ in range(n_corp)]
    li = [R.choice(["* ", "- ", "• ", "– ", "# ", "1. ", "12) ", "3", ""]) + " ".join(cuvinte(R, R.choice([2, 4, 5, 9])))
          for _ in range(n_lista)]
    return "\n".join(corp + li)

def langa_prag(R, f, tinta, peste):
    """Caută un text pentru care valoarea f(t) e cât mai aproape de țintă (sub sau peste)."""
    best = None
    for _ in range(60):
        t = f(R)
        v = f.val(t)
        if (v >= tinta) == peste:
            d = abs(v - tinta)
            if best is None or d < best[0]:
                best = (d, t)
    return best[1] if best else f(R)

def doc(R):
    x = R.random()
    if x < 0.05:
        return R.choice(["", "  ", "...", "\n\n", "12 34", "— —"])
    if x < 0.12:
        return text(R, R.choice([1, 10, 23, 24, 25, 26, 30]))
    if x < 0.30:
        return cu_marcaj(R, text(R, R.randint(25, 150)), R.choice([0.01, 0.05, 0.1, 0.2, 0.3, 0.5]))
    if x < 0.42:
        return text(R, R.randint(25, 200), strain=R.choice([0, 0, 0.1, 0.3]), en=R.choice([0, 0, 0.2, 0.4, 0.5, 0.6, 0.9]))
    if x < 0.52:
        return sensuri(R, R.randint(1, 12), R.choice([3, 8, 14, 15, 16, 20]))
    if x < 0.62:
        return lista(R, R.randint(1, 8), R.randint(0, 9))
    if x < 0.72:
        t = proza(R, R.randint(60, 300))
        return t.translate(FARA) if R.random() < 0.7 else t
    if x < 0.80:
        ws = cuvinte(R, R.randint(25, 120))
        for _ in range(R.randint(0, 6)):
            ws.insert(R.randrange(len(ws)), R.choice(["( )", "()", "(, )", "( - )", ",", " ,", "x  y", ", ,", ",,", ":", " ."]))
        return " ".join(ws)
    if x < 0.90:
        ws = cuvinte(R, R.randint(25, 60))
        return " ".join(ws) + R.choice(["", ".", " .", ",", ":", "\u00a0", " \t", "’", "a", "7", "\n\n  ", "\n" + " ".join(cuvinte(R, R.choice([7, 8])))])
    return proza(R, R.randint(25, 120))

def vector(R, col, raft):
    asc = R.random() < 0.5
    intrare = "".join(json.dumps({"id": a, "text": b}, ensure_ascii=asc) + R.choice(["\n", "\n", "\r\n"]) for a, b in col)
    citit = [(o["id"], o["text"]) for o in (json.loads(l) for l in intrare.split("\n") if l.strip(" \t\r"))]
    rap, rez = S.sita(citit, raft)
    return {"intrare": intrare, "raft": raft, "raport": rap, "rezumat": rez}

def tinte(R):
    """Texte construite exact la pragurile regulilor."""
    out = []
    # MARCAJ la 99 / 100 / 101 ‰: adăugăm „[[” până trece pragul
    for _ in range(6):
        ws = cuvinte(R, R.randint(30, 120))
        t = " ".join(ws) + "."
        prev = t
        while True:
            m, s = S.marcaj(t)
            if m * 1000 // s >= S.PRAG_MARCAJ_MII:
                break
            prev = t
            t = t + R.choice([" [[", " ''", " &nbsp;"])
        out += [prev, t]
    # LACUNE: 2 / 3 urme, raportul la 5 ‰
    for n in (25, 200, 599, 600, 601, 1000):
        for k in (2, 3, 4, 5):
            ws = cuvinte(R, n)
            for _ in range(k):
                ws.insert(R.randrange(len(ws)), "()")
            out.append(" ".join(ws) + ".")
    # FARA_DIACRITICE: 300 de litere, diacriticele la 2 ‰
    for _ in range(6):
        ws = [w.translate(FARA) for w in cuvinte(R, R.randint(60, 300))]
        t = " ".join(ws)
        nl = sum(1 for c in t if e_litera(c))
        need = (S.DIA_PRAG_MII * nl) // 1000
        for extra in (need - 1, need, need + 1):
            if extra >= 0:
                out.append(t + " " + "ă" * extra + ".")
    # etichete de 200 / 201 de semne (de la „<” la „>”)
    for L_ in (199, 200, 201, 202):
        baza = proza(R, 40)
        out.append(baza + " <a" + "x" * (L_ - 2) + ">" + " <a" + "y" * (L_ - 2) + "> " + "<b" + "z" * (L_ - 2) + ">")
    # exact 299 / 300 / 301 de litere fără diacritice; exact 2 ‰ (500 de litere, una cu diacritic)
    def litere_exact(nl, dia=0):
        t = proza(R, 200).translate(FARA)
        o, k = [], 0
        for c in t:
            if e_litera(c):
                if k == nl - dia:
                    break
                k += 1
            o.append(c)
        return "".join(o).rstrip() + " " + "ă" * dia + "."
    for nl in (299, 300, 301):
        out += [litere_exact(nl), litere_exact(nl)]
    for nl, dia in ((500, 1), (1000, 2), (1000, 1), (999, 2), (1001, 2)):
        out += [litere_exact(nl, dia), litere_exact(nl, dia)]
    # SENSURI: 599 / 600 de cuvinte; 60 % rânduri scurte
    for n in (598, 599, 600):
        r = ["Mere se poate referi la:"] + ["* " + " ".join(cuvinte(R, 3)) for _ in range(5)]
        rest = n - len(cuvinte_norm("\n".join(r)))
        r.append(" ".join(cuvinte(R, rest)))
        out.append("\n".join(r))
    for lungi, scurte in ((2, 3), (4, 6), (4, 5), (2, 2), (6, 9)):
        r = ["Mere se poate referi la:"] + ["* " + " ".join(cuvinte(R, 3)) for _ in range(scurte)] + \
            [" ".join(cuvinte(R, 16)) for _ in range(lungi)]
        R.shuffle(r[1:])
        out.append("\n".join(r))
    return out

def main():
    if sys.argv[1] == "--ud":
        ud, dest = sys.argv[2], sys.argv[3]
        src2 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "proba_sita.py"), encoding="utf-8").read()
        ns2 = {"__file__": os.path.join(os.path.dirname(os.path.abspath(__file__)), "proba_sita.py")}
        exec(src2.replace("\nmain()\n", "\n"), ns2)
        R = random.Random(1)
        vs = []
        for k in ("rrt", "nonstd", "en", "fr", "es", "pt"):
            for imp in ("dev", "test"):
                ds = ns2["documente"](ud, k, imp, R)
                for i in range(0, len(ds), 50):
                    col = [(f"{k}{i + j}", t) for j, t in enumerate(ds[i:i + 50])]
                    vs.append(vector(R, col, "ro"))
                    vs.append(vector(R, col, "en"))
        with open(os.path.join(dest, "sita_ud.jsonl.z"), "wb") as f:
            f.write(zlib.compress("".join(json.dumps(v, ensure_ascii=False) + "\n" for v in vs).encode("utf-8"), 9))
        print(len(vs), "colecții UD")
        return
    dest = sys.argv[1]
    sam, n = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (5151, 200)
    R = random.Random(sam)
    vs = [vector(R, [], "ro"), vector(R, [("a", "")], "ro")]
    t = tinte(R)
    for i in range(0, len(t), 10):
        vs.append(vector(R, [(f"t{i + j}", x) for j, x in enumerate(t[i:i + 10])], "ro"))
    for _ in range(n):
        col = [(R.choice(["t", "doc_", "ro/wiki/", "\"g\"", "ă\\b", "\U0001F600"]) + str(i), doc(R))
               for i in range(R.randint(1, 14))]
        vs.append(vector(R, col, R.choice(["ro", "ro", "ro", "en"])))
    nume = "sita.jsonl.z" if len(sys.argv) <= 3 else "sita_nesalvate.jsonl.z"
    with open(os.path.join(dest, nume), "wb") as f:
        f.write(zlib.compress("".join(json.dumps(v, ensure_ascii=False) + "\n" for v in vs).encode("utf-8"), 9))
    tot = {}
    for v in vs:
        r = json.loads(v["rezumat"])
        for k in ("trece", "semn", "deoparte"):
            tot[k] = tot.get(k, 0) + r[k]
        for k, x in r["reguli"].items():
            tot[k] = tot.get(k, 0) + x
    print(len(vs), "colecții;", tot)

main()
