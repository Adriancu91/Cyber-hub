"""Martorul lui `unelte/dgt_acquis` 0.2.0 (regulile DA0-DA8, `rafturi/legi.md` §10), doar Python standard.
python3 -I dgt_martor.py data.ro.txt a1.txt IESIRE [--persoane] [--serii l,ce]  ->  aceleasi trei fisiere ca programul."""
import json, os, re, sys

MIN = 100
TIPARE = ["data nașterii", "data nasterii", "locul nașterii", "locul nasterii", "pașaport", "pasaport",
          "privind numirea", "de numire a"]

LEG = set("și de la în a al ale din cu pentru privind sau care este se prin pe sunt nu fi o un".split())
PRAG = 12
MOTIVE = ["SERIE", "CUPRINS", "SCURT", "PERSOANE", "NU_E_PROZA_RO", "DUBLURA", "APROAPE_DUBLURA"]

# spatiile lui Rust (char::is_whitespace, proprietatea Unicode White_Space); str.split() din Python mai ia si U+001C-001F
SP = re.compile("[\u0009-\u000d\u0020\u0085\u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000]+")

def cuv(t):
    return [w for w in SP.split(t) if w]

def titlu(t):
    return " ".join(cuv(t)).lower()

def scoate_titlu(p):
    if len(p) < 2: return False
    a = titlu(p[0])
    for k in range(1, min(len(p), 9)):
        if titlu(" ".join(p[1:1 + k])) == a:
            del p[0]; return True
    return False

INC = ["Prezentul", "Prezenta", "Prezentele", "În", "Statele", "Regulamentul", "Decizia", "Directiva", "Comisia", "Consiliul"]
PRAG_INC = 50
MICI = set("abcdefghijklmnopqrstuvwxyzăâîșțşţ")
MARI = set("ABCDEFGHIJKLMNOPQRSTUVWXYZĂÂÎȘȚŞŢ")

def e_titlu(w):
    return len(w) > 1 and w[0] in MARI and all(c in MICI for c in w[1:])

def inceput(par):
    w = cuv(par)
    return w[0] if w and e_titlu(w[0]) else None

def lipite(p, lista):
    nou, n = [], 0
    for par in p:
        st = 0
        for i in range(3, len(par)):
            if not (par[i] in MARI and par[i - 3] in MICI and par[i - 2] in MICI and par[i - 1] in MICI): continue
            j = i + 1
            while j < len(par) and par[j] in MICI: j += 1
            if j == i + 1 or (j < len(par) and not SP.match(par[j])): continue
            if par[i:j] in lista:
                nou.append(par[st:i]); st = i; n += 1
        nou.append(par[st:])
    p[:] = nou
    return n

CRO = set(("și în pentru privind care este sunt sau prin din ale cu pe unui unei al "
           "articolul adoptat adoptată stimate anexa partea capitolul titlul punctul tabelul nota apendicele domnule").split())
SEMNE = ["por la ", "por el ", "за ", "za ", "for the ", "for det ", "for kongeriget", "für die ", "für den ", "für das ", "για ",
         "pour la ", "pour le ", "per la ", "per il ", "voor de ", "voor het ", "w imieniu", "pela ", "pelo ", "thar ceann",
         "għall-", "nimel", "vārdā", "vardu", "részéről", "puolesta", "vägnar", "hecho en ", "udfærdiget i ", "geschehen zu ",
         "done at ", "fait à ", "fatto a ", "gedaan te ", "feito em ", "som skedde i ", "tehty ", "kelt ", "magħmul ",
         "sporządzono w ", "съставено в ", "έγινε στ", "arna dhéanamh"]
MAXF, FER, MINF = 30, 12, 10

def mic(t):
    # ca in Rust: litera cu litera (fara regula sigmei finale)
    return "".join(c.lower() for c in t).replace("ş", "ș").replace("ţ", "ț")

def fara_ro(par):
    if any(c in "ăâîșțşţĂÂÎȘȚŞŢ" for c in par): return False
    w = cuv(mic(par))
    if any(x in CRO for x in w): return False
    return 0 < len(w) <= MAXF

def formule(p):
    cand = [fara_ro(x) for x in p]
    semn = [c and any(s in mic(x) for s in SEMNE) for x, c in zip(p, cand)]
    iese = [c and sum(semn[max(0, i - FER):i + FER + 1]) >= MINF for i, c in enumerate(cand)]
    np_ = sum(iese); nc = sum(len(cuv(x)) for x, e in zip(p, iese) if e)
    p[:] = [x for x, e in zip(p, iese) if not e]
    return np_, nc

SED = str.maketrans("şţŞŢ", "șțȘȚ")
LUNI = set("ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie".split())

def virgula(p):
    n = sum(par.count(c) for par in p for c in "şţŞŢ")
    p[:] = [par.translate(SED) for par in p]
    return n

def cheie(p):
    q = p[:-2] if len(p) > 4 else p
    out = []
    for par in q:
        w = []
        for t in cuv(par):
            t2 = "".join(c for c in t if not ("0" <= c <= "9"))
            t3 = t2.strip(",.;:()")
            if not t2 or t3 in LUNI: continue
            w.append(t2)
        out.append(" ".join(w))
    return "\n".join(out)

