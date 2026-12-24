"""Runda a unsprezecea (1): datele de aur pentru `pachet_kronos::a2` din unealta Kronos `unelte/pachet_os_a2.py`.

Rulare (Python 3.13 + numpy; unealta importă și torch, prin `pachet_os`):
    python3 -I valori_a2.py <clona cyberspace> <dosarul e25-pachete> <dosar gol>
Lucrează pe o COPIE a clonei (în <dosar gol>/clona): pachetele vechi (cele S219 mici din
`pachet_kronos/tests/aur/pachet_intreg/pachete/`, făcute de uneltele Kronos) se pun în copia/lucru/pachet_os/…, ca
unealta să scrie căile relative ca la ea acasă; un caz e în afara depozitului (cale absolută).
Scrie `pachet_kronos/tests/aur/a2/`: `cazuri.json`, starturile KGR1 (`intrari/`), dosarele scrise de unealtă și
rapoartele lui `verifica` (stdout exact) pe pachetul bun și pe stricări.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

clona, hub_e25, gol = (Path(x).resolve() for x in sys.argv[1:4])
AUR = hub_e25 / "pachet_kronos" / "tests" / "aur"
OUT = AUR / "a2"
if OUT.exists():
    shutil.rmtree(OUT)
(OUT / "intrari").mkdir(parents=True)

copie = gol / "clona"
if copie.exists():
    shutil.rmtree(copie)
shutil.copytree(clona, copie, ignore=shutil.ignore_patterns(".git"))
sys.path.insert(0, str(copie))
from unelte import exporta_greutati as eg  # noqa: E402
from unelte import pachet_os as po  # noqa: E402

UNEALTA = copie / "unelte" / "pachet_os_a2.py"


def ruleaza(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", str(UNEALTA), *args], cwd=copie, capture_output=True, text=True)


# --- starturile KGR1 ----------------------------------------------------------------------------------------------
def chei(n_emb: int = 32, setari: bool = True) -> dict:
    c = {"arhitectura": "gpt", "fel": "f32", "n_straturi": 1, "n_capete": 2, "n_emb": n_emb, "context": 16,
         "vocabular": 32, "cap_legat": 1}
    if setari:
        c["kronos.setari"] = json.dumps({"straturi": 1, "n_emb": n_emb}, ensure_ascii=False)
    c["kronos.sursa"] = "proba e25-pachete (numere aleatoare, nu un model)"
    c["rata"] = 0.0006
    return c


def tensori(samanta: int, n_emb: int = 32) -> dict:
    g = np.random.default_rng(samanta)
    return {"emb_token.weight": g.standard_normal((32, n_emb)).astype(np.float32),
            "straturi.0.ln.weight": g.standard_normal((n_emb,)).astype(np.float32),
            "straturi.0.atentie.weight": g.standard_normal((n_emb, 32)).astype(np.float32),
            "ln_f.bias": g.standard_normal((n_emb,)).astype(np.float32)}


I = OUT / "intrari"
eg.scrie(I / "start_bun.kgr", chei(), tensori(1))
eg.scrie(I / "start_vechi.kgr", chei(), tensori(2))
eg.scrie(I / "start_alta_forma.kgr", chei(64), tensori(3, 64))
t = tensori(4)
t["straturi.0.ln.weight"][5] = np.nan
eg.scrie(I / "start_nan.kgr", chei(), t)
t = tensori(5)
t["straturi.0.atentie.weight"] = eg.cuantizeaza_q8(t["straturi.0.atentie.weight"])
eg.scrie(I / "start_q8.kgr", chei(), t)
eg.scrie(I / "start_fara_cheie.kgr", chei(setari=False), tensori(6))
t = tensori(7)
t = {k: t[k] for k in ["straturi.0.ln.weight", "emb_token.weight", "straturi.0.atentie.weight", "ln_f.bias"]}
eg.scrie(I / "start_alta_ordine.kgr", chei(), t)

# --- pachetele vechi ----------------------------------------------------------------------------------------------
LUCRU = copie / "lucru" / "pachet_os"
LUCRU.mkdir(parents=True, exist_ok=True)
(copie / "lucru" / "start").mkdir(parents=True, exist_ok=True)
for k in I.iterdir():
    shutil.copyfile(k, copie / "lucru" / "start" / k.name)
SURSA = AUR / "pachet_intreg" / "pachete"
for nume in ("s219_10", "s219_12_5", "s219_50"):
    shutil.copytree(SURSA / nume, LUCRU / nume)
# un pachet vechi CU start (copia lui s219_10 + start_vechi.kgr), ca la S225 → S230
shutil.copytree(SURSA / "s219_10", LUCRU / "s219_10_cu_start")
shutil.copyfile(I / "start_vechi.kgr", LUCRU / "s219_10_cu_start" / "start_f32.kgr")
AFARA = gol / "afara"
if AFARA.exists():
    shutil.rmtree(AFARA)
AFARA.mkdir()
shutil.copytree(SURSA / "s219_12_5", AFARA / "s219_12_5")


def n_ferestre(d: Path) -> int:
    return len(po.citeste_ferestre(d / "ferestre.bin")["inceputuri"])


cazuri = []


def caz(nume: str, din: str, prag: int, samanta: int, start: str | None = None, afara: bool = False) -> None:
    d = (AFARA / din) if afara else (LUCRU / din)
    din_arg = str(d) if afara else f"lucru/pachet_os/{din}"
    iesire = (AFARA / f"iesire_{nume}") if afara else (LUCRU / f"iesire_{nume}")
    args = ["reordoneaza", "--din-pachet", din_arg, "--prag", str(prag), "--samanta", str(samanta),
            "--iesire", str(iesire) if afara else f"lucru/pachet_os/iesire_{nume}"]
    start_arg = None
    if start:
        start_arg = str(copie / "lucru" / "start" / start) if afara else f"lucru/start/{start}"
        args += ["--start", start_arg]
    r = ruleaza(*args)
    c = {"nume": nume, "din": din, "prag": prag, "samanta": samanta, "start": start, "n": n_ferestre(d),
         "start_vechi": (d / "start_f32.kgr").exists(),
         # ce scrie unealta în rețetă despre căi (pa._rel / Path.as_posix), ca testul Rust să dea aceleași texte
         "din_rel": din_arg, "start_din": start_arg,
         "forma_ca_la": (str(d / "start_f32.kgr") if afara else f"{din_arg}/start_f32.kgr"),
         "cod": r.returncode}
    if r.returncode == 0:
        shutil.copytree(iesire, OUT / nume)
        rap = json.loads(r.stdout)
        rap.pop("secunde")
        c["raport"] = rap
    else:
        c["eroare"] = r.stderr.strip().splitlines()[-1]
    cazuri.append(c)


n10, n12, n50 = n_ferestre(LUCRU / "s219_10"), n_ferestre(LUCRU / "s219_12_5"), n_ferestre(LUCRU / "s219_50")
caz("jumatate", "s219_10", n10 // 2, 2230)
caz("prag_1", "s219_12_5", 1, 7)
caz("prag_n_1", "s219_50", n50 - 1, 2230, "start_bun.kgr")
caz("cu_start_vechi", "s219_10_cu_start", 300, 2230, "start_bun.kgr")
caz("pastreaza_start", "s219_10_cu_start", 123, 99)
caz("samanta_mare", "s219_50", n50 // 3, 2 ** 40 + 17)
caz("samanta_negativa", "s219_50", n50 // 3, -2230)
caz("afara", "s219_12_5", n12 - 7, 2230, "start_bun.kgr", afara=True)
# refuzuri
caz("refuz_prag_0", "s219_10", 0, 2230)
caz("refuz_prag_n", "s219_10", n10, 2230)
caz("refuz_alta_forma", "s219_10_cu_start", 300, 2230, "start_alta_forma.kgr")
caz("refuz_fara_cheie", "s219_10_cu_start", 300, 2230, "start_fara_cheie.kgr")
caz("refuz_alta_ordine", "s219_10_cu_start", 300, 2230, "start_alta_ordine.kgr")
caz("refuz_nan", "s219_10", 300, 2230, "start_nan.kgr")
caz("refuz_q8", "s219_10", 300, 2230, "start_q8.kgr")

# --- verifica: pachetul bun și stricările ------------------------------------------------------------------------
V = OUT / "verifica"
V.mkdir()
verificari = []


def strica(baza: str, nume: str, fn) -> str:
    d = gol / "stricate" / nume
    if d.exists():
        shutil.rmtree(d)
    shutil.copytree(LUCRU / f"iesire_{baza}", d)
    if fn:
        fn(d)
    return str(d)


def ver(nume: str, baza: str, din: str, prag: int, samanta: int, vazute: int | None = None, fn=None) -> None:
    d = strica(baza, nume, fn)
    args = ["verifica", "--pachet", d, "--din-pachet", f"lucru/pachet_os/{din}", "--prag", str(prag),
            "--samanta", str(samanta)]
    if vazute is not None:
        args += ["--vazute", str(vazute)]
    r = ruleaza(*args)
    (V / f"{nume}.json").write_text(r.stdout, encoding="utf-8")
    verificari.append({"nume": nume, "baza": baza, "din": din, "prag": prag, "samanta": samanta, "vazute": vazute,
                       "cod": r.returncode, "eroare": r.stderr.strip().splitlines()[-1] if r.stderr.strip() else None})


def fereastra(d: Path) -> None:
    f = po.citeste_ferestre(d / "ferestre.bin")
    f["inceputuri"][0] += 1
    po.scrie_ferestre(d / "ferestre.bin", f["inceputuri"], f["grupa"], f["pasi"], f["adunare"], f["lot"],
                      f["context"], f["k"], f["grupe"])


def schimb(d: Path) -> None:
    f = po.citeste_ferestre(d / "ferestre.bin")
    p, g = f["inceputuri"].copy(), f["grupa"].copy()
    p[[0, 1]], g[[0, 1]] = p[[1, 0]], g[[1, 0]]
    po.scrie_ferestre(d / "ferestre.bin", p, g, f["pasi"], f["adunare"], f["lot"], f["context"], f["k"], f["grupe"])


def grupa_redenumita(d: Path) -> None:
    f = po.citeste_ferestre(d / "ferestre.bin")
    nume = list(f["grupe"])
    nume[-1] = nume[-1] + "_x"
    po.scrie_ferestre(d / "ferestre.bin", f["inceputuri"], f["grupa"], f["pasi"], f["adunare"], f["lot"],
                      f["context"], f["k"], nume)


def index_schimbat(d: Path) -> None:
    (d / "index.json").write_bytes((d / "index.json").read_bytes() + b" ")


def cheie_in_plus(d: Path) -> None:
    t = (d / "reteta.json").read_bytes()
    (d / "reteta.json").write_bytes(t.replace(b"{\n", b'{\n "x": 1,\n', 1))


def start_stricat(d: Path) -> None:
    b = bytearray((d / "start_f32.kgr").read_bytes())
    b[-1] ^= 1
    (d / "start_f32.kgr").write_bytes(bytes(b))


ver("bun", "jumatate", "s219_10", n10 // 2, 2230)
ver("bun_vazute", "jumatate", "s219_10", n10 // 2, 2230, vazute=n10 // 3)
ver("bun_vazute_peste", "jumatate", "s219_10", n10 // 2, 2230, vazute=n10 * 2)
ver("bun_prag_1", "prag_1", "s219_12_5", 1, 7, vazute=1)
ver("bun_start", "cu_start_vechi", "s219_10_cu_start", 300, 2230, vazute=200)
ver("samanta_gresita", "jumatate", "s219_10", n10 // 2, 2231)
ver("prag_gresit", "jumatate", "s219_10", n10 // 2 + 1, 2230)
ver("fereastra", "jumatate", "s219_10", n10 // 2, 2230, fn=fereastra)
ver("schimb", "jumatate", "s219_10", n10 // 2, 2230, fn=schimb)
ver("grupa_redenumita", "jumatate", "s219_10", n10 // 2, 2230, fn=grupa_redenumita)
ver("index", "jumatate", "s219_10", n10 // 2, 2230, fn=index_schimbat)
ver("cheie", "jumatate", "s219_10", n10 // 2, 2230, fn=cheie_in_plus)
ver("start_stricat", "cu_start_vechi", "s219_10_cu_start", 300, 2230, fn=start_stricat)

(OUT / "cazuri.json").write_text(json.dumps({"reordoneaza": cazuri, "verifica": verificari}, ensure_ascii=False,
                                            indent=1) + "\n", encoding="utf-8")
print(json.dumps({"cazuri": len(cazuri), "bune": sum(c["cod"] == 0 for c in cazuri),
                  "verificari": [(v["nume"], v["cod"]) for v in verificari]}, ensure_ascii=False))

# --- round(x, 4) din Python, pe numere ca ale lui `parti` (procente și diferențe) și pe cazurile de la jumătate --------
import random as _r  # noqa: E402
g = _r.Random(11)
xs = [100.0 * g.randrange(0, 5000) / g.randrange(1, 5000) for _ in range(1500)]
xs += [a - b for a, b in zip(xs[:500], xs[500:1000])]
xs += [k / 2 ** e for k in range(1, 400, 3) for e in (5, 6, 7, 8, 9)] + [-k / 32 for k in range(1, 200)]
xs += [0.00005, 0.00015, 99.99995, 1e-9, -1e-9, 0.0, 12345.67885]
(OUT / "round.txt").write_text("".join(f"{x!r} {round(x, 4)!r}\n" for x in xs), encoding="utf-8")
