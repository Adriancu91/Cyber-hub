"""e25-note, pasul 3: vectorii de probă pentru crate-ul `note_ec1`. Răspunsurile sunt făcute de program (bucăți de cuvinte,
numere, semne, spații și litere Unicode, puse la întâmplare cu random.Random(2525)); verdictele le dau funcțiile uneltei
Kronos, importate NESCHIMBATE din clona depozitului (doar citire). Sunt cazuri de test pentru potrivire: nu date de
antrenare și nu examen (nicio întrebare și nicio cheie din examenele lui Kronos).

    python3.12 -I vectori/fa_vectori.py <clona Kronos> vectori/vectori.json
"""
import ast
import json
import random
import subprocess
import sys
import unicodedata
from pathlib import Path

KRONOS = Path(sys.argv[1]).resolve()
IESIRE = Path(sys.argv[2])
sys.path.insert(0, str(KRONOS))

from unelte import examen_calcule, examen_chat, examen_ec1, examen_formulari  # noqa: E402
from unelte.romana_raspunsuri import contine, norm  # noqa: E402


def intrebarea_din_kronos():
    """`module.model_conversatie.intrebarea` neschimbată (modulul cere torch, așa că se ia doar funcția din sursă)."""
    src = (KRONOS / "module/model_conversatie.py").read_text(encoding="utf-8")
    arbore = ast.parse(src)
    fn = next(n for n in arbore.body if isinstance(n, ast.FunctionDef) and n.name == "intrebarea")
    ns = {}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), "model_conversatie.py", "exec"), ns)
    return ns["intrebarea"]


intrebarea = intrebarea_din_kronos()
rng = random.Random(2525)

CUVINTE = ["București", "bucuresti", "BUCUREȘTI", "Bucureşti", "Bucures\u0326ti", "țară", "Țara", "ţara", "mulțumesc",
           "Mulțumesc!", "salut", "Salut,", "SALUT", "pa", "Pa!", "ziua", "bună", "Bună ziua", "noapte bună", "Ștefan",
           "cel", "Mare", "Ana", "are", "mere", "Kronos", "eu", "sunt", "un", "program", "ﬁlm", "ﬂoare", "Ⅻ", "İnsula",
           "ǅamal", "straße", "café", "naïve", "ﬀ", "x²", "ㄱ", "한국", "가", "Ελλάδα", "ΣΟΦΟΣ", "Москва", "日本",
           "nu scrie", "NU SCRIE", "Nu scrie în text.", "nu știu", "râu", "Âmbră", "în", "Îmi", "e_bine", "℃", "№5",
           "a", "s", "ș", "o", "lei", "mere.", "(mere)", "„mere”", "mere-pere", "l'eau", "dʼacord", "ǈ", "ﬃ", "Å",
           "Kelvin\u212a", "ⓐⓑ", "𝐀𝐁𝐂", "ｍｅｒｅ", "ʰ", "ꞵ", "ŉ", "ĳ"]
NUMERE = ["7", "07", "0", "100", "1.234", "1.234.567", "1 234", "1\u00a0234", "1\u202f234", "12.3456", "2,5", "2,0",
          "1.234,5", "3,14", "12,345", "١٢", "۴۵", "١.٢٣٤", "１０", "1٣3", "٣ 123", "1 1٣3", "1000000", "1 000 000",
          "3+4=7", "3 + 4 = 7", "= 7", "7 = 7", "x=", "5.", ".5", ",5", "1,2,3", "1.23", "1..234", "1.2.3", "10 000",
          "10.000.000", "1.000,25", "9.99", "2,٥", "1.234.5678", "99999999999999999999999", "1.234 lei", "²3", "1_000",
          "1 23", "123 456 789", "1. 234", "1 .234", "1, 5", "3 x 4 = 12", "12 = 3 x 4", "= 12 =", "12.", "0,0",
          "1.234=1234", "۱۲۳۴", "٤٥٦,٧"]
