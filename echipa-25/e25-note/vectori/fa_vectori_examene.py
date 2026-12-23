"""e25-note, runda a treia (pasul 9): vectorii de probă pentru notarea celor patru examene noi.

Rulează `main()` ADEVĂRAT din `examene/<examen>/program/noteaza.py` (neschimbat, importat din hub) pe dosare de probă
făcute aici: un `MANIFEST.json` de probă (numele examenului și suma fișierului de itemi de probă), un fișier de itemi de
probă și un `biti.jsonl` de probă. Itemii au doar structura (id, grup, examen, condiție, corect, start, variantă) și un
răspuns inventat din litere și diacritice; NICIUN text din examene. Biții și octeții sunt inventați de
`random.Random(2727)`. Sunt cazuri de test pentru potrivire, nu date de antrenare și nu examen.

    python3.12 -I vectori/fa_vectori_examene.py <dosarul examene/ din hub> vectori/

Scrie câte un fișier pe examen: `vectori/examen_<examen>.json` (fiecare sub 1 MB).

Pentru fiecare probă intră: itemii (fără text: doar lungimea UTF-8 a răspunsului), răspunsurile (biții ca `repr`),
lista de scurgeri, antetul și ce a scris programul: `nota.json` întreg, sau mesajul refuzului, sau numele excepției.
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib
import io
import json
import random
import sys
import tempfile
from pathlib import Path

EXAMENE = Path(sys.argv[1]).resolve()
IESIRE = Path(sys.argv[2])
R = random.Random(2727)
LITERE = "abcdefghijklmnopqrstuvwxyzăâîșțĂÂÎȘȚ "
DESFACUT = {"rationament": "itemi_rat.jsonl", "planificare": "itemi_plan.jsonl", "cod": "itemi_cod.jsonl"}
NUME = {"rationament": "RAT-1 (probă)", "planificare": "PLAN-1 (probă)", "cod": "COD-1 (probă)"}


def incarca_program(examen: str):
    """Importă `noteaza.py` al examenului (cu `comun.py` și `construieste.py` lui), fără să amestece modulele."""
    for m in ("noteaza", "comun", "construieste", "aduna"):
        sys.modules.pop(m, None)
    dosar = str(EXAMENE / examen / "program")
    sys.path.insert(0, dosar)
    try:
        return importlib.import_module("noteaza")
    finally:
        sys.path.remove(dosar)


def raspuns_inventat(n: int) -> str:
    return "".join(R.choice(LITERE) for _ in range(n))


def item(id_, grup, examen, conditie, corect=False, start=None, varianta=None, lungime=None):
    r = {"id": id_, "grup": grup, "examen": examen, "conditie": conditie, "format": "brut", "prompt": "",
         "raspuns": raspuns_inventat(R.randint(1, 40) if lungime is None else lungime)}
    if corect is not None:
        r["corect"] = corect
    if start is not None:
        r["start"] = start
    if varianta is not None:
        r["varianta"] = varianta
    return r


# ---------------------------------------------------------------- structuri de probă, pe examen

def nr_variante(k: int) -> list[int]:
    """Numerele variantelor, uneori cu goluri și peste 10 (ca sortarea să fie pe număr, nu pe text)."""
    if R.random() < 0.3:
        return sorted(R.sample(range(0, 14), k))
    return list(range(k))


def struct_rationament(mic: bool) -> list[dict]:
    it = []
    for q in range(R.randint(1, 4) if mic else 40):
        g = f"r1-{q:04d}"
        c = R.randrange(2)
        it += [item(f"{g}-v{k}", g, "R1", "varianta", k == c) for k in range(2)]
    for q in range(R.randint(0, 4) if mic else 40):
        g = f"r2-{q:04d}"
        it.append(item(f"{g}-rez", g, "R2", "rezolvare", True))
        for k in range(R.randint(0, 4)):
            it.append(item(f"{g}-c{k}", g, "R2", "calcul", True, lungime=R.randint(1, 6)))
        ks = nr_variante(4)
        c = R.choice(ks)
        it += [item(f"{g}-v{k}", g, "R2", "varianta", k == c) for k in ks]
    for parte, pre in (("R3-easy", "r3e"), ("R3-challenge", "r3c")):
        for q in range(R.randint(0, 3) if mic else 30):
            g = f"{pre}-{q:04d}"
            ks = nr_variante(R.randint(3, 5))
            c = R.choice(ks)
            it += [item(f"{g}-v{k}", g, parte, "varianta", k == c) for k in ks]
    return it


def struct_planificare(mic: bool) -> list[dict]:
    it = []
    for q in range(R.randint(1, 3) if mic else 25):
        g = f"pl1-{q:04d}"
        n = R.randint(2, 5)
        it += [item(f"{g}-p{k + 1}", f"{g}-p{k + 1}", "PL1", "pas", True) for k in range(n)]
        for k in range(1, n):
            ks = nr_variante(R.randint(2, 4))
            it += [item(f"{g}-u{k}-v{j}", f"{g}-u{k}", "PL1", "urmator", j == ks[0]) for j in ks]
        ks = nr_variante(4)
        it += [item(f"{g}-o-v{j}", f"{g}-o", "PL1", "ordine", j == ks[0]) for j in ks]
    for q in range(R.randint(0, 3) if mic else 25):
        g = f"pl2-{q:04d}"
        for t in range(R.randint(1, 4)):
            ks = nr_variante(R.randint(2, 6))
            bune = set(R.sample(ks, R.randint(1, len(ks) - 1)))
            it += [item(f"{g}-d{t}-v{j}", f"{g}-d{t}", "PL2", "actiune", j in bune, start=t == 0) for j in ks]
    return it


CONDITII_C1 = ("scurt", "departe_4000", "aproape_4000", "departe_10000", "aproape_10000")


def struct_context(mic: bool) -> tuple[list[dict], list[dict]]:
    c1, c2 = [], []
    conditii = [c for c in CONDITII_C1 if R.random() < 0.8] or ["scurt"]
    for q in range(R.randint(1, 4) if mic else 20):
        qid = f"c1-{q:04d}"
        corect = R.randrange(4)
        for cond in conditii:
            for v in R.sample(range(4), 4):          # ordinea din fișier amestecată: notarea sortează după variantă
                c1.append(item(f"{qid}-{cond}-{'abcd'[v]}", f"{qid}-{cond}", "C1", cond, v == corect, varianta=v))
    contexte = [k for k in ("k1000", "k4000", "k10000") if R.random() < 0.8]
    for d in range(R.randint(0, 3) if mic else 10):
        for t in range(R.randint(1, 3)):
            g = f"c2-{d:03d}-{t}"
            c2 += [item(f"{g}-{k}", g, "C2", k, None, lungime=R.randint(0, 600)) for k in contexte]
            if R.random() < 0.6:
                g3 = f"c3-{d:03d}-{t}-0"
                c2 += [item(f"{g3}-{k}", g3, "C3", k, None, lungime=R.randint(1, 15)) for k in contexte]
    return c1, c2


def struct_cod(mic: bool) -> list[dict]:
    it = []
    for q in range(R.randint(1, 5) if mic else 60):
        ex = R.choice(("CD1", "CD2"))
        pid = f"{'he' if ex == 'CD1' else 'mb'}-{q:04d}"
        mutanti = R.randint(0, 4)
        cond = "alegere" if mutanti else "solutie"
        js = nr_variante(mutanti + 1) if mutanti else [0]
        if js[0] != 0:
            js = [0] + js[1:]
        it += [item(f"{pid}-v{j}", pid, ex, cond, j == 0, lungime=R.randint(5, 300)) for j in js]
    return it


# ---------------------------------------------------------------- biții de probă

def biti_pentru(itemi: list[dict]) -> list[dict]:
    """Biți inventați, cu egalități exacte și la mai puțin de 1e-12, zero, valori mari; octeții = lungimea răspunsului."""
    rez = []
    pe_grup: dict[str, list[dict]] = {}
    for r in itemi:
        o = len(r["raspuns"].encode("utf-8"))
        fel = R.random()
        if fel < 0.6:
            b = R.uniform(0, 12) * max(o, 1)
        elif fel < 0.7:
            b = 0.0
        elif fel < 0.8:
            b = float(R.randint(0, 400))
        else:
            b = R.expovariate(0.01)
        x = {"id": r["id"], "biti": b, "octeti": o}
        pe_grup.setdefault(r["grup"], []).append(x)
        rez.append(x)
    for lista in pe_grup.values():
        if len(lista) < 2 or R.random() < 0.5:
            continue
        a, b = R.sample(lista, 2)
        fel = R.random()
        if fel < 0.3:
            b["biti"] = a["biti"]                                            # egalitate „brut”
        elif fel < 0.6 and a["octeti"] and b["octeti"]:
            b["biti"] = a["biti"] / a["octeti"] * b["octeti"]               # egalitate (aproape) „norm”
        elif fel < 0.8:
            b["biti"] = a["biti"] + R.choice((5e-13, 1e-12, 2e-12, -5e-13))  # chiar la pragul 1e-12
            b["biti"] = max(b["biti"], 0.0)
        else:
            b["biti"] = a["biti"] = R.choice((0.0, 1.0, 7.25))
    R.shuffle(rez)
    return rez


# ---------------------------------------------------------------- stricăturile (refuzuri și excepții)

def strica(examen: str, itemi: list[dict], biti: list[dict], fel: str):
    if fel == "lipsa":
        del biti[R.randrange(len(biti))]
    elif fel == "prisos":
        for _ in range(R.randint(1, 7)):
            biti.append({"id": f"x-{R.randint(0, 99)}-v{R.randint(0, 9)}", "biti": 1.0, "octeti": 1})
    elif fel == "lipsa_si_prisos":
        for _ in range(R.randint(1, 7)):
            if len(biti) > 1:
                del biti[R.randrange(len(biti))]
        biti.append({"id": "zz-ne'stiut", "biti": 1.0, "octeti": 1})
    elif fel == "dublu":
        biti.append(dict(R.choice(biti)))
    elif fel == "octeti":
        R.choice(biti)["octeti"] += R.choice((-1, 1, 7))
    elif fel in ("nan", "inf", "-inf", "negativ"):
        R.choice(biti)["biti"] = {"nan": float("nan"), "inf": float("inf"), "-inf": float("-inf"),
                                  "negativ": -R.uniform(1e-9, 5)}[fel]
    elif fel == "minus_zero":
        R.choice(biti)["biti"] = -0.0                                          # valid (−0 ≥ 0)
    elif fel == "corecte":
        grupuri = sorted({r["grup"] for r in itemi if r.get("conditie") in ("varianta", "urmator", "ordine",
                                                                            "actiune", "alegere")})
        if not grupuri:
            return
        g = R.choice(grupuri)
        val = R.choice((True, False))
        for r in itemi:
            if r["grup"] == g and r["conditie"] in ("varianta", "urmator", "ordine", "actiune", "alegere"):
                r["corect"] = val if R.random() < 0.8 else not val
    elif fel == "gol":                                                         # răspuns gol: 0 octeți
        r = R.choice(itemi)
        r["raspuns"] = ""
        for b in biti:
            if b["id"] == r["id"]:
                b["octeti"] = 0
    elif fel == "fara_v":
        cand = [r for r in itemi if "-v" in r["id"]]
        if cand:
            r = R.choice(cand)
            vechi, nou = r["id"], r["id"].replace("-v", "-w") if R.random() < 0.5 else r["id"] + "x"
            r["id"] = nou
            for b in biti:
                if b["id"] == vechi:
                    b["id"] = nou
    elif fel == "doua_corecte":                                                # exact două variante corecte
        alegere = ("varianta", "urmator", "ordine", "actiune", "alegere")
        mari = sorted({r["grup"] for r in itemi if r["conditie"] in alegere
                       and sum(x["grup"] == r["grup"] for x in itemi) >= 3})
        if mari:
            g = R.choice(mari)
            ale_lui = [r for r in itemi if r["grup"] == g and r["conditie"] in alegere]
            bune = R.sample(range(len(ale_lui)), 2)
            for k, r in enumerate(ale_lui):
                r["corect"] = k in bune
    elif fel == "singura":                                                     # un grup cu o singură variantă
        grupuri = sorted({r["grup"] for r in itemi if "-v" in r["id"]})
        if grupuri:
            g = R.choice(grupuri)
            ale_lui = [r for r in itemi if r["grup"] == g]
            pastrat = ale_lui[0]
            scoase = {r["id"] for r in ale_lui[1:]}
            itemi[:] = [r for r in itemi if r["id"] not in scoase]
            biti[:] = [b for b in biti if b["id"] not in scoase]
            del pastrat
    elif fel == "c2_gol":                                                      # o condiție cu 0 octeți în total
        ale = [r for r in itemi if r["examen"] in ("C2", "C3", "R2", "PL1", "CD1", "CD2")]
        if ale:
            cond = R.choice(ale)
            for r in itemi:
                if r["examen"] == cond["examen"] and r["conditie"] == cond["conditie"]:
                    r["raspuns"] = ""
            for b in biti:
                b["octeti"] = 0 if any(r["id"] == b["id"] and r["raspuns"] == "" for r in itemi) else b["octeti"]
    elif fel == "examen_strain":
        r = R.choice(itemi)
        r["examen"] = {"rationament": "R9", "planificare": "PL9", "cod": "CD9", "context": "C9"}[examen]


FELURI = ["bun"] * 10 + ["lipsa", "prisos", "lipsa_si_prisos", "dublu", "octeti", "nan", "inf", "-inf", "negativ",
                         "minus_zero", "corecte", "gol", "fara_v", "examen_strain", "singura", "c2_gol", "doua_corecte"]


def scurgeri(itemi: list[dict], examen: str) -> list[str]:
    if R.random() < 0.4:
        return []
    if examen == "planificare":
        baze = sorted({"-".join(r["id"].split("-")[:2]) for r in itemi})
    elif examen == "context":
        baze = sorted({r["grup"].rsplit("-", 1)[0] if r["examen"] == "C1" else r["grup"] for r in itemi})
    else:
        baze = sorted({r["grup"] for r in itemi})
    ex = R.sample(baze, R.randint(0, max(0, len(baze) // 2)))
    if R.random() < 0.3:
        ex.append("nu-exista-0001")
    if ex and R.random() < 0.3:
        ex.append(ex[0])                                                      # dublat în listă: setul îl numără o dată
    return ex


# ---------------------------------------------------------------- rularea programelor adevărate

def scrie_jsonl(cale: Path, randuri) -> None:
    cale.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in randuri), encoding="utf-8")


def ruleaza(examen: str, prog, dosar: Path, itemi, c2, biti, excluse, nume_biti: str):
    ex_dir, it_dir = dosar / "EXAMEN", dosar / "itemi"
    ex_dir.mkdir()
    it_dir.mkdir()
    if examen == "context":
        scrie_jsonl(it_dir / "itemi_c1.jsonl", itemi)
        if c2 is not None:
            scrie_jsonl(it_dir / "itemi_c2.jsonl", c2)
        man = {"fisiere": {}, "desfacute": {}}
    else:
        scrie_jsonl(it_dir / DESFACUT[examen], itemi)
        suma = hashlib.sha256((it_dir / DESFACUT[examen]).read_bytes()).hexdigest()
        man = {"nume": NUME[examen], "desfacute": {DESFACUT[examen]: {"sha256": suma}}}
    (ex_dir / "MANIFEST.json").write_text(json.dumps(man, ensure_ascii=False), encoding="utf-8")
    scrie_jsonl(dosar / nume_biti, biti)
    argv = ["noteaza.py", "--examen", str(ex_dir), "--itemi", str(it_dir), "--raspunsuri", str(dosar / nume_biti),
            "--iesire", str(dosar / "nota.json")]
    if excluse is not None:
        (dosar / "scurgeri.json").write_text(json.dumps({"excluse": excluse}), encoding="utf-8")
        argv += ["--excluse", str(dosar / "scurgeri.json")]
    vechi = sys.argv
    sys.argv = argv
    iesire, err = io.StringIO(), io.StringIO()
    rez = {}
    try:
        with contextlib.redirect_stdout(iesire), contextlib.redirect_stderr(err):
            cod = prog.main()
        if examen == "context" and cod == 2:
            rez["refuz"] = err.getvalue().rstrip("\n")
        else:
            rez["nota"] = (dosar / "nota.json").read_bytes().decode("utf-8")
    except SystemExit as e:
        rez["refuz"] = str(e.code)
    except Exception as e:  # noqa: BLE001 — excepțiile necontrolate ale programului sunt și ele rezultate
        rez["exceptie"] = type(e).__name__
    finally:
        sys.argv = vechi
    if examen != "context":
        rez["antet"] = {"examen": man["nume"], "sha256_itemi": man["desfacute"][DESFACUT[examen]]["sha256"],
                        "raspunsuri": nume_biti}
    return rez


def compact(r: dict) -> list:
    """[id, grup, examen, conditie, corect, start, varianta, octeti] — fără niciun text de răspuns."""
    return [r["id"], r["grup"], r["examen"], r["conditie"], bool(r.get("corect", False)), bool(r.get("start", False)),
            int(r.get("varianta", 0)), len(r["raspuns"].encode("utf-8"))]


def main() -> None:
    for examen, cate, mari in (("rationament", 130, 2), ("planificare", 130, 2), ("context", 130, 2), ("cod", 130, 2)):
        probe = []
        prog = incarca_program(examen)
        n_ok = n_ref = n_exc = 0
        for k in range(cate + mari):
            mic = k < cate
            c2 = None
            if examen == "context":
                itemi, c2 = struct_context(mic)
                if not c2 and R.random() < 0.5:
                    c2 = None
                toate = itemi + (c2 or [])
            else:
                itemi = {"rationament": struct_rationament, "planificare": struct_planificare,
                         "cod": struct_cod}[examen](mic)
                toate = itemi
            biti = biti_pentru(toate)
            fel = R.choice(FELURI) if mic else "bun"
            strica(examen, toate, biti, fel)
            if examen == "context":                                       # ce a scos `strica` lipsește și din fișiere
                ramase = {id(r) for r in toate}
                itemi = [r for r in itemi if id(r) in ramase]
                c2 = None if c2 is None else [r for r in c2 if id(r) in ramase]
            excluse = scurgeri(toate, examen) if R.random() < 0.7 else None
            nume_biti = f"biti_{examen}_{k:03d}.jsonl"
            with tempfile.TemporaryDirectory() as t:
                rez = ruleaza(examen, prog, Path(t), itemi, c2, biti, excluse, nume_biti)
            n_ok += "nota" in rez
            n_ref += "refuz" in rez
            n_exc += "exceptie" in rez
            probe.append({"examen": examen, "fel": fel, "itemi": [compact(r) for r in toate],
                          "raspunsuri": [[b["id"], repr(float(b["biti"])), b["octeti"]] for b in biti],
                          "excluse": excluse, **rez})
        numarate = {"note": n_ok, "refuzuri": n_ref, "exceptii": n_exc}
        cale = IESIRE / f"examen_{examen}.json"
        cale.write_text(json.dumps({"python": sys.version.split()[0], "samanta": 2727, "examen": examen,
                                    "numarate": numarate, "probe": probe}, ensure_ascii=True, separators=(",", ":"))
                        + "\n", encoding="ascii")
        print(examen, json.dumps(numarate), cale.stat().st_size, "octeți")


if __name__ == "__main__":
    main()
