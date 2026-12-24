# e25-sim-b, SIM-7: antrenarea brațelor (a) și (c). Copiat de la echipa-25/e25-cercetas/proba-d/antreneaza_d.py (la cererea
# centrului) și schimbat: lumea cu oamenii de reglaj (genereaza7.py); (a) = o biografie pentru TOȚI oamenii (învățare,
# probă, reglaj) + întrebările jumătății „învățare”; (c) = la fel, dar DOAR biografiile jumătății „învățare” (oamenii de
# probă și de reglaj nu apar deloc la antrenare); modelul de la capăt se păstrează LOCAL (nu în hub), pentru memorie.
#   python3 sim7_antr.py --brat a|c --samanta 1 --pasi-pre 7200 --pasi-qa 1200 --bucata 1800 --stare S.pt --model M.pt --iesire R.json
# --- mai jos, codul cercetașului, cu schimbările marcate „SIM-7” ---
# e25-cercetas, proba D: un braț. SIMULARE pe procesor, model mic 4 × 256, motorul comun (e25-sim-a/cod/model.py, bpe.py).
#   python3 antreneaza_d.py --brat a|b|c --samanta 1 --pasi-pre 3000 --pasi-qa 600 --iesire rez/a1.json
# (a) o biografie pe om, apoi întrebările jumătății „învățare”; (b) 5 biografii pe om, ordinea amestecată, apoi aceleași
# întrebări; (c) o biografie + întrebările amestecate în pregătire, fără pasul separat. Toate brațele: aceiași pași totali,
# același lot (16 × 128), deci același număr de poziții de simbol. Nota: întrebările celeilalte jumătăți, potrivire exactă.
import argparse, json, math, os, random, sys, time
import torch
import torch.nn.functional as F

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from model import Model, optimizator  # noqa: E402
import bpe  # noqa: E402

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True, choices=["a", "c"])
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--pasi-pre", type=int, default=3000)
p.add_argument("--pasi-qa", type=int, default=600)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--lr-qa", type=float, default=3e-4)
p.add_argument("--vocab", type=int, default=4096)
p.add_argument("--date", default="/home/claude/sim7-date")
p.add_argument("--model", required=True, help="SIM-7: unde se păstrează modelul de la capăt (local)")
p.add_argument("--fire", type=int, default=2)
p.add_argument("--iesire", required=True)
p.add_argument("--bucata", type=int, default=0, help="(runda a doua) câți pași de pregătire într-o bucată; 0 = tot")
p.add_argument("--stare", default="", help="(runda a doua) fișierul local cu starea între bucăți (nu intră în hub)")
a = p.parse_args()
torch.set_num_threads(a.fire)
torch.manual_seed(a.samanta)
R = random.Random(a.samanta)
FER = 128
t0 = time.time()

lume = json.load(open(os.path.join(a.date, "lume.json")))
# vocabularul: o singură dată, din tot textul lumii, același pentru toate brațele
cale_v = os.path.join(a.date, f"contopiri-{a.vocab}.json")
if not os.path.exists(cale_v):
    nv = lume["n_vechi"]   # SIM-7: vocabularul din lumea veche, ca la cercetaș (oamenii de reglaj nu-l schimbă)
    tot = "\n".join(lume["bio1"][:nv] + [b for bs in lume["bio5"] for b in bs] +
                    [q["q"] + q["r"] for qs in lume["qa"][:nv] for q in qs])
    json.dump(bpe.antreneaza(tot, a.vocab), open(cale_v, "w"))
cod = bpe.Codor(json.load(open(cale_v)))
NL = cod.codeaza("\n")
assert NL == [10]
V = 256 + len(cod.rang)

inv, prb, rgl = lume["invatare"], lume["proba"], lume["reglaj"]
# SIM-7: (a) biografiile tuturor (2.200); (c) doar ale jumătății „învățare”
bios = [cod.codeaza(b) for b in lume["bio1"]] if a.brat == "a" else [cod.codeaza(lume["bio1"][i]) for i in inv]


def qa_intrare(q):
    iq, ir = cod.codeaza(q["q"]), cod.codeaza(q["r"]) + NL
    return iq, ir


qa_inv = [qa_intrare(q) for i in inv for q in lume["qa"][i]]