SEMNE = [" ", " ", " ", "  ", ", ", ". ", "! ", "? ", "-", "\t", "\n", "\u00a0", "\u2003", "\x1c", "\u3000", "_", "(",
         ")", "\"", "„", "”", "’", "", ": ", "; ", " = ", "\r", "\x85", "\u2028", "/", "*", "…"]


def bucata():
    x = rng.random()
    if x < 0.55:
        return rng.choice(CUVINTE)
    if x < 0.9:
        return rng.choice(NUMERE)
    return rng.choice(SEMNE).strip() or "."


def schimba_marimea(s):
    x = rng.random()
    if x < 0.15:
        return s.upper()
    if x < 0.25:
        return s.lower()
    if x < 0.32:
        return s.title()
    if x < 0.38:
        return "".join(c.upper() if rng.random() < 0.5 else c for c in s)
    return s


def raspuns():
    x = rng.random()
    if x < 0.04:
        return rng.choice(["", " ", "\n", "\t \u00a0", "<|endoftext|>", ".", "!!!"])
    n = rng.randint(1, 8)
    s = ""
    for i in range(n):
        s += bucata()
        if i < n - 1:
            s += rng.choice(SEMNE)
    if rng.random() < 0.2:
        s = rng.choice(SEMNE) + s
    if rng.random() < 0.2:
        s = s + rng.choice(SEMNE + ["."])
    return schimba_marimea(s)


def chei_pentru(r):
    """Trei chei: una din răspuns (adesea la margine), una la întâmplare, una care lipsește (sau goală)."""
    bucati = [b for b in r.replace("\n", " ").split(" ") if b]
    chei = []
    if bucati:
        alege = rng.random()
        if alege < 0.35:
            chei.append(bucati[0])
        elif alege < 0.7:
            chei.append(bucati[-1])
        else:
            i = rng.randrange(len(bucati))
            chei.append(" ".join(bucati[i:i + rng.randint(1, 3)]))
    else:
        chei.append(r)
    chei.append(schimba_marimea(bucata()))
    chei.append(rng.choice(["", "!!!", "zzz", "xyz qq", "Ștefan cel Mare", "1 2345", "2 5", "2_5", "123", "s ti",
                            "mere pere", "bucuresti", "nu scrie", " ", "ă", "1234"]))
    return chei


def numar_json(n):
    if isinstance(n, float):
        return ["f", n]
    return ["i", str(n)]


def triplete(r):
    gasite = [n for n in examen_calcule.numere_din(r) if isinstance(n, int) and n < 10 ** 9]
    t = [(3, 4, 7), (1234, 1, 1235), (10, 2, 5), (2, 5, 10), (7, 7, 0), (1, 11, 11), (12, 3, 4)]
    if gasite:
        g = rng.choice(gasite)
        t += [(1, 2, g), (g, 1, g + 1), (g, g, g), (2, g, 1)]
        if len(gasite) >= 2:
            t.append((gasite[0], gasite[1], gasite[-1]))
    return rng.sample(t, min(4, len(t)))


def fa_raspunsuri(n):
    vazute, r = set(), []
    while len(r) < n:
        x = raspuns()
        if x not in vazute:
            vazute.add(x)
            r.append(x)
    return r


def examen_chat_proba(k):
    cuv = {"k1": ["bună ziua", "salut"], "k2": ["mulțumesc", "cu drag"], "k3": ["1.234", "2,5 lei"], "k4": [""]}
    perechi = []
    for i in range(48):
        parte = rng.choice("aaab bc")
        parte = "b" if parte == " " else parte
        p = {"id": f"p{k}_{i}", "parte": parte, "categorie": rng.choice(["x", "y", "z"]) if parte != "b" else
             rng.choice(sorted(cuv)), "intrebare": f"proba {i}"}
        if parte == "a":
            p["cheie"] = schimba_marimea(bucata())
        perechi.append(p)
    rasp = {p["id"]: examen_chat.taie(raspuns()) for p in perechi if rng.random() < 0.9}
    for p in perechi:  # câteva răspunsuri care chiar conțin cheia
        if p["parte"] == "a" and p["id"] in rasp and rng.random() < 0.4:
            rasp[p["id"]] = examen_chat.taie(schimba_marimea(f"{bucata()} {p['cheie']}{rng.choice(['.', '', '!'])}"))
    return {"cuvinte_cheie": cuv, "perechi": perechi}, rasp


