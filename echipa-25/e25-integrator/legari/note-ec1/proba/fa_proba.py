"""e25-integrator: dosarul de probă al comenzii `kronos --note-ec1` și referința lui, făcută cu unealta Kronos ADEVĂRATĂ.

1. Face un dosar EC-1 mic, cu texte fără sens (silabe la întâmplare, random.Random(2512)) — nu sunt întrebări de examen și nu
   sunt date de antrenare; cheile se iau din ce scrie modelul mic, ca nota să aibă și răspunsuri bune, și greșite.
2. Pune în dosar o copie a codului Kronos (`unelte/`, `module/`, `kronos/`, neschimbat) și modelul mic (KGR1) ca `model.pt`, apoi
   rulează comanda lor: `unelte/examen_ec1.py noteaza --model … --dispozitiv cpu --iesire …`. Nimic nu e înlocuit.
3. Scrie dosarul (fără cod și fără model) în <iesire>/date, iar raportul și cele 20 în <iesire>/referinta.json / referinta_20.md.

    python3.12 fa_proba.py <clona Kronos> <model.kgr> <iesire> [--lista-mare]      (cere torch, pe procesor)
`--lista-mare`: lista de cuvinte are atâtea rânduri câte are cea adevărată (615.020) și tokenizerul e cel al modelului: proba de memorie.
"""
import json
import random
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KRONOS, KGR, IESIRE = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
MARE = "--lista-mare" in sys.argv
N1, N2, N3, N4, N5 = 15, 16, 8, 12, 18
rng = random.Random(2512)
NUME = KGR.stem

rad = Path(tempfile.mkdtemp(prefix="ec1_"))
for d in ("unelte", "module", "kronos"):
    shutil.copytree(KRONOS / d, rad / d)
sys.path.insert(0, str(rad))
import torch  # noqa: E402

from unelte import examen_calcule, examen_ec1 as ec, exporta_greutati as eg, ortografie_ro, romana_raspunsuri  # noqa: E402

# --- modelul mic: KGR1 -> model.pt (Q8_0 desfăcut în F32, ca în motor) ------------------------------------------------------
chei, tensori = eg.citeste(KGR)
stare = {n: torch.from_numpy((t.desfa() if isinstance(t, eg.TensorQ8) else t).copy()) for n, t in tensori.items()}
stare["cap.weight"] = stare["emb_token.weight"]
model_pt = rad / "lucru/os" / NUME / "model.pt"
model_pt.parent.mkdir(parents=True)
torch.save({"setari": {k: int(chei[k]) for k in ("n_straturi", "n_capete", "n_emb", "context")} | {"dropout": 0.0},
            "vocabular": [], "stare": stare, "tokenizer": {"tip": "bpe", "bpe": json.loads(chei["tokenizer.bpe"])}}, model_pt)
model, _, _ = ec.incarca(str(model_pt), "cpu")

# --- textele fără sens ------------------------------------------------------------------------------------------------------
SILABE = "ba ce di fo gu lă mâ nî ră șa ți vo zu pe tri clo stră 7 12 1.204 „x” é".split()


def cuvant():
    return "".join(rng.choice(SILABE) for _ in range(rng.randint(1, 3)))


def rand(a, b):
    s = " ".join(cuvant() for _ in range(rng.randint(a, b)))
    return s + rng.choice(["", ".", "?", " |", " \\", "\u00a0"])


def scrie(cale, text):
    (rad / cale).parent.mkdir(parents=True, exist_ok=True)
    (rad / cale).write_bytes(text.encode("utf-8"))


from module.model_conversatie import intrebarea  # noqa: E402

FEL_N1 = ["chat_fapt", "chat_social", "chat_dialog", "chat_calcul", "text"]
conv = []
for i in range(N1):
    prompt = intrebarea(rand(1, 6), rng.choice(["", rand(3, 30)]))  # unele trec de contextul modelului mic
    conv.append({"id": f"c{i}", "fel": FEL_N1[i % 5], "prompt": prompt, "raspuns": rng.choice(["", " "]) + rand(1, 5) + rng.choice(["", "\n"])})


def spus(prompt, n):
    return examen_calcule.taie(ec.completeaza_rand(model, prompt, n))


def cuvant_din(r):
    c = [x for x in romana_raspunsuri.norm(r).split(" ") if x]
    return rng.choice(c) if c and rng.random() < 0.6 else cuvant()


CUV = {"k1": [cuvant(), cuvant()], "k2": [cuvant()]}
chat = []
for i in range(N2):
    q, parte = rand(1, 9), "aaabbc"[i % 6]
    p = {"id": f"chat_{i:03d}", "parte": parte, "categorie": rng.choice(["k1", "k2"]), "intrebare": q}
    r = spus(intrebarea(q), 80)
    if parte == "a":
        p["cheie"] = cuvant_din(r)
    elif rng.random() < 0.5:
        CUV[p["categorie"]].append(cuvant_din(r))
    chat.append(p)


def calcul(i, q):
    n = [x for x in examen_calcule.numere_din(spus(intrebarea(q), 80)) if isinstance(x, int) and x < 10**9]
    r = n[-1] if n and i % 3 else rng.randint(2, 900)
    return {"a": n[0] if len(n) > 1 else rng.randint(1, r + 1), "b": rng.randint(1, 50), "rezultat": r}