def flux_pre():
    """Ferestre de 129 de simboluri dintr-un șir: intrările amestecate la fiecare trecere, legate cu „\\n”."""
    intrari = [b + NL for b in bios]
    buf, treceri = [], 0
    while True:
        R.shuffle(intrari)
        treceri += 1
        for e in intrari:
            buf.extend(e)
            while len(buf) >= FER + 1:
                yield buf[:FER + 1], treceri
                buf = buf[FER + 1:]


def flux_qa():
    """Întrebările jumătății „învățare”, câte mai multe într-o fereastră; pierderea doar pe răspuns."""
    while True:
        R.shuffle(qa_inv)
        x, m = [], []
        for iq, ir in qa_inv:
            if len(x) + len(iq) + len(ir) > FER + 1:
                yield x + [0] * (FER + 1 - len(x)), m + [0] * (FER + 1 - len(m))
                x, m = [], []
            x += iq + ir
            m += [0] * len(iq) + [1] * len(ir)


model = Model(vocab=V, d=256, straturi=4, capete=4, fereastra=FER)
opt = optimizator(model, a.lr)
istoric, pas_total = [], a.pasi_pre + a.pasi_qa
pasi_faza1 = a.pasi_pre
gen, treceri = flux_pre(), 0
suma, n_s = 0.0, 0
start = 0
if a.stare and os.path.exists(a.stare):
    st = torch.load(a.stare)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
    start, istoric = st["pas"], st["istoric"]
    for _ in range(start * a.lot):   # fluxul e hotărât de sămânță: îl derulăm până unde a rămas
        _, treceri = next(gen)
stop = min(pasi_faza1, start + a.bucata) if a.bucata else pasi_faza1
for pas in range(start, stop):
    lr = a.lr * min(1.0, (pas + 1) / 100) * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * pas / pasi_faza1)))
    for g in opt.param_groups:
        g["lr"] = lr
    xs = []
    for _ in range(a.lot):
        w, treceri = next(gen)
        xs.append(w)
    x = torch.tensor(xs)
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, V), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    suma += loss.item(); n_s += 1
    if (pas + 1) % 100 == 0:
        istoric.append({"faza": "pre", "pas": pas + 1, "pierdere": round(suma / n_s, 4), "treceri": treceri,
                        "sec": round(time.time() - t0, 1)})
        print(json.dumps(istoric[-1]), flush=True)
        suma, n_s = 0.0, 0

@torch.no_grad()
def memorie(oameni):
    """Paza: a ținut minte biografiile? Pe biografia văzută la pregătire (prima, la (b)), textul până la valoare
    → valoarea, aleasă lacom. Nu e extragere: e doar „a stocat faptul”. Se sare valoarea din prima propoziție
    când stă înaintea numelui (n-are de unde ști al cui e)."""
    model.eval()
    grupe, bune, tot = {}, 0, 0
    for i in oameni:
        bio = lume["bio1"][i]
        om = lume["oameni"][i]
        for t in ("data", "oras", "univ", "spec", "firma", "oras_f"):
            v = " " + om[t]
            k = bio.find(v + ".") if bio.find(v + ".") >= 0 else bio.find(v + ",")
            if k < 0 or (om["nume"] not in bio[:k]):
                continue
            ids = cod.codeaza(bio[:k])[-FER:]
            grupe.setdefault(len(ids), []).append((ids, v))
    for L, el in grupe.items():
        x = torch.tensor([ids for ids, _ in el])
        out = [[] for _ in el]
        for _ in range(12):
            nxt = model(x[:, -FER:])[:, -1].argmax(-1)
            for j, tk in enumerate(nxt.tolist()):
                out[j].append(tk)
            x = torch.cat([x, nxt[:, None]], 1)
        for j, (_, v) in enumerate(el):
            s = cod.decodeaza(out[j])
            ok = s.startswith(v) and (len(s) == len(v) or not s[len(v)].isalnum())
            bune += ok; tot += 1
    model.train()
    return {"exact": round(bune / tot, 4), "n": tot}


