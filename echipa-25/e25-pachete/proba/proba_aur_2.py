"""Proba de aur, pașii 6–8 (a doua sesiune): un text mic → pachet întreg, făcut cu uneltele lui Kronos NESCHIMBATE
(din `Adriancu91/cyberspace`), rulate pe o COPIE a clonei (clona rămâne neatinsă), ca să fie comparat cu crate-ul.

    python3.12 -I proba_aur_2.py <clona cyberspace> <rădăcina hub-ului> <dosar de lucru gol>

Ce face, în copie (unde pune și fișierele care lipsesc din depozitul public, mici și inventate: tokenizerul din cheia
`tokenizer.bpe` a `integrare/kronos/vectori/mic_f32.kgr`, o hartă, rulări „din Windows” cu `rezultat.json`):
1. textul (bucăți din documentele proiectului din hub) → `module/tokenizer_bpe.py` → tensor int16 salvat cu `torch.save`;
2. `unelte/date_bucati.py scrie` → `bucata_NNNNN.bin` + `index.json` (W2 de probă, conversația de probă, un caz int32);
3. `unelte/pachet_os.py` (uniform / cu amestec / natural, cu și fără sumele datelor; fără start: n-avem placă);
4. `unelte/pachet_os_amestec.py sir` + `pachet` (S219: drumul „mulțime” și drumul „listă” din `random.sample`).
Totul (intrări și ieșiri) se copiază în `../pachet_kronos/tests/aur/pachet_intreg/`. Pachet de PROBĂ: nu se antrenează
nimic pe el. Cere Python 3.12 cu `torch==2.14.1` (indexul CPU al PyTorch) și `numpy`.
"""
import hashlib
import json
import os
import shutil
import struct
import sys
from pathlib import Path

KRONOS = Path(sys.argv[1]).resolve()
HUB = Path(sys.argv[2]).resolve()
LUCRU = Path(sys.argv[3]).resolve()
AUR = (Path(__file__).resolve().parent / "../pachet_kronos/tests/aur/pachet_intreg").resolve()

if LUCRU.exists() and any(LUCRU.iterdir()):
    raise SystemExit(f"{LUCRU} nu e gol")
COPIE = LUCRU / "kronos"
shutil.copytree(KRONOS, COPIE, ignore=shutil.ignore_patterns(".git"))
os.chdir(COPIE)
sys.path.insert(0, str(COPIE))

import torch  # noqa: E402

from module.tokenizer_bpe import TokenizerBPE  # noqa: E402
from unelte import date_bucati as db  # noqa: E402
from unelte import laborator_date as ld  # noqa: E402
from unelte import pachet_os as po  # noqa: E402
from unelte import pachet_os_amestec as pa  # noqa: E402


def text_kgr1(cale: Path, cheie: str) -> str:
    b = cale.read_bytes()
    _, n, _ = struct.unpack_from("<IQQ", b, 4)
    p = 24
    for _ in range(n):
        (l,) = struct.unpack_from("<Q", b, p)
        k = b[p + 8:p + 8 + l].decode()
        p += 8 + l
        (f,) = struct.unpack_from("<I", b, p)
        p += 4
        if f == 3:
            (l,) = struct.unpack_from("<Q", b, p)
            v = b[p + 8:p + 8 + l].decode()
            p += 8 + l
            if k == cheie:
                return v
        else:
            p += 8
    raise SystemExit("lipsește " + cheie)


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def scrie_json(p: Path, x) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(x, ensure_ascii=False, indent=1), encoding="utf-8")


# --- 0. intrările ---------------------------------------------------------------------------------------------------
tok_text = text_kgr1(HUB / "integrare/kronos/vectori/mic_f32.kgr", "tokenizer.bpe")
(COPIE / "date/ws").mkdir(parents=True, exist_ok=True)
(COPIE / "date/ws/bpe_16384.json").write_bytes(tok_text.encode("utf-8"))
tok = TokenizerBPE.incarca("date/ws/bpe_16384.json")

