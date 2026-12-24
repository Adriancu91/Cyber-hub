# e25-sim-a, SIM-K: „țin în loc să refac, la răspuns” (R-5). SIMULARE pe procesor, model mic scris de noi.
#   python3 simK.py --model /home/claude/simK-modele/m4.pt --iesire ../rezultate/simK/k4.json [--parti tot]
# (0) la fiecare simbol nou: trecere întreagă prin tot contextul (capul doar pe ultima poziție).
# (1) pe fiecare strat se țin cheile și valorile pozițiilor deja scrise, în loc rezervat pentru tot contextul;
#     simbolul nou rulează o singură poziție.  (1c) la fel, dar memoria se lipește la fiecare simbol (copie pe simbol).
import argparse, json, math, os, statistics, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--model", required=True)
p.add_argument("--iesire", required=True)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--fire", type=int, default=2)
p.add_argument("--repetari", type=int, default=3)
p.add_argument("--parti", default="tot")  # tot | rapid (fără nota în flux)
p.add_argument("--flux", type=int, default=12288, help="câte simboluri nevăzute citește proba de fereastră")
a = p.parse_args()
torch.set_num_threads(a.fire)
torch.manual_seed(0)

st = torch.load(a.model, weights_only=False)
CTX = st["ctx"]
model = Model(straturi=st["straturi"], d=st.get("latime", 256), capete=st.get("capete", 4), fereastra=CTX)
model.load_state_dict(st["model"]); model.eval()
L, D, H = st["straturi"], model.d, model.capete
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)


# ---------- (0): trecere întreagă ----------
@torch.no_grad()
def ultim_intreg(m, idx):
    """idx: [T] cu T <= CTX. Întoarce logiturile ultimei poziții."""
    x = m.tok(idx[None]) + m.poz(torch.arange(idx.numel()))
    for b in m.blocuri:
        x = b(x)
    return m.ln_f(x[:, -1]) @ m.tok.weight.t()  # [1, V]


# ---------- (1): memoria cheilor și valorilor ----------
class Memorie:
    def __init__(self, m, lipita=False):
        self.m, self.lipita = m, lipita
        dt = m.tok.weight.dtype
        hd = D // H
        if lipita:
            self.K = [None] * L; self.V = [None] * L
        else:
            self.K = [torch.zeros(1, H, CTX, hd, dtype=dt) for _ in range(L)]
            self.V = [torch.zeros(1, H, CTX, hd, dtype=dt) for _ in range(L)]
        self.n = 0  # câte poziții sunt ținute

    def octeti(self):
        if self.lipita:
            return sum(t.numel() * t.element_size() for t in self.K + self.V if t is not None)
        return sum(t.numel() * t.element_size() for t in self.K + self.V)

    @torch.no_grad()
    def treci(self, idx):
        """Trece simbolurile idx (unul sau mai multe) de la poziția self.n; întoarce logiturile ultimei poziții."""
        m, T, p0 = self.m, idx.numel(), self.n
        x = m.tok(idx[None]) + m.poz(torch.arange(p0, p0 + T))
        for i, b in enumerate(m.blocuri):
            h = b.ln1(x)
            q, k, v = b.qkv(h).split(D, dim=2)
            q = q.view(1, T, H, -1).transpose(1, 2)
            k = k.view(1, T, H, -1).transpose(1, 2)
            v = v.view(1, T, H, -1).transpose(1, 2)
            if self.lipita:
                self.K[i] = k if self.K[i] is None else torch.cat([self.K[i], k], dim=2)
                self.V[i] = v if self.V[i] is None else torch.cat([self.V[i], v], dim=2)
                Kt, Vt = self.K[i], self.V[i]
            else:
                self.K[i][:, :, p0:p0 + T] = k
                self.V[i][:, :, p0:p0 + T] = v
                Kt, Vt = self.K[i][:, :, :p0 + T], self.V[i][:, :, :p0 + T]
            if T == 1:
                att = F.scaled_dot_product_attention(q, Kt, Vt)  # poziția nouă vede tot ce e ținut
            else:
                # mai multe poziții deodată (începutul): fiecare vede doar ce e înaintea ei
                masca = torch.ones(T, p0 + T, dtype=torch.bool).tril(diagonal=p0)
                att = F.scaled_dot_product_attention(q, Kt, Vt, attn_mask=masca)
            att = att.transpose(1, 2).reshape(1, T, D)
            x = x + b.proj(att)
            x = x + b.out(F.gelu(b.fc(b.ln2(x))))
        self.n += T
        return m.ln_f(x[:, -1]) @ m.tok.weight.t()


