"""Runda a treisprezecea, veriga C4: proba de aur pentru `pachet_kronos::c4` (unealta `unelte/s217_conversatie_pas.py
curata`, Kronos `7f95261`, rulată NESCHIMBATĂ, într-un dosar de lucru făcut aici, cu `unelte/` și `module/` din clona
Kronos).

Intrarea e făcută din sursă, fără niciun text scris de mână: sursa = ieșirea C3 a variantei „gol” a probei (șabloanele
uneltei Kronos; `cargo run --example c4_sursa`), plus `sursa_adaos.jsonl` (o înregistrare cu „qwen”); cele 1.500 „ținute
deoparte”, „examenele”, „R1” și sursa exclusă = bucăți luate din înregistrările sursei (cu `random.Random(2417)`), ca
fiecare motiv al uneltei să fie atins. Nu e niciun examen adevărat aici.

Două variante: „curat” (unealta merge până la capăt: `curatare.json`) și „oprit” (o înregistrare ținută deoparte se
potrivește doar peste granița a două texte păstrate: unealta se oprește la căutarea pe text, cod 1).

    python3.12 -I valori_c4.py <clona cyberspace> <rădăcina hub-ului> <c3_gol.jsonl> <dosar de lucru nou>
Scrie în ../pachet_kronos/tests/aur/c4/.
"""
import json
import random
import shutil
import struct
import subprocess
import sys
from pathlib import Path

KRONOS = Path(sys.argv[1]).resolve()
HUB = Path(sys.argv[2]).resolve()
SURSA = Path(sys.argv[3]).resolve()
LUCRU = Path(sys.argv[4]).resolve()
AUR = Path(__file__).resolve().parent.parent / "pachet_kronos/tests/aur/c4"
SFARSIT = "\n<|endoftext|>\n"


def text_kgr1(cale, cheie):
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


def dumps(x):
    return json.dumps(x, ensure_ascii=False)


def fragment(rng, t, n):
    w = t.split()
    if len(w) < n:
        return None
    i = rng.randrange(len(w) - n + 1)
    return " ".join(w[i:i + n])


randuri = [r for r in SURSA.read_bytes().decode("utf-8").splitlines() if r.strip()]
perechi = [json.loads(r) for r in randuri]
rng = random.Random(2417)
idx = list(range(len(perechi)))
rng.shuffle(idx)
cursor = iter(idx)


def urmatorul(cond=lambda p: True):
    for i in cursor:
        if cond(perechi[i]):
            return i
    raise SystemExit("prea puține înregistrări")


tinut = []
for _ in range(1400):  # copii identice
    tinut.append(randuri[urmatorul()])
for k in range(50):  # aceeași întrebare și același răspuns, alt rând (alt id)
    p = dict(perechi[urmatorul()])
    p["id"] = f"tinut_{k:04d}"
    tinut.append(dumps(p))
