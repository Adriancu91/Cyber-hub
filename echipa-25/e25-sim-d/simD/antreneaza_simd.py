# e25-sim-d, SIM-D: conversația în răcire. SIMULARE pe procesor, model mic 4 × 256 (mașina comună, copiată în ../cod).
# Scris de noi, pornind de la scriptul probei D a cercetașului (antreneaza_d_original.py, aceeași lume fictivă).
#   python3 antreneaza_simd.py --brat a|b|c --samanta 1 --iesire rezultate/a1.json [--bucata 2400 --stare /local/st.pt]
# Toate brațele văd ACELEAȘI rânduri: 75 % biografii (o biografie pe om, ca brațul (a) al probei D) și 25 % ferestre de
# întrebări-răspuns ale jumătății „învățare” (pierderea doar pe răspuns). Lotul 16 × 128, aceiași pași totali.
#   (a) întrebările la fel în toată rularea (aceeași parte din fiecare lot);
#   (b) 1/3 din întrebări pe încălzire + palier (primii 75 % din pași), 2/3 în răcire (ultimii 25 %);
#   (c) pregătirea doar pe biografii (cu încălzire, palier și răcire proprii), apoi toate întrebările într-o etapă separată.
# Programul ratei (WSD, rețeta de azi a lui Kronos 5 / 70 / 25 %): încălzire liniară 5 %, palier, răcire liniară până la
# 0,1 × rata în ultimii 25 %. Etapa separată de la (c): optimizator nou, rata 3e-4 constantă (încălzire 20 de pași),
# exact ca etapa de întrebări din proba D.
import argparse, json, math, os, random, sys, time
import torch
import torch.nn.functional as F

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "cod"))
from model import Model, optimizator  # noqa: E402
import bpe  # noqa: E402

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True, choices=["a", "b", "c"])
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--pasi", type=int, default=4800)
p.add_argument("--q", type=float, default=0.25, help="partea de rânduri cu întrebări, pe toată rularea")
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--lr-qa", type=float, default=3e-4)
p.add_argument("--vocab", type=int, default=4096)
p.add_argument("--date", default="/home/claude/simD-date")
p.add_argument("--fire", type=int, default=2)
p.add_argument("--iesire", required=True)
p.add_argument("--bucata", type=int, default=0, help="câți pași într-o bucată; 0 = tot")
p.add_argument("--stare", default="", help="starea între bucăți (local, nu intră în hub)")
a = p.parse_args()
torch.set_num_threads(a.fire)
torch.manual_seed(a.samanta)
R = random.Random(a.samanta)
FER = 128
t0 = time.time()

lume = json.load(open(os.path.join(a.date, "lume.json")))
cale_v = os.path.join(a.date, f"contopiri-{a.vocab}.json")
if not os.path.exists(cale_v):   # același vocabular ca la proba D: din tot textul lumii
    tot = "\n".join(lume["bio1"] + [b for bs in lume["bio5"] for b in bs] +
                    [q["q"] + q["r"] for qs in lume["qa"] for q in qs])
    json.dump(bpe.antreneaza(tot, a.vocab), open(cale_v, "w"))
cod = bpe.Codor(json.load(open(cale_v)))
NL = cod.codeaza("\n")
assert NL == [10]
V = 256 + len(cod.rang)

inv, prb = lume["invatare"], lume["proba"]
bios = [cod.codeaza(b) for b in lume["bio1"]]
qa_inv = [(cod.codeaza(q["q"]), cod.codeaza(q["r"]) + NL) for i in inv for q in lume["qa"][i]]

T = a.pasi
Q_TOT = round(a.q * T * a.lot)              # rânduri de întrebări pe toată rularea (la fel la toate brațele)
T_BIO = T - round(a.q * T)                   # (c): pașii de pregătire doar pe biografii
T75 = round(0.75 * T)