def alege(lg, temp, u):
    if temp == 0:
        return int(lg.argmax())
    pr = torch.softmax(lg.double().flatten() / temp, 0)
    c = torch.cumsum(pr, 0)
    return int(min(torch.searchsorted(c, torch.tensor([u * c[-1].item()], dtype=c.dtype)).item(), c.numel() - 1))


def scrie(fel, m, inceput, n_noi, temp=0.0, samanta=7, cronometru=False):
    """Scrie n_noi simboluri după `inceput`. Întoarce simbolurile, logiturile pe pas, timpii pe pas (s)."""
    g = torch.Generator().manual_seed(samanta)
    us = torch.rand(n_noi, generator=g, dtype=torch.float64).tolist()
    sim = inceput.clone().tolist()
    logs, timpi = [], []
    mem = None
    t_inceput = 0.0
    if fel != "0":
        mem = Memorie(m, lipita=(fel == "1c"))
        t0 = time.perf_counter()
        lg = mem.treci(inceput)
        t_inceput = time.perf_counter() - t0
    for j in range(n_noi):
        t0 = time.perf_counter()
        if fel == "0":
            lg = ultim_intreg(m, torch.tensor(sim[-CTX:]))
        elif j > 0:
            lg = mem.treci(torch.tensor(sim[-1:]))
        nou = alege(lg, temp, us[j])
        dt = time.perf_counter() - t0
        if fel != "0" and j == 0:
            dt += t_inceput  # primul simbol plătește trecerea începutului
        timpi.append(dt)
        logs.append(lg.flatten().clone())
        sim.append(nou)
    return sim[inceput.numel():], torch.stack(logs), timpi, (mem.octeti() if mem else 0)


rez = {"model": {"straturi": L, "latime": D, "capete": H, "ctx": CTX,
                 "parametri": sum(q.numel() for q in model.parameters())}, "fire": a.fire}

# ---------- 1. Aceleași simboluri? ----------
inceputuri = {"56": proba[1000:1056], "256": proba[5000:5256]}
rez["aceleasi"] = {}
for nume, inc in inceputuri.items():
    for temp in (0.0, 0.8):
        s0, l0, _, _ = scrie("0", model, inc, 200, temp)
        s1, l1, _, _ = scrie("1", model, inc, 200, temp)
        s1c, l1c, _, _ = scrie("1c", model, inc, 200, temp)
        k = 0
        while k < 200 and s0[k] == s1[k]:
            k += 1
        abat = (l0[:k + 1 if k < 200 else 200] - l1[:k + 1 if k < 200 else 200]).abs().max().item()
        rez["aceleasi"][f"{nume}-T{temp}"] = {
            "aceleasi_0_1": k, "aceleasi_0_1c": int(sum(x == y for x, y in zip(s0, s1c))),
            "abatere_max_logit_f32": abat,
            "abatere_max_logit_1_1c": (l1 - l1c).abs().max().item() if s1 == s1c else None,
            "text_0": cod.decodeaza(s0)[:300] if hasattr(cod, "decodeaza") else None}
        print("aceleasi", nume, temp, k, abat, flush=True)
# pe 64 de biți (arată că abaterea e doar rotunjire)
m64 = Model(straturi=L, d=D, capete=H, fereastra=CTX); m64.load_state_dict(st["model"]); m64 = m64.double().eval()
s0, l0, _, _ = scrie("0", m64, inceputuri["56"], 200, 0.0)
s1, l1, _, _ = scrie("1", m64, inceputuri["56"], 200, 0.0)
rez["aceleasi"]["56-T0-f64"] = {"aceleasi_0_1": int(sum(x == y for x, y in zip(s0, s1))),
                               "abatere_max_logit_f64": (l0 - l1).abs().max().item()}