calc = []
for i in range(N3):
    q = rand(1, 5)
    calc.append({"id": f"calc_{i:03d}", "operatie": rng.choice(["inmultire", "adunare", "scadere"]),
                 "formulare": rng.choice(["noua", "generator"]), **calcul(i, q), "intrebare": q})
CUV4, form = {"s1": [cuvant()], "s2": [cuvant()]}, []
for i in range(N4):
    q = rand(1, 7)
    if i % 2:
        form.append({"id": f"form_{i:03d}", "parte": "calcul", "categorie": "adunare", **calcul(i, q), "intrebare": q})
    else:
        c = rng.choice(["s1", "s2"])
        CUV4[c].append(cuvant_din(spus(intrebarea(q), 80)))
        form.append({"id": f"form_{i:03d}", "parte": "social", "categorie": c, "intrebare": q})
FEL_R1 = ["text", "nu_scrie", "da_nu", "conversatie", "instr_propozitie", "instr_numar", "instr_da_nu", "instr_nu_scrie", "instr_an"]
r1, cunoscute = [], {}

class Tot:
    """Orice cuvânt e cunoscut: caută prompturi la care răspunsul ar putea trece de „limbă curată”."""

    def __contains__(self, _):
        return True


for i in range(N5):
    for _ in range(1 if i % 3 == 0 else 300):
        prompt = intrebarea(rand(1, 6), rng.choice(["", rand(2, 20)]))
        r = spus(prompt, 64)
        if romana_raspunsuri.nota_limba({"raspuns": "a b", "prompt": prompt}, r, Tot(), set()):
            break
    p = {"id": f"r{i}", "fel": FEL_R1[i % 9], "prompt": prompt, "raspuns": rand(1, 6), "cheie": [cuvant_din(r)],
         "subiect": rng.choice(["", None, cuvant_din(r), rand(1, 3)])}
    if p["fel"] == "instr_numar":
        n = [x for x in romana_raspunsuri.numere(r) if x is not None]
        p["numar"] = rng.choice(n) if n else 1204
    r1.append(p)
    # lista de cuvinte: cam toate cuvintele unor răspunsuri, unele cu o formă cu diacritice de 20 de ori mai deasă
    for x in romana_raspunsuri._CUVANT.findall(r) if i % 3 else []:
        x = x.lower().strip("'’-")
        cunoscute[x] = rng.randint(1, 9)
        if rng.random() < 0.1 and "a" in x:
            cunoscute[x.replace("a", "ă", 1)] = cunoscute[x] * rng.choice([19, 20, 21])
if MARE:  # câte rânduri are lista adevărată; litere la întâmplare, deci multe sunt și bucăți ale răspunsurilor
    while len(cunoscute) < 615_020:
        cunoscute["".join(rng.choice("aăâbcdeghiîlmnoprsștțuv") for _ in range(rng.randint(2, 12)))] = rng.randint(1, 5000)
else:
    for _ in range(60):
        cunoscute[cuvant()] = rng.randint(1, 99)

J = lambda x: json.dumps(x, ensure_ascii=False, indent=1)  # noqa: E731
JL = lambda l: "".join(json.dumps(p, ensure_ascii=False) + "\n" for p in l)  # noqa: E731
scrie(ec.SET, JL(conv))
scrie(ec.EXAMEN_CHAT, J({"cuvinte_cheie": CUV, "perechi": chat}))
scrie(ec.EXAMEN_CALCULE, J({"perechi": calc}))
scrie(ec.EXAMEN_FORMULARI, J({"cuvinte_cheie": CUV4, "perechi": form}))
scrie(ec.SET_R1, JL(r1))
# proba mică: alt tokenizer decât al modelului (mic, și comanda trebuie s-o spună); unealta Kronos îi verifică doar suma
scrie(ec.TOKENIZER, json.dumps(json.loads(chei["tokenizer.bpe"]) if MARE else {"versiune": 2, "reguli": "ws", "imbinari": [], "speciale": []}))
scrie(ortografie_ro.LISTA, "".join(f"{c}\t{n}\n" for c, n in sorted(cunoscute.items())))
scrie(ec.MANIFEST, J({"nume": "EC-1 proba OS (texte fara sens)", "fisiere": ec.sume_manifest(rad)}))
scrie(ortografie_ro.LISTA + ".sha256", ec.sha256(rad / ortografie_ro.LISTA) + "\n")

shutil.rmtree(IESIRE, ignore_errors=True)
(IESIRE / "date").mkdir(parents=True)
for f in (ec.SET, ec.EXAMEN_CHAT, ec.EXAMEN_CALCULE, ec.EXAMEN_FORMULARI, ec.SET_R1, ec.TOKENIZER, ec.MANIFEST, ortografie_ro.LISTA,
          ortografie_ro.LISTA + ".sha256"):
    (IESIRE / "date" / f).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(rad / f, IESIRE / "date" / f)
subprocess.run([sys.executable, "-X", "utf8", "unelte/examen_ec1.py", "noteaza", "--model", str(model_pt), "--dispozitiv", "cpu",
                "--iesire", str(IESIRE / "referinta.json")], cwd=rad, check=True)
shutil.copy(rad / ec.DOSAR / f"20_raspunsuri_{NUME}.md", IESIRE / "referinta_20.md")
shutil.rmtree(rad)