def q_cum(t):
    """Câte rânduri de întrebări s-au folosit înaintea pasului t (brațele a, b)."""
    if a.brat == "a":
        return Q_TOT * t / T
    if t <= T75:
        return (Q_TOT / 3) * t / T75
    return Q_TOT / 3 + (2 * Q_TOT / 3) * (t - T75) / (T - T75)


def randuri_qa(pas):
    if a.brat == "c":
        return 0 if pas < T_BIO else a.lot
    return round(q_cum(pas + 1)) - round(q_cum(pas))


def rata(pas):
    if a.brat == "c" and pas >= T_BIO:
        return a.lr_qa * min(1.0, (pas - T_BIO + 1) / 20)
    n = T_BIO if a.brat == "c" else T
    inc, rac = round(0.05 * n), round(0.75 * n)
    if pas < inc:
        return a.lr * (pas + 1) / inc
    if pas < rac:
        return a.lr
    return a.lr * (1.0 - 0.9 * (pas - rac) / (n - rac))


def flux_bio():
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
    lista = qa_inv[:]
    treceri = 0
    while True:
        R.shuffle(lista)
        treceri += 1
        x, m = [], []
        for iq, ir in lista:
            if len(x) + len(iq) + len(ir) > FER + 1:
                yield x + [0] * (FER + 1 - len(x)), m + [0] * (FER + 1 - len(m)), treceri
                x, m = [], []
            x += iq + ir
            m += [0] * len(iq) + [1] * len(ir)


gb, gq = flux_bio(), flux_qa()
tr_bio = tr_qa = 0


def lot(pas):
    global tr_bio, tr_qa
    k = randuri_qa(pas)
    xs, ms = [], []
    for _ in range(a.lot - k):
        w, tr_bio = next(gb)
        xs.append(w); ms.append([1] * (FER + 1))
    for _ in range(k):
        w, m, tr_qa = next(gq)
        xs.append(w); ms.append(m)
    return xs, ms, k


@torch.no_grad()
def memorie(oameni):
    """Paza (ca la proba D): pe biografia văzută, textul până la valoare → valoarea, aleasă lacom."""
    model.eval()
    grupe, bune, tot = {}, 0, 0
    for i in oameni:
        bio, om = lume["bio1"][i], lume["oameni"][i]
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


@torch.no_grad()
def pierdere_text(oameni):
    """„Nota pe text”: pierderea medie (nats pe simbol și biți pe octet) pe biografiile acestor oameni, fiecare
    biografie singură în fereastră (toate au fost văzute la pregătire, la toate brațele, de același număr de ori)."""
    model.eval()
    s, n, octeti = 0.0, 0, 0
    for i in oameni:
        ids = (bios[i] + NL)[:FER + 1]
        x = torch.tensor([ids])
        y = model(x[:, :-1])
        s += F.cross_entropy(y[0], x[0, 1:], reduction="sum").item()
        n += len(ids) - 1
        octeti += len(cod.decodeaza(ids[1:]).encode("utf-8"))
    model.train()
    return {"nats_pe_simbol": round(s / n, 5), "biti_pe_octet": round(s / math.log(2) / octeti, 5), "simboluri": n}


model = Model(vocab=V, d=256, straturi=4, capete=4, fereastra=FER)
opt = optimizator(model, a.lr)
istoric, start, faza_qa_pornita = [], 0, False
if a.stare and os.path.exists(a.stare):
    st = torch.load(a.stare)
    start, istoric, faza_qa_pornita = st["pas"], st["istoric"], st["faza_qa"]
    model.load_state_dict(st["model"])
    if faza_qa_pornita:
        opt = optimizator(model, a.lr_qa)
    opt.load_state_dict(st["opt"])
    for pas in range(start):     # fluxurile țin de sămânță: le derulăm până unde a rămas
        lot(pas)