memorie_dupa_pregatire = memorie(prb[:500] if a.brat == "a" else inv[:500])   # SIM-7: (c) n-a văzut proba
if stop < pasi_faza1:   # bucată neterminată: starea local, memoria în hub, și gata
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "pas": stop, "istoric": istoric}, a.stare)
    json.dump({"brat": a.brat, "samanta": a.samanta, "bucata_pana_la_pas": stop, "din": pasi_faza1,
               "memorie": memorie_dupa_pregatire, "istoric": istoric, "sec_bucata": round(time.time() - t0, 1)},
              open(a.iesire.replace(".json", f"-pas{stop}.json"), "w"), indent=1)
    print(json.dumps({"bucata": stop, "memorie": memorie_dupa_pregatire}), flush=True)
    sys.exit(0)
print(json.dumps({"memorie_proba_dupa_pregatire": memorie_dupa_pregatire}), flush=True)

if True:   # SIM-7: ambele brațe au pasul de întrebări
    opt = optimizator(model, a.lr_qa)
    gq = flux_qa()
    for pas in range(a.pasi_qa):
        for g in opt.param_groups:
            g["lr"] = a.lr_qa * min(1.0, (pas + 1) / 20)
        xs, ms = zip(*[next(gq) for _ in range(a.lot)])
        x, m = torch.tensor(xs), torch.tensor(ms, dtype=torch.float32)[:, 1:]
        y = model(x[:, :-1])
        l = F.cross_entropy(y.reshape(-1, V), x[:, 1:].reshape(-1), reduction="none")
        loss = (l * m.reshape(-1)).sum() / m.sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        suma += loss.item(); n_s += 1
        if (pas + 1) % 100 == 0:
            istoric.append({"faza": "qa", "pas": a.pasi_pre + pas + 1, "pierdere_raspuns": round(suma / n_s, 4),
                            "sec": round(time.time() - t0, 1)})
            print(json.dumps(istoric[-1]), flush=True)
            suma, n_s = 0.0, 0


@torch.no_grad()
def nota(oameni):
    """Potrivire exactă: răspunsul ales lacom (argmax), până la „\\n”, cel mult 16 simboluri."""
    model.eval()
    pe_atr, bune, tot = {}, 0, 0
    grupe = {}
    for i in oameni:
        for q in lume["qa"][i]:
            iq = cod.codeaza(q["q"])
            grupe.setdefault(len(iq), []).append((iq, q))
    for L, el in grupe.items():
        for k in range(0, len(el), 256):
            bucata = el[k:k + 256]
            x = torch.tensor([iq for iq, _ in bucata])
            gata = [None] * len(bucata)
            gen_ = [[] for _ in bucata]
            for _ in range(16):
                nxt = model(x[:, -FER:])[:, -1].argmax(-1)
                for j, t in enumerate(nxt.tolist()):
                    if gata[j] is None:
                        if t == 10:
                            gata[j] = True
                        else:
                            gen_[j].append(t)
                if all(g is not None for g in gata):
                    break
                x = torch.cat([x, nxt[:, None]], 1)
            for j, (_, q) in enumerate(bucata):
                ok = gata[j] is not None and cod.decodeaza(gen_[j]).strip() == q["r"].strip()
                s = pe_atr.setdefault(q["atr"], [0, 0])
                s[0] += ok; s[1] += 1
                bune += ok; tot += 1
    model.train()
    return {"exact": round(bune / tot, 4), "pe_atribut": {k: round(v[0] / v[1], 4) for k, v in pe_atr.items()}}


rez = {"brat": a.brat, "samanta": a.samanta, "pasi_pre": a.pasi_pre, "pasi_qa": a.pasi_qa, "lot": a.lot,
       "fereastra": FER, "vocab": V, "lr": a.lr, "lr_qa": a.lr_qa, "treceri_pregatire": treceri,
       "intrari_pregatire": len(bios),
       "memorie_dupa_pregatire": memorie_dupa_pregatire, "nota_proba": nota(prb), "nota_invatare": nota(inv), "nota_reglaj": nota(rgl),
       "memorie_la_capat": memorie(prb[:500] if a.brat == "a" else inv[:500]), "istoric": istoric,
       "sec_total": round(time.time() - t0, 1), "fire": a.fire, "SIMULARE": "procesor, model 4 x 256"}
print(json.dumps({k: rez[k] for k in ("brat", "samanta", "nota_proba", "nota_invatare", "sec_total")}), flush=True)
torch.save({"model": model.state_dict(), "V": V}, a.model)   # SIM-7: local, pentru memorie
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1, ensure_ascii=False)