text_w2 = (HUB / "integrare/kronos/PACHET_OS.md").read_text(encoding="utf-8")[:6000]
text_conv = (HUB / "integrare/kronos/format_greutati.md").read_text(encoding="utf-8")[:2500]
text_32 = (HUB / "echipa-25/REGULI.md").read_text(encoding="utf-8")[:1200]
(COPIE / "lucru/cache").mkdir(parents=True, exist_ok=True)
SIMB = {}
for nume, text, tip in [("w2", text_w2, torch.int16), ("conv", text_conv, torch.int16), ("i32", text_32, torch.int32)]:
    s = tok.codifica(text)
    SIMB[nume] = s
    torch.save(torch.tensor(s, dtype=tip), f"lucru/cache/simboluri_{nume}.pt")

# --- 1. bucățile (pasul 6) ------------------------------------------------------------------------------------------
BUCATI = [  # nume, sursa, ieșirea, mărimea, tokenizer?
    ("w2", "lucru/cache/simboluri_w2.pt", "lucru/bucati/w2_amestec_be12", 400, True),
    ("conv", "lucru/cache/simboluri_conv.pt", "lucru/bucati/conv_be12", 250, True),
    ("i32", "lucru/cache/simboluri_i32.pt", "lucru/bucati/proba_i32", 64, False),
]
for nume, sursa, iesire, marime, cu_tok in BUCATI:
    argv = ["scrie", "--sursa", sursa, "--iesire", iesire, "--marime", str(marime), "--minim-liber-gb", "0"]
    if cu_tok:
        argv += ["--tokenizer", "date/ws/bpe_16384.json"]
    assert db.main(argv) == 0
    assert db.main(["verifica", "--dosar", iesire]) == 0
N_W2 = len(SIMB["w2"])

