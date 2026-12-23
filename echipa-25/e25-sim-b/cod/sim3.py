# e25-sim-b, SIM-3: învață un model mic să răspundă dintr-un pasaj pus în față? Și merge și fără el?
# Perechile sunt făcute de program, după tipar (fără alt AI):
#   pasaj = începutul articolului; întrebare = „Ce este <titlu>?”; răspuns = prima propoziție.
# Brațele: B0 = text + 10 % ferestre întrebare/răspuns fără pasaj; L1 = la fel, dar pasajul stă în
# fața întrebării, iar în 30 % din ferestrele acelea e scos.
# Nota, pe articole NEVĂZUTE: biți pe octet ai răspunsului bun, cu pasajul bun / fără pasaj /
# cu un pasaj la întâmplare (al altui articol nevăzut); plus biți pe octet pe textul obișnuit.
#   python3 sim3.py --brat L1 --samanta 1 --pasi 1500
import argparse, json, math, os, re, time
import numpy as np
import torch
import torch.nn.functional as F_
from model import Model, optimizator
from bpe import Codor

ap = argparse.ArgumentParser()
ap.add_argument("--brat", required=True, choices=["B0", "L1"])
ap.add_argument("--samanta", type=int, default=1)
ap.add_argument("--pasi", type=int, default=1500)
ap.add_argument("--lot", type=int, default=16)
ap.add_argument("--lr", type=float, default=1e-3)
ap.add_argument("--qa", type=float, default=0.10)
ap.add_argument("--scos", type=float, default=0.30)
ap.add_argument("--date", default="/home/claude/simb-date")
ap.add_argument("--iesire", default="../rezultate/sim3")
ap.add_argument("--nume", default="", help="(SIM-3b) numele brațului în fișierul de ieșire, ex. L1b")
ap.add_argument("--note_drum", default="", help="(SIM-3b) pașii la care se notează răspunsul pe drum, ex. 500,1000")
ap.add_argument("--extra", action="store_true", help="(SIM-3b, nota 23:07) și pasajul pe jumătate bun și pasajul bun pus nu la început")
ap.add_argument("--doar_perechi", action="store_true", help="arată câteva perechi și numărul lor, apoi iese")
a = ap.parse_args()

T, V = 128, 4096
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung = np.array([len(b) for b in cod.octeti])

PROP = re.compile(r"^(.{25,280}?[.!?])(?=\s+[A-ZĂÂÎȘȚŞŢ„(]|\s*$)", re.S)
MAX_R, MAX_P = 44, 70          # simboluri: răspunsul, pasajul


def pereche(titlu, text):
    """(pasaj, întrebare, răspuns) ca liste de simboluri, sau None dacă articolul nu se potrivește"""
    par = text.split("\n")[0].strip()
    if any(c in par[:300] for c in "|{}=") or "se poate referi" in par[:200]:
        return None
    m = PROP.match(par)
    if not m:
        return None
    rasp = m.group(1).strip()
    cuv = titlu.split(" (")[0].split()[0].lower()
    if cuv not in rasp[:80].lower() or not re.search(r"\b(este|a fost|sunt|au fost|era)\b", rasp):
        return None
    ir = cod.codeaza(" " + rasp + "\n\n")
    if len(ir) > MAX_R:
        return None
    ip = cod.codeaza("Pasaj: " + text[:1200])[:MAX_P] + cod.codeaza("\n")
    iq = cod.codeaza("Întrebare: Ce este " + titlu + "?\nRăspuns:")
    if len(ip) + len(iq) + len(ir) > T + 1:
        return None
    if a.extra:   # (SIM-3b) pasajul „pe jumătate bun”: același articol, fără propoziția-răspuns
        rest = text[text.find(rasp) + len(rasp):].lstrip() if rasp in text else text[len(rasp):]
        ih = cod.codeaza("Pasaj: " + rest[:1200])[:MAX_P] + cod.codeaza("\n")
        return ip, iq, ir, len((" " + rasp + "\n\n").encode("utf-8")), ih
    return ip, iq, ir, len((" " + rasp + "\n\n").encode("utf-8"))