stop = min(T, start + a.bucata) if a.bucata else T
s_bio = n_bio = s_qa = n_qa = 0.0
for pas in range(start, stop):
    if a.brat == "c" and pas == T_BIO and not faza_qa_pornita:
        opt = optimizator(model, a.lr_qa)      # etapa separată: optimizator nou, ca în proba D
        faza_qa_pornita = True
    for g in opt.param_groups:
        g["lr"] = rata(pas)
    xs, ms, k = lot(pas)
    x = torch.tensor(xs)
    m = torch.tensor(ms, dtype=torch.float32)[:, 1:]
    y = model(x[:, :-1])
    l = F.cross_entropy(y.reshape(-1, V), x[:, 1:].reshape(-1), reduction="none").view(a.lot, FER)
    pe_rand = (l * m).sum(1) / m.sum(1).clamp(min=1)        # fiecare rând cântărește la fel, la toate brațele
    loss = pe_rand.mean()
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    nb = a.lot - k
    if nb:
        s_bio += pe_rand[:nb].sum().item(); n_bio += nb
    if k:
        s_qa += pe_rand[nb:].sum().item(); n_qa += k
    if a.brat == "c" and pas + 1 == T_BIO:   # adaos după c1: memoria și textul la capătul pregătirii, înaintea etapei separate
        istoric.append({"pas": pas + 1, "inaintea_etapei_separate": {"memorie": memorie(prb[:500]),
                                                                      "text": pierdere_text(prb[:500])}})
        print(json.dumps(istoric[-1]), flush=True)
    if (pas + 1) % 100 == 0:
        istoric.append({"pas": pas + 1, "rata": round(rata(pas), 6),
                        "pierdere_bio": round(s_bio / n_bio, 4) if n_bio else None,
                        "pierdere_raspuns": round(s_qa / n_qa, 4) if n_qa else None,
                        "randuri_qa_100": int(n_qa), "treceri_bio": tr_bio, "treceri_qa": tr_qa,
                        "sec": round(time.time() - t0, 1)})
        print(json.dumps(istoric[-1]), flush=True)
        s_bio = n_bio = s_qa = n_qa = 0.0


if stop < T:   # bucată neterminată: starea local, un fișier mic în hub, și gata
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "pas": stop, "istoric": istoric,
                "faza_qa": faza_qa_pornita}, a.stare)
    json.dump({"brat": a.brat, "samanta": a.samanta, "bucata_pana_la_pas": stop, "din": T,
               "memorie": memorie(prb[:500]), "istoric": istoric, "sec_bucata": round(time.time() - t0, 1)},
              open(a.iesire.replace(".json", f"-pas{stop}.json"), "w"), indent=1)
    print("bucata", stop, flush=True)
    sys.exit(0)


@torch.no_grad()
def nota(oameni):
    """Potrivire exactă, ca la proba D: răspunsul ales lacom, până la „\\n”, cel mult 16 simboluri."""
    model.eval()
    pe_atr, bune, tot, grupe = {}, 0, 0, {}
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


rez = {"brat": a.brat, "samanta": a.samanta, "pasi": T, "q": a.q, "randuri_qa_total": Q_TOT, "T_bio_c": T_BIO,
       "lot": a.lot, "fereastra": FER, "vocab": V, "lr": a.lr, "lr_qa": a.lr_qa,
       "treceri_bio": tr_bio, "treceri_qa": tr_qa,
       "memorie": memorie(prb[:500]), "text": pierdere_text(prb[:500]),
       "nota_proba": nota(prb), "nota_invatare": nota(inv), "istoric": istoric,
       "sec_ultima_bucata": round(time.time() - t0, 1), "fire": a.fire, "SIMULARE": "procesor, model 4 x 256"}
print(json.dumps({k: rez[k] for k in ("brat", "samanta", "memorie", "text", "nota_proba")}), flush=True)
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1, ensure_ascii=False)
# pentru SIM-S: greutățile finale, local (nu în hub); nu schimbă nimic din cifre
torch.save(model.state_dict(), os.path.join(a.date, f"model-{a.brat}{a.samanta}.pt"))