def examen_formulari_proba(k):
    cuv = {"s1": ["pa", "la revedere"], "s2": ["eu sunt", "kronos"]}
    perechi, rasp = [], {}
    for i in range(48):
        pid = f"f{k}_{i}"
        if rng.random() < 0.7:
            a, b = rng.randint(0, 1500), rng.randint(1, 1500)
            op = rng.choice(["+", "-", "x", ":"])
            r = {"+": a + b, "-": a - b, "x": a * b, ":": a // b}[op]
            if r < 0:
                a, b, r = b, a, b - a
            perechi.append({"id": pid, "parte": "calcul", "categorie": op, "a": a, "b": b, "rezultat": r})
            f = rng.choice([f"{r}", f"{r}.", f"{a} {op} {b} = {r}", f"{a}{op}{b}={r}", f"{r:,}".replace(",", "."),
                            f"{r} lei", f"{a} și {b} fac {r}", f"{r + 1}", f"{a} {op} {b} = {r} = {r}",
                            f"= {r}", f"{r},0", f"{r},5", f"{a}", f"{b} {r}", f"{r} {r}", f"{a} {b}",
                            f"{r:,}".replace(",", " "), f"Rezultatul este {r}!", raspuns()])
            if rng.random() < 0.95:
                rasp[pid] = examen_formulari.taie(f)
        else:
            perechi.append({"id": pid, "parte": "social", "categorie": rng.choice(["s1", "s2"])})
            if rng.random() < 0.95:
                rasp[pid] = examen_formulari.taie(rng.choice([raspuns(), "Pa, pa!", "LA REVEDERE.", "Eu sunt Kronos",
                                                              "kronos2", "Nu scrie în text."]))
    return {"cuvinte_cheie": cuv, "perechi": perechi}, rasp


def n1_proba(k):
    feluri = ["chat_fapt", "chat_social", "chat_dialog", "chat_calcul", "text"]
    inr = []
    for i in range(rng.choice([1, 7, 60, 300])):
        biti = rng.choice([rng.uniform(0, 300), rng.random() * 1e-3, rng.uniform(0, 1) * 10 ** rng.randint(-8, 8)])
        inr.append({"id": f"n{k}_{i}", "fel": rng.choice(feluri[: rng.randint(1, 5)]), "biti": biti,
                    "octeti": rng.randint(1, 900)})
    pe_id = {p["id"]: p for p in inr}

    class Retea:
        def eval(self):
            pass

    class Fals:
        retea = Retea()

    vechi = examen_ec1.biti_raspuns
    examen_ec1.biti_raspuns = lambda model, p: (pe_id[p["id"]]["biti"], pe_id[p["id"]]["octeti"])
    try:
        nota = examen_ec1.conv_bpb(Fals(), inr)
    finally:
        examen_ec1.biti_raspuns = vechi
    return {"inregistrari": inr, "nota": nota}


class TokCaractere:
    """Tokenizer de jucărie: un simbol = un caracter (codul lui)."""

    def codifica(self, s):
        return [ord(c) for c in s]


def ferestre(raspunsuri):
    r = []
    for i in range(60):
        prompt = intrebarea(rng.choice(raspunsuri), rng.choice(["", "", rng.choice(raspunsuri)]))
        rasp = rng.choice(raspunsuri)
        ctx = rng.choice([4, 8, 16, 32, 64, 128])
        try:
            ids, n = examen_ec1.simboluri_notate(TokCaractere(), {"id": f"w{i}", "prompt": prompt, "raspuns": rasp},
                                                  ctx)
            r.append({"prompt": prompt, "raspuns": rasp, "context": ctx, "ids": ids, "n": n,
                      "octeti": len(examen_ec1.parti({"prompt": prompt, "raspuns": rasp})[1].encode("utf-8"))})
        except ValueError:
            r.append({"prompt": prompt, "raspuns": rasp, "context": ctx, "ids": None, "n": None})
    return r


def main():
    raspunsuri = fa_raspunsuri(420)
    potrivire, numere, taiere, intreb = [], [], [], []
    for r in raspunsuri:
        nr = norm(r)
        potrivire.append({"r": r, "norm": nr, "chei": [{"k": k, "norm": norm(k), "contine": contine(r, k)}
                                                        for k in chei_pentru(r)]})
        numere.append({"r": r, "numere": [numar_json(x) for x in examen_calcule.numere_din(r)],
                       "calcule": [{"a": a, "b": b, "rezultat": c,
                                    "corect": examen_calcule.corect({"a": a, "b": b, "rezultat": c}, r)}
                                   for a, b, c in triplete(r)]})
        brut = rng.choice(["", " ", "\n", "  \n "]) + r + rng.choice(["", "\n" + raspuns(), "<|endoftext|>" + raspuns(),
                                                                      " \u00a0", "\n"])
        taiere.append({"t": brut, "taie": examen_chat.taie(brut), "taie_f": examen_formulari.taie(brut),
                       "gata": examen_ec1.gata_randul(brut), "strip": brut.strip()})
        c = rng.choice(["", "  ", rng.choice(raspunsuri)])
        intreb.append({"t": r, "c": c, "p": intrebarea(r, c)})
    n2 = []
    for k in range(6):
        ex, rasp = examen_chat_proba(k)
        n2.append({"examen": ex, "raspunsuri": rasp, "nota": examen_chat.noteaza(ex, rasp),
                   "corect": [examen_chat.corect(p, rasp.get(p["id"], ""), ex["cuvinte_cheie"])
                              for p in ex["perechi"]]})
    n4 = []
    for k in range(6):
        ex, rasp = examen_formulari_proba(k)
        n4.append({"examen": ex, "raspunsuri": rasp, "nota": examen_formulari.noteaza(ex, rasp),
                   "corect": [examen_formulari.corect(p, rasp.get(p["id"], ""), ex["cuvinte_cheie"])
                              for p in ex["perechi"]]})
    n1 = [n1_proba(k) for k in range(8)]
    commit = subprocess.run(["git", "-C", str(KRONOS), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    tot = {"scris_de": "e25-note, vectori/fa_vectori.py", "python": sys.version.split()[0],
           "unicode": unicodedata.unidata_version, "kronos_commit": commit, "samanta": 2525,
           "raspunsuri_unice": len(raspunsuri), "potrivire": potrivire, "numere": numere, "taiere": taiere,
           "intrebarea": intreb, "n2": n2, "n4": n4, "n1": n1, "ferestre": ferestre(raspunsuri)}
    IESIRE.write_text(json.dumps(tot, ensure_ascii=True, indent=None, separators=(",", ":")) + "\n", encoding="ascii")
    nr_chei = sum(len(p["chei"]) for p in potrivire)
    nr_calc = sum(len(x["calcule"]) for x in numere)
    print(f"{IESIRE}: {len(raspunsuri)} răspunsuri, {nr_chei} potriviri de chei, {nr_calc} calcule, "
          f"{len(taiere)} tăieri, {sum(len(x['examen']['perechi']) for x in n2 + n4)} perechi N2/N4, "
          f"{len(n1)} seturi N1, {IESIRE.stat().st_size} octeți")


if __name__ == "__main__":
    main()