for k in range(50):  # răspunsul tăiat: subșir din textul înregistrării
    p = dict(perechi[urmatorul(lambda p: len(p["raspuns"].split()) >= 4)])
    w = p["raspuns"].split()
    p["raspuns"] = " ".join(w[:len(w) // 2])
    p["id"] = f"tinut_t{k:04d}"
    tinut.append(dumps(p))


def examen(n, camp):
    out = []
    for _ in range(n):
        p = perechi[urmatorul(lambda p: len((p.get(camp) or "").split()) >= 8)]
        f1 = fragment(rng, p[camp], 6 + rng.randrange(3))
        out.append({"intrebare": f1, "variante": ["un", {"x": "doi trei"}], "n": 5})
    return out


ex_chat = examen(15, "intrebare")
ex_calc = examen(15, "intrebare")
ex_form = examen(10, "raspuns") + [ex_chat[0]]  # și una comună cu examen_chat: ordinea examenelor contează
r1 = []
for _ in range(15):
    a = perechi[urmatorul(lambda p: len(p["intrebare"].split()) >= 8)]
    b = perechi[urmatorul(lambda p: len(p["raspuns"].split()) >= 8)]
    r1.append({"intrebare": fragment(rng, a["intrebare"], 7), "raspuns": fragment(rng, b["raspuns"], 7), "text": ""})
traduceri = []
for k in range(12):
    p = perechi[urmatorul(lambda p: len(p["raspuns"].strip()) >= 20)]
    t = p["raspuns"].strip()
    traduceri.append({"ro": ("  " + t + " ") if k % 3 == 0 else t, "en": "scurt"})
p = perechi[urmatorul(lambda p: 0 < len(p["raspuns"].strip()) < 20)]
traduceri.append({"ro": p["raspuns"].strip()})  # sub 20 de litere: nu intră
q = dict(perechi[0])
q["id"] = "proba_qwen"
q["intrebare"] = q["intrebare"] + " (rând de probă)"
q["prompt"] = "Întrebare: " + q["intrebare"] + "\nRăspuns:"
q["sursa"] = "Qwen"
adaos = [dumps(q)]


def scrie_tot(radacina, tinut_randuri):
    if radacina.exists():
        shutil.rmtree(radacina)
    (radacina / "lucru/conversatie_chat6").mkdir(parents=True)
    (radacina / "docs/conversatie/ec1").mkdir(parents=True)
    (radacina / "lucru/romana_raspunsuri").mkdir(parents=True)
    (radacina / "date/conversatie").mkdir(parents=True)
    (radacina / "date/ws").mkdir(parents=True)
    (radacina / "unelte").symlink_to(KRONOS / "unelte")
    (radacina / "module").symlink_to(KRONOS / "module")
    (radacina / "lucru/conversatie_chat6/antrenare.jsonl").write_bytes(SURSA.read_bytes() + ("\n".join(adaos) + "\n").encode())
    (radacina / "docs/conversatie/ec1/conv_tinut_deoparte.jsonl").write_text("\n".join(tinut_randuri) + "\n", encoding="utf-8")
    for nume, e in (("examen_chat", ex_chat), ("examen_calcule", ex_calc), ("examen_formulari", ex_form)):
        (radacina / f"docs/conversatie/{nume}.json").write_text(json.dumps({"perechi": e}, ensure_ascii=False, indent=1), encoding="utf-8")
    (radacina / "lucru/romana_raspunsuri/ascuns.jsonl").write_text("".join(dumps(x) + "\n" for x in r1), encoding="utf-8")
    (radacina / "date/conversatie/surse_excluse.txt").write_text("traduceri.jsonl\n", encoding="utf-8")
    (radacina / "date/conversatie/traduceri.jsonl").write_text("".join(dumps(x) + "\n" for x in traduceri), encoding="utf-8")
    (radacina / "date/ws/bpe_16384.json").write_text(text_kgr1(HUB / "integrare/kronos/vectori/mic_f32.kgr", "tokenizer.bpe"), encoding="utf-8")


def ruleaza(radacina):
    r = subprocess.run([sys.executable, "unelte/s217_conversatie_pas.py", "curata"], cwd=radacina, capture_output=True, text=True)
    return r


AUR.mkdir(parents=True, exist_ok=True)
# varianta „curat”
rad = LUCRU / "curat"
scrie_tot(rad, tinut)
r = ruleaza(rad)
print(r.stdout[-1500:], r.stderr[-1500:])
assert r.returncode == 0, r.returncode
for sursa, nume in (("docs/conversatie/ec1/conv_tinut_deoparte.jsonl", "tinut.jsonl"),
                    ("docs/conversatie/examen_chat.json", "examen_chat.json"),
                    ("docs/conversatie/examen_calcule.json", "examen_calcule.json"),
                    ("docs/conversatie/examen_formulari.json", "examen_formulari.json"),
                    ("lucru/romana_raspunsuri/ascuns.jsonl", "r1.jsonl"),
                    ("date/conversatie/surse_excluse.txt", "surse_excluse.txt"),
                    ("date/conversatie/traduceri.jsonl", "traduceri.jsonl"),
                    ("lucru/conversatie_ec1_os/curatare.json", "curatare.json")):
    shutil.copy(rad / sursa, AUR / nume)
(AUR / "sursa_adaos.jsonl").write_text("\n".join(adaos) + "\n", encoding="utf-8")

# varianta „oprit”: ultima din cele 1.500 înlocuită cu una care se potrivește doar peste granița a două texte păstrate
# (răspunsul ei = răspunsul lui a + SFARSIT + începutul promptului lui b, a și b la rând în sursă);
# se încearcă perechi la rând până când unealta se oprește (a și b au rămas amândouă păstrate și vecine).
toate = [json.loads(x) for x in (rad / "lucru/conversatie_chat6/antrenare.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
chei = {}
for p in toate:
    k = (p["prompt"], p["raspuns"].strip())
    chei[k] = chei.get(k, 0) + 1
tinut_chei = {(json.loads(x)["prompt"], json.loads(x)["raspuns"].strip()) for x in tinut}
incercari = 0
for i in range(len(toate) - 1):
    a, b = toate[i], toate[i + 1]
    ka, kb = (a["prompt"], a["raspuns"].strip()), (b["prompt"], b["raspuns"].strip())
    if ka == kb or ka in tinut_chei or kb in tinut_chei:
        continue
    peste = dict(a)
    peste["id"] = "tinut_peste"
    peste["raspuns"] = a["raspuns"].strip() + SFARSIT + b["prompt"][:12]
    tinut2 = tinut[:-1] + [dumps(peste)]
    rad2 = LUCRU / "oprit"
    scrie_tot(rad2, tinut2)
    r2 = ruleaza(rad2)
    incercari += 1
    if r2.returncode == 1:
        break
    assert incercari < 40, "n-am găsit două rânduri potrivite"
print("oprit:", r2.returncode, "după", incercari, "încercări;", r2.stdout[-800:], r2.stderr[-300:])
(AUR / "tinut_oprit_ultimul.jsonl").write_text(dumps(peste) + "\n", encoding="utf-8")
(AUR / "oprit.txt").write_text(f"cod {r2.returncode}\n" + r2.stdout, encoding="utf-8")