def citeste(nume):
    return [json.loads(l) for l in open(os.path.join(a.date, nume))]


antr_art = citeste("antr.jsonl")
nevazut = citeste("proba.jsonl") + citeste("rest.jsonl")
per_antr = [p for p in (pereche(d["titlu"], d["text"]) for d in antr_art + citeste("extra.jsonl")) if p]
per_prob = [p for p in (pereche(d["titlu"], d["text"]) for d in nevazut) if p][:600]
if a.doar_perechi:
    print("perechi antrenare", len(per_antr), "probă", len(per_prob))
    for p in per_prob[:5]:
        print(repr(cod.decodeaza(p[0] + p[1] + p[2])))
    raise SystemExit

torch.manual_seed(a.samanta)
rng = np.random.default_rng(a.samanta)
antr = np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64)
proba = np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64)
model = Model(vocab=V, d=256, straturi=4, capete=4, fereastra=T)
opt = optimizator(model, a.lr)


def lr_la(p):
    if p < 100:
        return a.lr * (p + 1) / 100
    return a.lr * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * (p - 100) / max(1, a.pasi - 100))))


def fereastra_qa():
    ip, iq, ir, _ = per_antr[rng.integers(len(per_antr))][:4]
    cu_pasaj = a.brat == "L1" and rng.random() >= a.scos
    s = (ip if cu_pasaj else []) + iq + ir
    # restul ferestrei: text obișnuit, ca toate ferestrele să aibă aceeași lungime
    st = rng.integers(0, len(antr) - T - 1)
    s = s + antr[st:st + T + 1 - len(s)].tolist()
    return s[:T + 1]


def lot():
    rand = []
    for _ in range(a.lot):
        if rng.random() < a.qa:
            rand.append(fereastra_qa())
        else:
            st = rng.integers(0, len(antr) - T - 1)
            rand.append(antr[st:st + T + 1].tolist())
    return torch.tensor(rand)


@torch.no_grad()
def nota_text():
    model.eval()
    nf, nats, octeti = len(proba) // (T + 1), 0.0, 0
    for i in range(0, nf, 32):
        j = np.arange(i, min(nf, i + 32))
        st = j[:, None] * (T + 1) + np.arange(T + 1)[None, :]
        w = torch.from_numpy(proba[st])
        nats += F_.cross_entropy(model(w[:, :-1]).reshape(-1, V), w[:, 1:].reshape(-1), reduction="sum").item()
        octeti += int(lung[proba[st[:, 1:]]].sum())
    model.train()
    return nats / math.log(2) / octeti


deplasari = []   # (mutat) dacă propoziția-răspuns a rămas întreagă în pasajul bun tăiat
MUTA, CAP = 24, len(cod.codeaza("Pasaj: "))