# --- 2. harta și rulările „din Windows” (pasul 8) --------------------------------------------------------------------
c = [0, N_W2 // 5, N_W2 // 5 + 7, N_W2 // 3, N_W2 // 2, (2 * N_W2) // 3, (3 * N_W2) // 4, (7 * N_W2) // 8, N_W2]
harta = {"verificari": {"toate_ok": True}, "simboluri_total": N_W2, "grupe": {
    "en": {"intervale": [[c[0], c[1]]], "parte_reala": 0.3},
    "wiki": {"intervale": [[c[1], c[2]], [c[2], c[3]]], "parte_reala": 0.1},
    "web": {"intervale": [[c[3], c[4]]], "parte_reala": 0.15},
    "carti": {"intervale": [[c[4], c[5]]], "parte_reala": 0.1},
    "ro_alt": {"intervale": [], "parte_reala": 0},
    "cod": {"intervale": [[c[5], c[6]], [c[6], c[7]]], "parte_reala": 0.25},
    "numere": {"intervale": [[c[7], c[8]]], "parte_reala": 0.1}}}
scrie_json(COPIE / ld.HARTA, harta)
implicite = vars(ld.parser().parse_args(["--reteta", "0", "--iesire", "x"]))

RULARI = {  # numele rulării: (argumentele schimbate, pașii, pașii pe bucăți, secundele buclei)
    "P1_uniform": ({"reteta": 0, "lot": 3, "adunare": 2, "context": 16, "minute": 38.0, "rata": 1e-05}, 20, 0, 61.5),
    "P1_uniform_conf": ({"reteta": 0, "lot": 3, "adunare": 2, "context": 16, "samanta": 7, "dispozitiv": "cpu"}, 23, 0, 64.25),
    "P2_amestec": ({"reteta": 1, "k": 4, "minute_bucati": 15.2, "lot": 3, "adunare": 4, "context": 16,
                    "incalzire_minute": 1.9, "racire_minute": 9.5, "fara_r1": True, "martori": True,
                    "amestec": "en=0.4, wiki=0.1,web=0.1,carti=0.1,cod=0.2,numere=0.1"}, 40, 12, 2280.0),
    "P3_natural": ({"reteta": 1, "k": 2, "minute_bucati": 1, "lot": 4, "adunare": 3, "context": 20, "amestec": "natural",
                    "fara_examene": True, "memorie_max_gb": 7}, 11, 3, 100.0),
}
for nume, (schimbat, pasi, pasi_b, sec) in RULARI.items():
    arg = {**implicite, **schimbat, "iesire": f"lucru/laborator/{nume}"}
    # cheile într-o altă ordine decât parserul, plus una pe care unealta trebuie s-o lase deoparte
    arg = dict(sorted(arg.items(), reverse=True)) | {"cheie_veche_necunoscuta": 1}
    rez = {"argumente": arg, "versiuni": {"torch": torch.__version__, "python": "3.12.3"},
           "bucla": {"pasi": pasi, "secunde_bucla": sec,
                     "pe_faza": {"bucati": {"pasi": pasi_b}, "simboluri": {"pasi": pasi - pasi_b}}}}
    if nume == "P3_natural":
        del rez["versiuni"]
    scrie_json(COPIE / f"lucru/laborator/{nume}/rezultat.json", rez)

PACHETE = [  # nume, rularea, alte argumente pachet_os, rulările de referință
    ("uniform", "P1_uniform", [], ["P1_uniform", "P1_uniform_conf"]),
    ("amestec", "P2_amestec", ["--samanta", "4242", "--pasi", "30", "--fara-sume-date"], ["P2_amestec"]),
    ("natural", "P3_natural", [], ["lucru/laborator/P3_natural/", "P1_uniform"]),
]
for nume, rulare, extra, ref in PACHETE:
    ref = [r if "/" in r else f"lucru/laborator/{r}" for r in ref]
    argv = ["--din-rulare", f"lucru/laborator/{rulare}", "--rulari-referinta", *ref,
            "--iesire", f"lucru/pachet_os/{nume}", "--fara-start", *extra]
    assert po.main(argv) == 0

# --- 3. S219 (pasul 7) ----------------------------------------------------------------------------------------------
pa.leaga_sir([Path("lucru/bucati/w2_amestec_be12"), Path("lucru/bucati/conv_be12")], Path("lucru/bucati/w2conv"))
S219 = [  # nume, pachetul vechi, procentul, sămânța, cu sumele datelor?
    ("s219_10", "amestec", 10.0, 2219, True),
    ("s219_50", "uniform", 50.0, 5, False),
    ("s219_12_5", "natural", 12.5, -77, True),
]
for nume, vechi, procent, samanta, sume in S219:
    pa.pachet(Path(f"lucru/pachet_os/{vechi}"), Path("lucru/bucati/w2conv"), procent, samanta, None,
              Path(f"lucru/pachet_os/{nume}"), sume)
    v = pa.verifica(Path(f"lucru/pachet_os/{nume}"), Path(f"lucru/pachet_os/{vechi}"), Path("lucru/bucati/w2conv"))
    assert v["ok"], v

# --- 4. aurul -------------------------------------------------------------------------------------------------------
if AUR.exists():
    shutil.rmtree(AUR)
(AUR / "intrari").mkdir(parents=True)
for n, t in [("text_w2.txt", text_w2), ("text_conv.txt", text_conv), ("text_i32.txt", text_32)]:
    (AUR / "intrari" / n).write_bytes(t.encode("utf-8"))
shutil.copy(COPIE / ld.HARTA, AUR / "intrari/harta.json")
for nume in RULARI:
    shutil.copy(COPIE / f"lucru/laborator/{nume}/rezultat.json", AUR / f"intrari/rezultat_{nume}.json")
for d in ["lucru/bucati/w2_amestec_be12", "lucru/bucati/conv_be12", "lucru/bucati/proba_i32", "lucru/bucati/w2conv"]:
    shutil.copytree(COPIE / d, AUR / "bucati" / Path(d).name)
for nume, *_ in PACHETE + S219:
    shutil.copytree(COPIE / f"lucru/pachet_os/{nume}", AUR / "pachete" / nume)
rezumat = {"torch": torch.__version__, "python": sys.version.split()[0],
           "simboluri": {k: len(v) for k, v in SIMB.items()},
           "pt_octeti": {k: (COPIE / f"lucru/cache/simboluri_{k}.pt").stat().st_size for k in SIMB},
           "tokenizer_sha256": sha(COPIE / "date/ws/bpe_16384.json"),
           "sume": {str(p.relative_to(AUR)): sha(p) for p in sorted(AUR.rglob("*")) if p.is_file()}}
(AUR / "REZUMAT.json").write_text(json.dumps(rezumat, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({k: rezumat[k] for k in ("torch", "python", "simboluri", "pt_octeti")}, ensure_ascii=False))
