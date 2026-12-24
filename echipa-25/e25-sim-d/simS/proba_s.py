# e25-sim-d, SIM-S (proba de înlocuire): răspunsurile modelelor mele mici, alese lacom, apoi M cu ciornele din text.
# Scris de noi. Modelele se iau din rulările SIM-D / SIM-A (greutățile stau local, nu în hub):
#   python3 proba_s.py dialog --model /home/claude/simD-date/model-a1.pt --iesire rezultate/dialog.json
#   python3 proba_s.py wiki   --model /home/claude/simA-date/model-adamw1.pt --iesire rezultate/wiki.json
# dialog: modelul SIM-D (a1) răspunde la cele 6.000 de întrebări ale oamenilor nevăzuți la întrebări (până la „\n”, cel
#         mult 16 simboluri); rezerva = tot textul lui de învățare (biografiile + întrebările-răspuns ale jumătății „învățare”).
# wiki:   modelul SIM-A (AdamW, sămânța 1) continuă 200 de începuturi de 32 de simboluri din textul ținut deoparte, câte
#         80 de simboluri (ca regula de notare: lacom, 80); rezerva = textul lui de antrenare (16 MB, 4,1 mil. simboluri).
import argparse, json, os, sys, time
import numpy as np
import torch
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "cod"))
sys.path.insert(0, AICI)
from model import Model  # noqa: E402
import bpe  # noqa: E402
import ciorne  # noqa: E402

p = argparse.ArgumentParser()
p.add_argument("fel", choices=["dialog", "wiki"])
p.add_argument("--model", required=True)
p.add_argument("--iesire", required=True)
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)
FER = 128
t0 = time.time()


@torch.no_grad()
def lacom(model, intrari, maxim, stop=None):
    """Răspunsurile alese lacom (argmax), în grupe de aceeași lungime."""
    model.eval()
    out = [None] * len(intrari)
    grupe = {}
    for i, x in enumerate(intrari):
        grupe.setdefault(len(x), []).append(i)
    for L, ii in grupe.items():
        for k in range(0, len(ii), 128):
            b = ii[k:k + 128]
            x = torch.tensor([intrari[i] for i in b])
            gen = [[] for _ in b]
            gata = [False] * len(b)
            for _ in range(maxim):
                nxt = model(x[:, -FER:])[:, -1].argmax(-1)
                for j, t in enumerate(nxt.tolist()):
                    if not gata[j]:
                        gen[j].append(t)
                        if stop is not None and t == stop:
                            gata[j] = True
                if all(gata):
                    break
                x = torch.cat([x, nxt[:, None]], 1)
            for j, i in enumerate(b):
                out[i] = gen[j]
    return out


if a.fel == "dialog":
    D = "/home/claude/simD-date"
    lume = json.load(open(os.path.join(D, "lume.json")))
    cod = bpe.Codor(json.load(open(os.path.join(D, "contopiri-4096.json"))))
    V = 256 + len(cod.rang)
    NL = cod.codeaza("\n")
    model = Model(vocab=V, d=256, straturi=4, capete=4, fereastra=FER)
    model.load_state_dict(torch.load(a.model))
    # rezerva: tot textul de învățare al modelului SIM-D, în ordinea din lume (biografiile, apoi întrebările-răspuns)
    rez_s = []
    for b in lume["bio1"]:
        rez_s += cod.codeaza(b) + NL
    for i in lume["invatare"]:
        for q in lume["qa"][i]:
            rez_s += cod.codeaza(q["q"]) + cod.codeaza(q["r"]) + NL
    intrari = [cod.codeaza(q["q"]) for i in lume["proba"] for q in lume["qa"][i]]
    raspunsuri = lacom(model, intrari, 16, stop=10)
    adevarate = [q["r"].strip() for i in lume["proba"] for q in lume["qa"][i]]
    corecte = sum(cod.decodeaza([t for t in r if t != 10]).strip() == v for r, v in zip(raspunsuri, adevarate))
    info = {"intrebari": len(intrari), "corecte_exact": corecte}
else:
    D = "/home/claude/simA-date"
    cod = bpe.Codor(json.load(open(os.path.join(D, "contopiri.json"))))
    V = 256 + len(cod.rang)
    model = Model(vocab=V, d=256, straturi=4, capete=4, fereastra=FER)
    model.load_state_dict(torch.load(a.model))
    rez_s = np.fromfile(os.path.join(D, "antr.bin"), dtype=np.uint16).astype(np.int64)
    proba = np.fromfile(os.path.join(D, "proba.bin"), dtype=np.uint16).astype(np.int64)
    pasul = (len(proba) - 32) // 200
    intrari = [proba[k * pasul:k * pasul + 32].tolist() for k in range(200)]
    raspunsuri = lacom(model, intrari, 80)
    info = {"inceputuri": len(intrari)}

t_gen = time.time() - t0
rez = ciorne.Rezerva(rez_s)
t_idx = time.time() - t0 - t_gen
perechi = list(zip(intrari, raspunsuri))
M = ciorne.masoara(perechi, rez)
lung = [len(r) for r in raspunsuri]
out = {"fel": a.fel, "model": os.path.basename(a.model), "rezerva_simboluri": int(len(rez.s)), **info,
       "simboluri_de_raspuns": int(sum(lung)), "lungimea_medie": round(float(np.mean(lung)), 2), "M": M,
       "exemple": [cod.decodeaza(list(intrari[i][-12:])) + " ‖ " + cod.decodeaza(raspunsuri[i]) for i in (0, 1, 2, 3)],
       "sec_generare": round(t_gen, 1), "sec_index": round(t_idx, 1), "sec_total": round(time.time() - t0, 1),
       "MASURARE": "procesor; text al modelului mic (proba de înlocuire), nu al lui Kronos"}
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(out, open(a.iesire, "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: out[k] for k in ("fel", "M", "simboluri_de_raspuns", "sec_total")}, ensure_ascii=False))