print("f64", rez["aceleasi"]["56-T0-f64"], flush=True)
del m64

# ---------- 2. Timpul pe simbol, după poziție ----------
inc8 = proba[20000:20008]
curbe = {}
for fel in ("0", "1", "1c"):
    rep = []
    for r in range(a.repetari):
        _, _, tp, mem_oct = scrie(fel, model, inc8, CTX - 8)
        rep.append(tp)
    med = [statistics.median(x) for x in zip(*rep)]
    curbe[fel] = med
    rez.setdefault("memorie_octeti", {})[fel] = mem_oct
    print("curba", fel, round(sum(med), 3), flush=True)
# poziția = câte simboluri sunt deja scrise când se calculează cel nou (primul pas e la 8, sărit: plătește începutul)
rez["curbe_ms"] = {f: [round(t * 1000, 4) for t in c] for f, c in curbe.items()}
rez["curbe_pozitie_start"] = 8


def la(fel, poz, lat=4):
    i = poz - 8
    xs = curbe[fel][max(1, i - lat): i + lat + 1]
    return statistics.median(xs)


rez["la_pozitii"] = {}
for poz in (50, 200, 456, 510):
    t0_, t1_, t1c_ = la("0", poz), la("1", poz), la("1c", poz)
    rez["la_pozitii"][str(poz)] = {"ms_0": t0_ * 1e3, "ms_1": t1_ * 1e3, "ms_1c": t1c_ * 1e3,
                                   "ori_1": t0_ / t1_, "ori_1c": t0_ / t1c_}
    print("poz", poz, round(t0_ * 1e3, 3), round(t1_ * 1e3, 3), round(t0_ / t1_, 2), flush=True)

# ---------- 3. Răspunsurile cerute: 200 de simboluri după 56 și după 256 ----------
rez["raspuns_200"] = {}
for nume, inc in inceputuri.items():
    tot = {}
    for fel in ("0", "1", "1c"):
        ts = []
        for r in range(a.repetari):
            _, _, tp, _ = scrie(fel, model, inc, 200)
            ts.append(sum(tp))
        tot[fel] = statistics.median(ts)
    rez["raspuns_200"][nume] = {"s_0": tot["0"], "s_1": tot["1"], "s_1c": tot["1c"],
                                "ori_1": tot["0"] / tot["1"], "ori_1c": tot["0"] / tot["1c"]}
    print("raspuns", nume, rez["raspuns_200"][nume], flush=True)

# ---------- 4. Memoria ----------
hd = D // H
rez["memorie_formula"] = {
    "formula": "2 (chei+valori) x straturi x context x latime x octeti, pe un sir",
    "acest_model_f32_MiB": 2 * L * CTX * D * 4 / 2**20,
    "masurat_1_MiB": rez["memorie_octeti"]["1"] / 2**20,
    "12x768_ctx512_f32_MiB": 2 * 12 * 512 * 768 * 4 / 2**20,
    "12x768_ctx512_f16_MiB": 2 * 12 * 512 * 768 * 2 / 2**20,
    "26x768_ctx512_f16_MiB": 2 * 26 * 512 * 768 * 2 / 2**20,
}

# ---------- 5. Fereastra plină: viteza peste context ----------
inc = inceputuri["256"]
N_PESTE = 600  # 256 + 600 = 856 > 512
def scrie_peste(regula, n_noi, pastreaza=256):
    sim = inc.clone().tolist(); timpi = []; mem = None
    for j in range(n_noi):
        t0 = time.perf_counter()
        if regula == "0-a":  # fereastra alunecă: trecere întreagă pe ultimele CTX
            lg = ultim_intreg(model, torch.tensor(sim[-CTX:]))
        else:  # "1-j": memorie; la context plin, păstrez ultimele `pastreaza` și refac o dată memoria
            if mem is None or mem.n >= CTX:
                mem = Memorie(model)
                lg = mem.treci(torch.tensor(sim[-pastreaza:] if j > 0 else sim))
            else:
                lg = mem.treci(torch.tensor(sim[-1:]))
        sim.append(int(lg.argmax()))
        timpi.append(time.perf_counter() - t0)
    return timpi
