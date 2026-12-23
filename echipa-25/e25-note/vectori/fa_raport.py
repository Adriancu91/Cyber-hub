"""e25-note, pașii 5–6: vectorii pentru N3, N5 și fișierele de rezultat ale EC-1.

Rulează `examen_ec1.noteaza` ADEVĂRAT (din clona Kronos, neschimbat) pe dosare de probă făcute aici, cu doar patru lucruri
înlocuite (plus rădăcina: dosarul de probă în locul clonei, și pentru manifest și lista de cuvinte): modelul (`incarca`), rețeaua de la N1 (`biti_raspuns` dă biți de probă), scrierea modelului
(`completeaza_rand` dă texte de probă) și ceasul (`time.time` dă momente de probă). Tot restul — notele N1–N5, cele 20 de
răspunsuri, manifestul, sumele SHA-256, scrierea raportului — e codul lui Kronos. Examenele, setul R1, lista de cuvinte
și răspunsurile sunt făcute de program din bucăți inventate (random.Random(2626)); nimic din examenele lui Kronos.
Sunt cazuri de test pentru potrivire, nu date de antrenare și nu examen.

    python3.12 -I vectori/fa_raport.py <clona Kronos> vectori/raport.json [<dosar pentru fișierele întregi>]

În `raport.json` intră intrările și, pentru fiecare probă, SHA-256 + lungimea raportului și a fișierului celor 20 (ca
fișierul să rămână mic); fișierele întregi se pot scrie alături, pentru depanare.
"""
import argparse
import hashlib
import json
import random
import shutil
import subprocess
import sys
import tempfile
import types
import unicodedata
from pathlib import Path

KRONOS = Path(sys.argv[1]).resolve()
IESIRE = Path(sys.argv[2])
INTREGI = Path(sys.argv[3]) if len(sys.argv) > 3 else None
AICI = Path(__file__).resolve().parent

# bucățile de text ale vectorilor de la pasul 3 (fa_vectori.py, scris tot de noi); îl importăm cu alt generator
sys.argv = [sys.argv[0], str(KRONOS), "/dev/null"]
sys.path.insert(0, str(AICI))
import fa_vectori as fv  # noqa: E402

sys.path.insert(0, str(KRONOS))
from unelte import examen_calcule, examen_ec1, ortografie_ro  # noqa: E402

# `module.model_conversatie` cere torch: pun în locul lui un modul care are doar `intrebarea`, cea adevărată
falsu = types.ModuleType("module.model_conversatie")
falsu.intrebarea = fv.intrebarea
sys.modules["module.model_conversatie"] = falsu

rng = random.Random(2626)
fv.rng = rng
ALTE = ["|", "a|b", "\"ghilimele\"", "\\", "c:\\x", "\x00", "\x7f", "\x1b", "\u2029", "\b\f", "⏎", "😀", "\ud7ff"]
FELURI_R1 = ["text", "nu_scrie", "da_nu", "conversatie", "nu_scrie_alt", "instr_propozitie", "instr_rezuma", "instr_an",
             "instr_nume", "instr_numar", "instr_judet_tara", "instr_da_nu", "instr_nu_scrie"]
OPERATII = ["adunare", "scadere", "inmultire", "impartire"]


def text_ciudat():
    s = fv.raspuns()
    if rng.random() < 0.25:
        s += rng.choice(ALTE) + fv.raspuns()
    return s


def brut(r):
    """Ce „scrie modelul”: răspunsul, cu margini și continuări (rând nou, <|endoftext|>)."""
    return (rng.choice(["", " ", "\n", "  \n ", "\t"]) + r
            + rng.choice(["", "\n" + fv.raspuns(), "<|endoftext|>" + fv.raspuns(), " \u00a0", "\n", "\r\nx"]))


def examen_chat(n, k):
    cuv = {"k1": ["bună ziua", "salut"], "k2": ["mulțumesc", "cu drag"], "k3": ["1.234", "2,5 lei"], "k4": [""]}
    perechi = []
    for i in range(n):
        parte = rng.choice("aaabbc")
        p = {"id": f"chat{k}_{i:03d}", "parte": parte,
             "categorie": rng.choice(sorted(cuv)) if parte == "b" else rng.choice(["x", "y", "Ț"]),
             "intrebare": text_ciudat()}
        if parte == "a":
            p["cheie"] = fv.schimba_marimea(fv.bucata())
        perechi.append(p)
    return {"cuvinte_cheie": cuv, "perechi": perechi}


