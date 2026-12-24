"""Face datele scenariului `desface` al OS-ului și referința lor, cu programele `construieste.py` NESCHIMBATE din hub.

    python3.12 -I fa_proba.py <clona hub-ului> <clona OS-ului>

Examenele sunt cele inventate de program din `echipa-25/e25-note/vectori/desfacere.json` (texte fără sens): niciun rând din examenele
adevărate. Scrie `tests/disk/desface/desface/` (dosarele EXAMEN) și `tests/desface/SUME.txt` (sumele fișierelor desfăcute de Python).
"""
import contextlib
import hashlib
import importlib
import io
import json
import shutil
import sys
import tempfile
import types
from pathlib import Path

HUB, OS = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.dont_write_bytecode = True
VECTORI = json.loads((HUB / "echipa-25/e25-note/vectori/desfacere.json").read_text(encoding="utf-8"))
CAZURI = {c["nume"]: c for c in VECTORI["cazuri"]}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def python(examen: str, fisiere: dict, extra: list, texte=None):
    """(ce a scris, codul de ieșire sau refuzul) al lui construieste.py adevărat."""
    for m in ("noteaza", "comun", "construieste", "aduna", "alege_fineweb"):
        sys.modules.pop(m, None)
    program = str(HUB / "examene" / examen / "program")
    sys.path.insert(0, program)
    mod = importlib.import_module("construieste")
    sys.path.remove(program)
    with tempfile.TemporaryDirectory() as t:
        ex, out = Path(t) / "EXAMEN", Path(t) / "itemi"
        ex.mkdir()
        for nume, b in fisiere.items():
            (ex / nume).write_bytes(b)
        argv = ["--examen", str(ex), "--iesire", str(out)] + extra
        if texte is not None:  # rândurile parquet-ului, fără parquet
            fals = types.ModuleType("alege_fineweb")
            fals.SHA256_PARQUET = sha(b"fals")
            fals.citeste_parquet = lambda _c: texte
            sys.modules["alege_fineweb"] = fals
            (Path(t) / "fals.parquet").write_bytes(b"fals")
            argv += ["--parquet", str(Path(t) / "fals.parquet")]
        with contextlib.redirect_stdout(io.StringIO()):
            try:
                sys.argv = ["construieste.py"] + argv
                cod = (mod.main(argv) if examen == "context" else mod.main()) or 0
            except SystemExit as e:
                cod = e.code or 0
        return {f.name: f.read_bytes() for f in sorted(out.glob("*.jsonl"))} if out.exists() else {}, cod


def caz(nume: str):
    c = CAZURI[nume]
    fisiere = {n: t.encode() for n, t in c["fisiere"].items() if n != "MANIFEST.json"}
    texte = None
    if "parquet" in c:
        litere = VECTORI["litere_c2"]
        texte = [{"id": i, "text": " ".join(litere[ord(x) - 48] for x in t) if reteta else t}
                 for (i, t), reteta in zip(c["parquet"], c["parquet_reteta"])]
    return c["examen"], fisiere, texte


def manifest(fisiere: dict, desfacute: dict) -> bytes:
    f = {n: {"sha256": sha(b), "octeti": len(b)} for n, b in fisiere.items()}
    d = {n: {"sha256": sha(b), "octeti": len(b), "randuri": b.count(b"\n")} for n, b in desfacute.items()}
    return (json.dumps({"nume": "proba fara sens", "fisiere": f, "desfacute": d}, ensure_ascii=False, indent=1) + "\n").encode()


disc, sume = OS / "tests/disk/desface/desface", []
shutil.rmtree(disc, ignore_errors=True)


def scrie(dosar: str, fisiere: dict):
    (disc / dosar).mkdir(parents=True)
    for n, b in fisiere.items():
        (disc / dosar / n).write_bytes(b)


# Bune: manifestul are sumele a ceea ce desface Python; apoi Python rulează din nou, cu manifestul, și trebuie să spună „ok”.
for nume in ("rationament-053", "planificare-137", "context-196", "cod-223"):
    examen, f, texte = caz(nume)
    fara = {"context": [], "cod": ["--fara-teste"]}.get(examen, ["--fara-verificare"])
    d, cod = python(examen, f, fara, texte)
    assert cod == 0 and d, (nume, cod)
    f["MANIFEST.json"] = manifest(f, d)
    # la cod, rularea testelor autorilor nu e desfacere: a doua oară tot fără ea
    d2, cod = python(examen, f, fara if examen == "cod" else [], texte)
    assert cod == 0 and d2 == d, (nume, cod)
    scrie(f"bun/{examen}", f)
    if texte is not None:
        (disc / "bun/texte.jsonl").write_text("".join(json.dumps(t, ensure_ascii=False) + "\n" for t in texte), encoding="utf-8")
    sume += [f"{sha(b)}  {examen}/{n}" for n, b in d.items()]
    print(nume, {n: (b.count(b"\n"), len(b)) for n, b in d.items()})

# Un examen al cărui fișier s-a schimbat după manifest (o cifră).
_, f, _ = caz("rationament-053")
d, _ = python("rationament", f, ["--fara-verificare"])
f["MANIFEST.json"] = manifest(f, d)
x = f["r2_gsm8k.jsonl"]
i = next(i for i, c in enumerate(x) if 49 <= c <= 56)
f["r2_gsm8k.jsonl"] = x[:i] + bytes([x[i] + 1]) + x[i + 1:]
rele = [("intrare", "rationament", f)]
# Fișierele bune, dar altă sumă a rezultatului.
_, f, _ = caz("planificare-137")
f["MANIFEST.json"] = manifest(f, {"itemi_plan.jsonl": b"altceva\n"})
rele.append(("suma", "planificare", f))
_, f, _ = caz("context-196")
f["MANIFEST.json"] = manifest(f, {"itemi_c1.jsonl": b"altceva\n"})
rele.append(("suma-c1", "context", f))
# Un refuz al lui Python care citează începutul unui text: OS-ul nu are voie să-l arate.
_, f, _ = caz("planificare-132")
f["MANIFEST.json"] = manifest(f, {"itemi_plan.jsonl": b""})
rele.append(("citat", "planificare", f))
for dosar, examen, f in rele:
    _, cod = python(examen, f, [])
    assert cod != 0, dosar
    scrie(f"rau/{dosar}", f)
    print(dosar, repr(cod)[:110])

(OS / "tests/desface").mkdir(parents=True, exist_ok=True)
(OS / "tests/desface/SUME.txt").write_text("\n".join(sume) + "\n", encoding="utf-8")