def fnv(t):
    h = 0xcbf29ce484222325
    for b in t.encode("utf-8"):
        h = ((h ^ b) * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h

def serie_an(i):
    p = i.split("-")
    try: an = int(p[1]) if len(p) > 1 else 0
    except ValueError: an = 0
    if an < 0 or an > 4294967295: an = 0
    return p[0], an

def proza(t):
    w = cuv(cauta(t))
    return len(w) > 0 and sum(x in LEG for x in w) * 100 >= PRAG * len(w)

def cauta(t):
    return t.lower().replace("ş", "ș").replace("ţ", "ț")

def main(ro, a1, out, pers, serii):
    os.makedirs(out, exist_ok=True)
    R = open(ro, encoding="utf-8", newline="\n").read().split("\n")
    A = open(a1, encoding="utf-8", newline="\n").read().split("\n")
    # ca BufRead::lines: ultimul "\n" nu face un rand gol in plus
    if R and R[-1] == "": R.pop()
    if A and A[-1] == "": A.pop()
    if len(R) != len(A):
        sys.exit("DA0")
    docs, vazute, n = [], {}, {"goale": 0, "fara": 0, "reluate": 0}
    cur = None
    for a, r in zip(A, R):
        a, r = a.rstrip("\r"), r.rstrip("\r")
        if cur is None or cur[0] != a:
            if cur is not None:
                if cur[2]: docs.append((cur[1], cur[2]))
                else: n["fara"] += 1
            k = vazute.get(a, 0) + 1
            vazute[a] = k
            if k > 1: n["reluate"] += 1
            cur = (a, a if k == 1 else f"{a}~{k}", [])
        if SP.sub("", r) == "": n["goale"] += 1
        else: cur[2].append(r)
    if cur is not None:
        if cur[2]: docs.append((cur[1], cur[2]))
        else: n["fara"] += 1
    # prima trecere (DA10): cuvintele de inceput, dupa DA9, in seriile alese (pe copii, ca sa nu schimbe documentele)
    from collections import Counter
    num = Counter()
    for i, p in docs:
        if serii and serie_an(i)[0] not in serii: continue
        q = list(p); virgula(q); scoate_titlu(q)
        for par in q:
            w = inceput(par)
            if w: num[w] += 1
    lista = {w for w, k in num.items() if k >= PRAG_INC} | set(INC)
    scr = cs = ca = 0
    pm = dict.fromkeys(MOTIVE, 0); vaz = set(); sab = set(); td = 0; lp = 0; fp = fc = 0; sd = 0
    with open(f"{out}/docs.jsonl", "w", encoding="utf-8", newline="\n") as fd, \
         open(f"{out}/afara.tsv", "w", encoding="utf-8", newline="\n") as fa:
        for i, p in docs:
            sd += virgula(p)
            if scoate_titlu(p): td += 1
            lp += lipite(p, lista)
            a_, b_ = formule(p); fp += a_; fc += b_
            if not p: p.append("")
            t = "\n".join(p); c = len(cuv(t))
            m = tip = None
            se, an = serie_an(i)
            if serii and se not in serii: m = "SERIE"
            elif i.endswith("-toc"): m = "CUPRINS"
            elif c < MIN: m = "SCURT"
            elif pers and next((x for x in TIPARE if x in cauta(t)), None):
                tip = next(x for x in TIPARE if x in cauta(t)); m = "PERSOANE"
            elif not proza(t): m = "NU_E_PROZA_RO"
            else:
                h = fnv(t)
                if h in vaz: m = "DUBLURA"
                else:
                    hk = fnv(cheie(p))
                    if hk in sab: m = "APROAPE_DUBLURA"
                    else: sab.add(hk); vaz.add(h)
            if m:
                pm[m] += 1
                ca += c
                fa.write(f"{i}\t{m}\t{c}\t{tip or ''}\n")
            else:
                scr += 1; cs += c
                fd.write(json.dumps({"id": i, "serie": se, "an": an, "paragrafe": len(p), "cuvinte": c, "text": t}, ensure_ascii=False,
                                    separators=(",", ":")) + "\n")
    sr = f" --serii {','.join(serii)}" if serii else ""
    j = ("{\n" f" \"program\": \"dgt_acquis 0.2.0{' --persoane' if pers else ''}{sr}\",\n \"randuri\": {len(R)},\n"
         f" \"randuri_ro_goale\": {n['goale']},\n \"documente_fara_ro\": {n['fara']},\n \"reluate\": {n['reluate']},\n"
         f" \"documente_scrise\": {scr},\n \"cuvinte_scrise\": {cs},\n"
         + "".join(f" \"afara_{m}\": {pm[m]},\n" for m in MOTIVE) + f" \"cuvinte_afara\": {ca},\n \"titlu_dublu_scos\": {td},\n \"lista_inceputuri\": {len(lista)},\n \"lipite_despartite\": {lp},\n \"formule_paragrafe_scoase\": {fp},\n \"formule_cuvinte_scoase\": {fc},\n \"sedile_virgula\": {sd}\n}}\n")
    open(f"{out}/numaratori.json", "w", encoding="utf-8", newline="\n").write(j)

if __name__ == "__main__":
    rest = sys.argv[4:]
    serii = rest[rest.index("--serii") + 1].split(",") if "--serii" in rest else []
    main(sys.argv[1], sys.argv[2], sys.argv[3], "--persoane" in rest, serii)