rez["peste_context"] = {}
for regula, past in (("0-a", 0), ("1-j256", 256), ("1-j384", 384), ("1-j128", 128)):
    tp = scrie_peste("0-a" if regula == "0-a" else "1-j", N_PESTE, past)
    dupa = tp[CTX - 256:]  # simbolurile scrise după ce contextul s-a umplut
    rez["peste_context"][regula] = {"ms_medie_dupa_plin": 1e3 * sum(dupa) / len(dupa),
                                    "ms_max_dupa_plin": 1e3 * max(dupa), "s_total_600": sum(tp)}
    print("peste", regula, rez["peste_context"][regula], flush=True)

# ---------- 6. Fereastra plină: cât se pierde la notă (text nevăzut citit în flux) ----------
if a.parti == "tot":
    S = proba[:a.flux + 1]
    tinte = S[1:]
    oct_tot = lung_oct[tinte].sum().item()

    @torch.no_grad()
    def bits(logits, y):
        return F.cross_entropy(logits, y, reduction="none").double() / math.log(2)

    # pierderea fiecărui simbol t (prezis din simbolurile < t) pentru fiecare regulă
    def regula_salt(pastreaza):
        """Ferestre care pornesc la 0, apoi sar: o fereastră nouă păstrează ultimele `pastreaza` simboluri."""
        pier = torch.zeros(a.flux, dtype=torch.float64); ctxl = torch.zeros(a.flux, dtype=torch.long)
        start, prima = 0, True
        while True:
            fin = min(start + CTX, a.flux)
            x = S[start:fin]
            with torch.no_grad():
                y = model(x[None])[0]
            de_la = 0 if prima else pastreaza  # ce prezic în fereastra asta
            pier[start + de_la:fin] = bits(y[de_la:], S[start + 1 + de_la:fin + 1])
            ctxl[start + de_la:fin] = torch.arange(de_la, fin - start)
            if fin >= a.flux:
                break
            start, prima = fin - pastreaza, False
        return pier, ctxl

    rez["flux"] = {"simboluri": a.flux, "octeti": oct_tot}
    for nume, past in (("de-la-capat-0", 0), ("salt-128", 128), ("salt-256", 256), ("salt-384", 384)):
        pier, ctxl = regula_salt(past)
        rez["flux"][nume] = {"biti_pe_octet": pier.sum().item() / oct_tot, "context_mediu": ctxl.float().mean().item()}
        print("flux", nume, rez["flux"][nume], flush=True)
    # fereastra care alunecă exact: fiecare simbol vede min(t, 511) simboluri înainte
    pier = torch.zeros(a.flux, dtype=torch.float64)
    with torch.no_grad():
        y = model(S[:CTX][None])[0]
        pier[:CTX] = bits(y, S[1:CTX + 1])
        ends = list(range(CTX, a.flux))
        for i in range(0, len(ends), 32):
            grup = ends[i:i + 32]
            x = torch.stack([S[e - CTX + 1:e + 1] for e in grup])
            y = model(x)[:, -1]
            pier[grup[0]:grup[-1] + 1] = bits(y, S[torch.tensor(grup) + 1])
    rez["flux"]["alunecare-exacta"] = {"biti_pe_octet": pier.sum().item() / oct_tot, "context_mediu": None}
    print("flux alunecare", rez["flux"]["alunecare-exacta"], flush=True)
    # nota după lungimea contextului (pe ferestre de la 0): cât ajută contextul lung
    with torch.no_grad():
        nf = a.flux // CTX
        X = S[:nf * CTX + 1]
        tot = torch.zeros(CTX, dtype=torch.float64)
        for w in range(nf):
            x = X[w * CTX:(w + 1) * CTX + 1]
            tot += bits(model(x[None, :-1])[0], x[1:])
        tot /= nf
        rez["flux"]["biti_pe_simbol_dupa_pozitie"] = {str(lo): tot[lo:hi].mean().item() for lo, hi in
                                                      ((0, 16), (16, 64), (64, 128), (128, 256), (256, 384), (384, 512))}

os.makedirs(os.path.dirname(a.iesire), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), ensure_ascii=False, indent=1)
print("scris", a.iesire)