def calcul(op):
    a, b = rng.randint(0, 1500), rng.randint(1, 1500)
    if op == "inmultire":
        a, b = rng.randint(0, 40), rng.randint(1, 40)
    r = {"adunare": a + b, "scadere": a - b, "inmultire": a * b, "impartire": a // b}[op]
    if r < 0:
        a, b, r = b, a, b - a
    return a, b, r


def raspuns_calcul(a, b, r):
    return rng.choice([f"{r}", f"{r}.", f"{a} + {b} = {r}", f"{a}x{b}={r}", f"{r:,}".replace(",", "."), f"{r} lei",
                       f"{a} și {b} fac {r}", f"{r + 1}", f"{a} : {b} = {r} = {r}", f"= {r}", f"{r},0", f"{r},5",
                       f"{a}", f"{b} {r}", f"{r} {r}", f"{a} {b}", f"{r:,}".replace(",", " "), f"Rezultatul este {r}!",
                       "Nu scrie în text.", "", fv.raspuns()])


def examen_calcule_proba(n, k):
    perechi = []
    for i in range(n):
        op = rng.choice(OPERATII)
        a, b, r = calcul(op)
        perechi.append({"operatie": op, "a": a, "b": b, "rezultat": r, "intrebare": text_ciudat(),
                        "formulare": rng.choice(["noua", "generator"]), "id": f"calc{k}_{i:03d}"})
    return {"perechi": perechi}


def examen_formulari_proba(n, k):
    cuv = {"s1": ["pa", "la revedere"], "s2": ["eu sunt", "kronos"]}
    perechi = []
    for i in range(n):
        pid = f"form{k}_{i:03d}"
        if rng.random() < 0.6:
            op = rng.choice(OPERATII)
            a, b, r = calcul(op)
            perechi.append({"id": pid, "parte": "calcul", "categorie": op, "a": a, "b": b, "rezultat": r,
                            "intrebare": text_ciudat()})
        else:
            perechi.append({"id": pid, "parte": "social", "categorie": rng.choice(["s1", "s2"]),
                            "intrebare": text_ciudat()})
    return {"cuvinte_cheie": cuv, "perechi": perechi}


def raspuns_social():
    return rng.choice([fv.raspuns(), "Pa, pa!", "LA REVEDERE.", "Eu sunt Kronos", "kronos2", "Nu scrie în text.",
                       "Bună ziua!", "salut, mulțumesc", "Cu drag."])


def set_r1(n, k):
    perechi = []
    for i in range(n):
        fel = rng.choice(FELURI_R1)
        subiect = rng.choice(["", "Ștefan cel Mare", "Comuna Ana (Alba)", "x", "Râul Mureș", "(numai) paranteză",
                              fv.bucata(), "Bucures\u0326ti-Ilfov", "a b c", "Țara (lui) Ana"])
        ref = rng.choice([fv.raspuns(), "Da.", "Nu.", "Nu scrie în text.", "1950.", f"{subiect} este un oraș.",
                          "În județul Alba."])
        if fel in ("da_nu", "instr_da_nu"):
            cheie = [rng.choice(["Da", "Nu", "da", "DA"])]
        else:
            cheie = [fv.schimba_marimea(fv.bucata()) for _ in range(rng.randint(1, 3))]
        p = {"id": f"r1{k}_{i:03d}", "fel": fel, "tip": "proba",
             "prompt": fv.intrebarea(text_ciudat(), rng.choice(["", fv.raspuns()])),
             "text": "", "intrebare": "", "raspuns": ref, "cheie": cheie, "subiect": subiect, "articol": "proba"}
        if fel == "instr_numar" or rng.random() < 0.08:
            p["numar"] = rng.choice([1234, 7, 0, 1091, 3671032, 12, 2])
        perechi.append(p)
    return perechi


def raspuns_r1(p):
    x = rng.random()
    if x < 0.2:
        return p["raspuns"]
    if x < 0.3:
        return " ".join(p["cheie"]) + rng.choice([".", " este un oraș.", ""])
    if x < 0.4 and "numar" in p:
        n = p["numar"]
        return rng.choice([f"{n:,}".replace(",", ".") + " locuitori.", f"{n:,}" + " de locuitori", f"{n},5", f"{n}",
                           f"Nu știu, poate {n}."])
    if x < 0.5:
        return rng.choice(["Da, este.", "Nu.", "DA", "nu scrie", "Nu se spune în text.", "Nu sunt sigur.",
                           "foarte foarte foarte bine", "Ana are are mere", "<|x|> da", "Da Da Da",
                           # cuvinte fără diacritice: unele sunt greșeli („si” față de „și”), altele nu („rau”)
                           "Ana si mere", "Buna ziua, multumesc", "Este un oras in tara", "Ana are mere si pere",
                           "rau si bine", "Ţara e frumos", "zero mere", "Nespus de bine", "x x"])
    if x < 0.55:
        return " ".join(["cuvânt"] * rng.randint(55, 65))
    if x < 0.6 and p["subiect"]:
        return f"{p['subiect']} e frumos."
    return fv.raspuns()


LISTA = ["ana\t50", "are\t40", "mere\t30", "și\t500", "si\t5", "ţara\t1", "țară\t9", "tara\t1", "bună\t20", "buna\t2",
         "ziua\t10", "salut", "mulțumesc\t7", "multumesc\t1", "este\t100", "un\t80", "oraș\t5", "oras\t1", "foarte\t9",
         "bine\t9", "da\t50", "nu\t50", "în\t60", "in\t1", "text\t9", "cuvânt\t3", "cuvant\t3", "frumos\t4", "e\t90",
         "eu\t20", "sunt\t20", "program\t2", "noapte\t2", "cel\t5", "mare\t5", "pa\t1", "lei\t3", "râu\t2", "rau\t9",
         "  \t", "", "zero\t0", "x\t1_000", "nespus\t 7 ", "café\t2", "naïve\t1"]


def lista_text(k):
    linii = list(LISTA)
    rng.shuffle(linii)
    sep = ["\n", "\r\n", "\n", "\r", "\x85", "\u2028", "\x0c"][k % 7]
    return sep.join(linii) + rng.choice(["", "\n", sep])


def exceptii_text(k):
    if k == 2:
        return None  # fișierul lipsește
    return "\n".join(["# comentariu", "Kronos", "  BPE  ", "\u212a", "ÎMI", "#nu", " # ăsta da", "", "ﬁlm"])


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Ceas:
    def __init__(self):
        self.t = 1766500000.0 + rng.random() * 1000
        self.momente = []

    def time(self):
        self.t += rng.choice([rng.random() * 0.2, rng.uniform(0, 900), 0.05, 0.25, 1e-7, rng.uniform(0, 5) + 0.05])
        self.momente.append(self.t)
        return self.t


def proba(k, n2, n3, n4, n5, n1):
    rad = Path(tempfile.gettempdir()) / f"e25_ec1_proba_{k}"  # cale fixă: aceeași ieșire la fiecare rulare
    shutil.rmtree(rad, ignore_errors=True)
    rad.mkdir(parents=True)
    try:
        ex_chat = examen_chat(n2, k)
        ex_calc = examen_calcule_proba(n3, k)
        ex_form = examen_formulari_proba(n4, k)
        r1 = set_r1(n5, k)
        conv = [{"id": f"c{k}_{i}", "fel": rng.choice(fv_feluri[: rng.randint(1, 5)]),
                 "prompt": fv.intrebarea(text_ciudat()), "raspuns": text_ciudat()} for i in range(n1)]
        biti = {p["id"]: rng.choice([rng.uniform(0, 300), rng.random() * 1e-3,
                                     rng.uniform(0, 1) * 10 ** rng.randint(-8, 8)]) for p in conv}
        # ce „scrie modelul” la fiecare prompt (aceeași întrebare → același text, ca la un model fără întâmplare)
        scris = {}
        for ex, fel in ((ex_chat, "chat"), (ex_calc, "calc"), (ex_form, "form")):
            for p in ex["perechi"]:
                pr = fv.intrebarea(p["intrebare"])
                if (pr, 80) not in scris:
                    if "rezultat" in p:
                        r = raspuns_calcul(p["a"], p["b"], p["rezultat"]) if rng.random() < 0.85 else text_ciudat()
                    elif fel == "form" or p["parte"] == "b":
                        r = raspuns_social()
                    elif p["parte"] == "a" and rng.random() < 0.4:
                        r = fv.schimba_marimea(f"{fv.bucata()} {p['cheie']}{rng.choice(['.', '', '!'])}")
                    else:
                        r = text_ciudat()
                    scris[(pr, 80)] = brut(r)
        for p in r1:
            if (p["prompt"], 64) not in scris:
                scris[(p["prompt"], 64)] = brut(raspuns_r1(p))

        def scrie(cale, b):
            f = rad / cale
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(b)

        scrie(examen_ec1.EXAMEN_CHAT, json.dumps(ex_chat, ensure_ascii=False, indent=1).encode())
        scrie(examen_ec1.EXAMEN_CALCULE, json.dumps(ex_calc, ensure_ascii=False, indent=1).encode())
        scrie(examen_ec1.EXAMEN_FORMULARI, json.dumps(ex_form, ensure_ascii=False, indent=1).encode())
        scrie(examen_ec1.SET_R1, "".join(json.dumps(p, ensure_ascii=False) + "\n" for p in r1).encode())
        scrie(examen_ec1.SET, "".join(json.dumps(p, ensure_ascii=False) + "\n" for p in conv).encode())
        scrie(examen_ec1.TOKENIZER, b'{"proba": true}')
        lista, exc = lista_text(k), exceptii_text(k)
        scrie(ortografie_ro.LISTA, lista.encode())
        if exc is not None:
            scrie(ortografie_ro.EXCEPTII, exc.encode())
        manifest = {"nume": "EC-1 proba", "fisiere": examen_ec1.sume_manifest(rad)}
        scrie(examen_ec1.MANIFEST, json.dumps(manifest, ensure_ascii=False, indent=1).encode())
        nume = f"S9{k}_proba"
        model = rad / "lucru" / "os" / nume / "model.pt"
        scrie(str(model.relative_to(rad)), b"model de proba " + str(k).encode())

        ceas = Ceas()
        vechi = {n: getattr(examen_ec1, n) for n in ("RADACINA", "incarca", "biti_raspuns", "completeaza_rand", "time",
                                                     "verifica_manifest")}
        vechi_o = (ortografie_ro.citeste_lista, ortografie_ro.citeste_exceptii)

        class Retea:
            def eval(self):
                pass

        class Fals:
            retea = Retea()

        examen_ec1.RADACINA = rad
        # verificarea adevărată a manifestului, dar pe dosarul de probă (argumentul implicit e rădăcina Kronos)
        examen_ec1.verifica_manifest = lambda m: vechi["verifica_manifest"](m, rad)
        examen_ec1.incarca = lambda m, d: (Fals(), Path(m).parent.name, Path(m))
        examen_ec1.biti_raspuns = lambda m, p: (biti[p["id"]], len(examen_ec1.parti(p)[1].encode("utf-8")))
        examen_ec1.completeaza_rand = lambda m, inceput, n: scris[(inceput, n)]
        examen_ec1.time = types.SimpleNamespace(time=ceas.time)
        ortografie_ro.citeste_lista = lambda: vechi_o[0](rad / ortografie_ro.LISTA)
        ortografie_ro.citeste_exceptii = lambda: vechi_o[1](rad / ortografie_ro.EXCEPTII)
        iesire = rad / "iesire" / "ec1.json"
        try:
            rez = examen_ec1.noteaza(argparse.Namespace(model=str(model), dispozitiv="cpu", iesire=str(iesire)))
        finally:
            for n, v in vechi.items():
                setattr(examen_ec1, n, v)
            ortografie_ro.citeste_lista, ortografie_ro.citeste_exceptii = vechi_o
        raport = iesire.read_bytes()
        tabel = (rad / rez["douazeci"]).read_bytes()
        if INTREGI:
            INTREGI.mkdir(parents=True, exist_ok=True)
            (INTREGI / f"raport_{k}.json").write_bytes(raport)
            (INTREGI / f"douazeci_{k}.md").write_bytes(tabel)
        n3_direct = examen_calcule.noteaza(ex_calc, {p["id"]: examen_calcule.taie(scris[(fv.intrebarea(p["intrebare"]), 80)])
                                                     for p in ex_calc["perechi"]})
        assert n3_direct == rez["N3"]
        return {
            "examen_chat": ex_chat, "examen_calcule": ex_calc, "examen_formulari": ex_form, "r1": r1,
            "conv": [{**p, "biti": biti[p["id"]]} for p in conv],
            "scris": [{"prompt": a, "simboluri": b, "text": t} for (a, b), t in scris.items()],
            "lista": lista, "exceptii": exc, "momente": ceas.momente,
            "antet": {x: rez[x] for x in ("model", "fisier_model", "sha256_model_inainte", "sha256_model_dupa",
                                          "dispozitiv", "manifest_sha256")},
            "douazeci": rez["douazeci"],
            "raport_sha256": sha(raport), "raport_octeti": len(raport),
            "douazeci_sha256": sha(tabel), "douazeci_octeti": len(tabel),
            "note": {"N3": rez["N3"], "N4": rez["N4"], "N5": rez["N5"], "N2": rez["N2"]},
        }
    finally:
        shutil.rmtree(rad, ignore_errors=True)


fv_feluri = ["chat_fapt", "chat_social", "chat_dialog", "chat_calcul", "text"]


def alegerea_reala():
    """Doar identificatorii: alegerea celor 20 din raportul real S218_kc1 (fișierul lui Kronos), ca verificare a
    generatorului pe datele adevărate. Întrebările și răspunsurile NU se copiază."""
    import re

    md = (KRONOS / "docs/conversatie/ec1/20_raspunsuri_S218_kc1.md").read_text(encoding="utf-8")
    ids = re.findall(r"^\| \d+ \| examen_\w+\.json \| (\w+) \|", md, flags=re.M)
    chat = json.loads((KRONOS / examen_ec1.EXAMEN_CHAT).read_text(encoding="utf-8"))["perechi"]
    form = json.loads((KRONOS / examen_ec1.EXAMEN_FORMULARI).read_text(encoding="utf-8"))["perechi"]
    assert [p["id"] for p in chat] == [f"chat_{i:03d}" for i in range(len(chat))]
    assert [p["id"] for p in form] == [f"form_{i:03d}" for i in range(len(form))]
    return {"fisier": "docs/conversatie/ec1/20_raspunsuri_S218_kc1.md", "chat": len(chat), "form": len(form),
            "ids": ids}


def main():
    probe = [proba(0, 12, 30, 8, 40, 5), proba(1, 40, 60, 30, 150, 40), proba(2, 60, 50, 50, 150, 60),
             proba(3, 70, 40, 70, 160, 30), proba(4, 30, 20, 30, 100, 1)]
    commit = subprocess.run(["git", "-C", str(KRONOS), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    tot = {"scris_de": "e25-note, vectori/fa_raport.py", "python": sys.version.split()[0],
           "unicode": unicodedata.unidata_version, "kronos_commit": commit, "samanta": 2626, "probe": probe,
           "alegerea_reala": alegerea_reala()}
    IESIRE.write_text(json.dumps(tot, ensure_ascii=True, separators=(",", ":")) + "\n", encoding="ascii")
    print(f"{IESIRE}: {len(probe)} probe; N3 {sum(len(p['examen_calcule']['perechi']) for p in probe)}, "
          f"R1 {sum(len(p['r1']) for p in probe)}, N2+N4 {sum(len(p['examen_chat']['perechi']) + len(p['examen_formulari']['perechi']) for p in probe)}; "
          f"{IESIRE.stat().st_size} octeți")


if __name__ == "__main__":
    main()