@torch.no_grad()
def nota_raspuns(fel):
    """biți pe octet ai răspunsului bun; fel = 'bun' | 'fara' | 'intamplare' | 'jumatate' | 'mutat'
    (jumatate = același articol fără propoziția-răspuns; mutat = pasajul bun precedat de începutul pasajului străin)"""
    model.eval()
    r2 = np.random.default_rng(99)           # același pasaj la întâmplare pentru toate brațele
    alt = r2.permutation(len(per_prob))
    alt = np.where(alt == np.arange(len(per_prob)), (alt + 1) % len(per_prob), alt)
    nats, octeti = 0.0, 0
    deplasari.clear()
    for i0 in range(0, len(per_prob), 32):
        sec, masti = [], []
        for i in range(i0, min(len(per_prob), i0 + 32)):
            ip, iq, ir, nb = per_prob[i][:4]
            alt_p = per_prob[alt[i]][0]
            if fel == "jumatate":
                h = per_prob[i][4]
                ip = h if len(h) <= len(ip) else h[:len(ip) - 1] + h[-1:]
            if fel == "mutat":   # 24 de simboluri din pasajul străin (fără „Pasaj:”), apoi pasajul bun tăiat la coadă
                pre_alt = alt_p[CAP:CAP + MUTA]
                loc = T + 1 - MUTA - len(iq) - len(ir)
                bun = ip[:loc - 1] + ip[-1:] if len(ip) > loc else ip
                ip = pre_alt + bun
                deplasari.append(cod.decodeaza(ir).strip() in cod.decodeaza(bun))
            if len(alt_p) > len(ip):        # pasajul străin nu e mai lung decât cel bun
                alt_p = alt_p[:len(ip) - 1] + alt_p[-1:]
            pre = {"bun": ip, "fara": [], "intamplare": alt_p, "jumatate": ip, "mutat": ip}[fel] + iq
            s = (pre + ir)[:T + 1]
            m = [0] * (len(pre) - 1) + [1] * (len(s) - len(pre))
            s, m = s + [0] * (T + 1 - len(s)), m + [0] * (T + 1 - len(s) - 0)
            sec.append(s); masti.append(m[:T]); octeti += nb
        w = torch.tensor(sec)
        ce = F_.cross_entropy(model(w[:, :-1]).reshape(-1, V), w[:, 1:].reshape(-1), reduction="none")
        nats += (ce * torch.tensor(masti, dtype=torch.float32).reshape(-1)).sum().item()
    model.train()
    return nats / math.log(2) / octeti


istoric, t1 = [], time.time()
for p in range(a.pasi):
    for g in opt.param_groups:
        g["lr"] = lr_la(p)
    w = lot()
    loss = F_.cross_entropy(model(w[:, :-1]).reshape(-1, V), w[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    if (p + 1) % 100 == 0:
        istoric.append({"pas": p + 1, "pierdere_antr": round(loss.item(), 4), "sec": round(time.time() - t1, 1)})
        print(istoric[-1], flush=True)
    if a.note_drum and str(p + 1) in a.note_drum.split(","):
        ts = time.time()
        istoric.append({"pas": p + 1, "drum_bun": round(nota_raspuns("bun"), 4), "drum_fara": round(nota_raspuns("fara"), 4)})
        print(istoric[-1], flush=True)
        t1 += time.time() - ts          # timpul notelor de pe drum nu intră în timpul de antrenare
t_antr = time.time() - t1
rez = {"proba": "SIM-3", "brat": a.brat, "samanta": a.samanta, "pasi": a.pasi, "lot": a.lot, "fereastra": T,
       "model": "4x256, vocab 4096, cap legat", "lr": a.lr, "qa": a.qa, "scos": a.scos if a.brat == "L1" else None,
       "perechi_antrenare": len(per_antr), "perechi_proba_nevazute": len(per_prob),
       "bpo_raspuns_pasaj_bun": round(nota_raspuns("bun"), 4),
       "bpo_raspuns_fara_pasaj": round(nota_raspuns("fara"), 4),
       "bpo_raspuns_pasaj_intamplare": round(nota_raspuns("intamplare"), 4),
       "bpo_text_obisnuit": round(nota_text(), 4),
       "sec_antrenare": round(t_antr, 1), "istoric": istoric}
if a.extra:
    rez["bpo_raspuns_pasaj_jumatate"] = round(nota_raspuns("jumatate"), 4)
    rez["bpo_raspuns_pasaj_mutat"] = round(nota_raspuns("mutat"), 4)
    rez["mutat"] = {"deplasare_simboluri": MUTA, "raspuns_intreg_in_pasaj_procent": round(100 * float(np.mean(deplasari)), 1)}
os.makedirs(a.iesire, exist_ok=True)
with open(os.path.join(a.iesire, "%s-s%d.json" % (a.nume or a.brat, a.samanta)), "w") as f:
    json.dump(rez, f, ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in rez.items() if k != "istoric"}, ensure_ascii=False))
