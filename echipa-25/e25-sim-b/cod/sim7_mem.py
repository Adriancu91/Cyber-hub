# e25-sim-b, SIM-7: memoria de vecini ca rezervă de fapte (brațele (b) și (c)). SIMULARE pe procesor, model mic.
# Scris de noi. Ideea amestecului (modelul + vecinii cei mai apropiați ai stării ascunse): Khandelwal et al. 2019
# (arXiv 1911.00172), ca la SIM-6; fără cod preluat. Cheia și căutarea: aceleași ca în sim6.py (ln2 din ultimul bloc, L2 exact).
#   python3 sim7_mem.py --brat a --samanta 1 --model /home/claude/sim7-date/model-a1.pt --iesire ../rezultate/sim7/b1.json
#   (brațul „a” dă rezultatul (b): modelul (a) + memoria; brațul „c” dă (c): modelul (c) + memoria cu oamenii noi)
import argparse, json, os, sys, time
import torch
import torch.nn.functional as F

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from model import Model  # noqa: E402
import bpe  # noqa: E402

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True, choices=["a", "c"])
p.add_argument("--samanta", type=int, required=True)
p.add_argument("--model", required=True)
p.add_argument("--date", default="/home/claude/sim7-date")
p.add_argument("--iesire", required=True)
p.add_argument("--fire", type=int, default=2)
p.add_argument("--proba-test", type=int, default=0, help="doar pentru încercarea codului: primii N oameni de probă")
a = p.parse_args()
torch.set_num_threads(a.fire)
FER = 128
t0 = time.time()

lume = json.load(open(os.path.join(a.date, "lume.json")))
cod = bpe.Codor(json.load(open(os.path.join(a.date, "contopiri-4096.json"))))
NL = cod.codeaza("\n")
assert NL == [10]
st = torch.load(a.model, weights_only=False)
V = st["V"]
model = Model(vocab=V, d=256, straturi=4, capete=4, fereastra=FER)
model.load_state_dict(st["model"])
model.eval()
prins = {}
model.blocuri[-1].ln2.register_forward_hook(lambda mod, i, o: prins.__setitem__("k", o))
inv, prb, rgl = lume["invatare"], lume["proba"], lume["reglaj"]
if a.proba_test:
    prb, rgl = prb[:a.proba_test], rgl[:a.proba_test]
ATR = ["data", "oras", "univ", "spec", "firma", "oras_f"]


def qa_tok(q):
    return cod.codeaza(q["q"]), cod.codeaza(q["r"]) + NL


@torch.no_grad()
def stari(seqs, cu_logits=False, de_la=None):
    """Pentru fiecare șir: cheile (ln2 din ultimul bloc) pe toate pozițiile și, la cerere, log-probabilitățile.
    Umplutura e la dreapta: cu atenția cauzală, pozițiile bune nu o văd."""
    K, LP = [None] * len(seqs), [None] * len(seqs)
    ordine = sorted(range(len(seqs)), key=lambda i: len(seqs[i]))
    for s in range(0, len(ordine), 256):
        idx = ordine[s:s + 256]
        L = max(len(seqs[i]) for i in idx)
        assert L <= FER
        x = torch.tensor([seqs[i] + [0] * (L - len(seqs[i])) for i in idx])
        y = model(x)
        k = prins["k"]
        lp = F.log_softmax(y.float(), -1) if cu_logits else None
        for j, i in enumerate(idx):
            n = len(seqs[i])
            K[i] = k[j, :n].clone()
            if cu_logits:
                LP[i] = lp[j, de_la[i]:n].clone()   # doar pozițiile răspunsului (memoria RAM e mică)
    return K, LP


# ---------- memoria ----------
def texte_memorie(doar_bio):
    """(șir de simboluri, al cui om, fel). (a)→(b): textul de învățare al lui (a) = 2.200 de biografii + întrebările celor
    1.000 de învățare. (c): textul de învățare al lui (c) (biografiile și întrebările celor 1.000) + biografiile celor de probă
    și de reglaj, pe care modelul (c) nu le-a văzut niciodată."""
    oameni_bio = list(range(len(lume["oameni"]))) if a.brat == "a" else inv + prb + rgl
    out = [(cod.codeaza(lume["bio1"][i]) + NL, i, 0) for i in oameni_bio]
    if not doar_bio:
        for i in inv:
            for q in lume["qa"][i]:
                iq, ir = qa_tok(q)
                out.append((iq + ir, i, 1))
    return out


def fa_memoria(doar_bio):
    tx = texte_memorie(doar_bio)
    K, _ = stari([t for t, _, _ in tx])
    chei = torch.cat([k[:-1] for k in K]).float()            # cheia de la poziția t → simbolul t+1
    val = torch.cat([torch.tensor(t[1:]) for t, _, _ in tx])
    om = torch.cat([torch.full((len(t) - 1,), o) for t, o, _ in tx])
    fel = torch.cat([torch.full((len(t) - 1,), f) for t, _, f in tx])
    return {"chei": chei, "n2": (chei * chei).sum(1), "val": val, "om": om, "fel": fel}


@torch.no_grad()
def vecini(Q, M, k):
    """Căutare exactă, L2 la pătrat: cei k vecini (distanțe crescătoare), valorile, omul și felul cheii.
    Întrebările pe bucăți de 512 (altfel matricea distanțelor nu încape în RAM)."""
    if Q.shape[0] > 512:
        parti = [vecini(Q[i:i + 512], M, k) for i in range(0, Q.shape[0], 512)]
        return tuple(torch.cat([pt[j] for pt in parti]) for j in range(4))
    qn = (Q * Q).sum(1)
    bd = torch.full((Q.shape[0], k), float("inf")); bi = torch.zeros((Q.shape[0], k), dtype=torch.long)
    for c0 in range(0, M["chei"].shape[0], 65536):
        Kc = M["chei"][c0:c0 + 65536]
        d = torch.addmm(M["n2"][c0:c0 + 65536][None, :], Q, Kc.t(), beta=1.0, alpha=-2.0).add_(qn[:, None])
        kk = min(k, Kc.shape[0])
        td, ti = torch.topk(d, kk, 1, largest=False)
        cd, ci = torch.cat([bd, td], 1), torch.cat([bi, ti + c0], 1)
        bd, j = torch.topk(cd, k, 1, largest=False)
        bi = ci.gather(1, j)
    o = torch.sort(bd, 1)
    bi = bi.gather(1, o.indices)
    return o.values.clamp_min(0), M["val"][bi], M["om"][bi], M["fel"][bi]


def p_vecini(d, v, k, tau):
    w = torch.softmax(-d[:, :k] / tau, 1)
    return torch.zeros(d.shape[0], V).scatter_add_(1, v[:, :k], w)


# ---------- reglajul: cu prefixul bun (exact = toate simbolurile răspunsului ies cele mai probabile) ----------
KS = [1, 4, 8, 16, 32, 64]
LAMBDE = [0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
TAUS = [0.25, 0.5, 1.0, 2.0, 4.0]


@torch.no_grad()
def cu_prefix(oameni, M, ks, taus_rel, lambde, med=None):
    qs = [(i, q) for i in oameni for q in lume["qa"][i]]
    seqs = [sum(qa_tok(q), []) for _, q in qs]
    lqs = [len(qa_tok(q)[0]) for _, q in qs]
    K, LP = stari(seqs, cu_logits=True, de_la=[lq - 1 for lq in lqs])
    Q, P, tinta, cui, primul = [], [], [], [], []
    for n, ((i, q), s) in enumerate(zip(qs, seqs)):
        lq = lqs[n]
        Q.append(K[n][lq - 1:len(s) - 1]); P.append(LP[n][:len(s) - lq].exp())
        tinta.append(torch.tensor(s[lq:])); cui += [n] * (len(s) - lq)
        primul += [True] + [False] * (len(s) - lq - 1)
    Q, P, tinta, cui = torch.cat(Q).float(), torch.cat(P), torch.cat(tinta), torch.tensor(cui)
    d, v, om, fel = vecini(Q, M, max(ks))
    if med is None:
        med = float(d[:, 0].median())
    rez = {}
    for k in ks:
        for tr in taus_rel:
            pv = p_vecini(d, v, k, tr * med)
            for lam in lambde:
                ok = (((1 - lam) * P + lam * pv).argmax(1) == tinta).float()
                bune = torch.zeros(len(qs)).scatter_reduce_(0, cui, ok, "amin", include_self=False)
                rez[(k, tr, lam)] = float(bune.mean())
    # diagnostic: la primul simbol al răspunsului, e printre vecini o cheie din biografia aceluiași om?
    pr = torch.tensor(primul)
    om_q = torch.tensor([qs[int(c)][0] for c in cui])
    acelasi = ((om[pr] == om_q[pr, None]) & (fel[pr] == 0))
    diag = {f"k{k}": round(float(acelasi[:, :k].any(1).float().mean()), 4) for k in (1, 8, 64)}
    return rez, med, diag


def alege(rez):
    best = max(rez.values())
    cand = [c for c, v in rez.items() if v == best]
    return min(cand, key=lambda c: (c[2], c[0], c[1])), best   # λ mai mic, apoi k, apoi τ


# ---------- nota pe probă: alegere lacomă reală, cu memoria ----------
@torch.no_grad()
def nota_lacoma(oameni, M, k, tau, lam, cu_memorie=True):
    pe_atr, bune, tot, raspunsuri = {}, 0, 0, []
    grupe = {}
    for i in oameni:
        for q in lume["qa"][i]:
            iq = cod.codeaza(q["q"])
            grupe.setdefault(len(iq), []).append((iq, q))
    for L in sorted(grupe):
        el = grupe[L]
        for s in range(0, len(el), 256):
            bucata = el[s:s + 256]
            x = torch.tensor([iq for iq, _ in bucata])
            gata = [None] * len(bucata)
            gen_ = [[] for _ in bucata]
            for _ in range(16):
                y = model(x[:, -FER:])[:, -1]
                if cu_memorie:
                    q_ = prins["k"][:, -1].float()
                    d, v, _, _ = vecini(q_, M, k)
                    pm = (1 - lam) * torch.softmax(y.float(), -1) + lam * p_vecini(d, v, k, tau)
                    nxt = pm.argmax(-1)
                else:
                    nxt = y.argmax(-1)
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
                raspunsuri.append(bool(ok))
                s_ = pe_atr.setdefault(q["atr"], [0, 0])
                s_[0] += ok; s_[1] += 1
                bune += ok; tot += 1
    return {"exact": round(bune / tot, 4), "pe_atribut": {k_: round(v_[0] / v_[1], 4) for k_, v_ in pe_atr.items()}}, raspunsuri


def o_memorie(doar_bio):
    t1 = time.time()
    M = fa_memoria(doar_bio)
    n_chei = M["chei"].shape[0]
    rez, med, diag_r = cu_prefix(rgl, M, KS, TAUS, LAMBDE)
    (k, tr, lam), best = alege(rez)
    largit = False
    if k == max(KS) or tr == max(TAUS):   # marginea de sus: lărgim o dată, tot pe reglaj, înainte de probă
        largit = True
        rez2, _, _ = cu_prefix(rgl, M, KS + [128, 256], TAUS + [8.0, 16.0], LAMBDE, med)
        rez.update(rez2)
        (k, tr, lam), best = alege(rez)
    lam0 = rez[(1, 0.25, 0.0)]
    tau = tr * med
    # proba: lacom cu memoria, lacom fără memorie (paza λ = 0 pe drumul cu memorie), și cu prefixul (verificare)
    n_mem, r_mem = nota_lacoma(prb, M, k, tau, lam)
    n_l0, r_l0 = nota_lacoma(prb, M, k, tau, 0.0)
    n_fara, r_fara = nota_lacoma(prb, M, k, tau, 0.0, cu_memorie=False)
    rez_p, _, diag_p = cu_prefix(prb, M, [k], [tr], [0.0, lam], med)
    out = {"chei": n_chei, "GB_chei_f32": round(n_chei * 256 * 4 / 1e9, 3),
           "mediana_d1_reglaj": round(med, 4), "ales": {"k": k, "tau_rel": tr, "lambda": lam}, "largit": largit,
           "reglaj_exact_ales": round(best, 4), "reglaj_exact_lambda0": round(lam0, 4),
           "proba_lacom_cu_memorie": n_mem, "proba_lacom_lambda0": n_l0, "proba_lacom_fara_memorie": n_fara,
           "paza_lambda0_identic": r_l0 == r_fara,
           "proba_cu_prefix": {"lambda0": round(rez_p[(k, tr, 0.0)], 4), "ales": round(rez_p[(k, tr, lam)], 4)},
           "acelasi_om_printre_vecini_primul_simbol": {"reglaj": diag_r, "proba": diag_p},
           "reglaj_cel_mai_bun_pe_lambda": {str(l): round(max(v for c, v in rez.items() if c[2] == l), 4) for l in LAMBDE},
           "sec": round(time.time() - t1, 1)}
    print(json.dumps({"doar_bio": doar_bio, **{x: out[x] for x in ("ales", "reglaj_exact_ales", "proba_lacom_cu_memorie",
                                                                    "proba_lacom_fara_memorie", "paza_lambda0_identic", "sec")}}), flush=True)
    return out


rez = {"brat": "b" if a.brat == "a" else "c", "model_brat": a.brat, "samanta": a.samanta,
       "memorie_tot_textul": o_memorie(False)}
if a.brat == "a":
    rez["memorie_doar_biografii"] = o_memorie(True)   # informativ
rez.update({"sec_total": round(time.time() - t0, 1), "fire": a.fire, "SIMULARE": "procesor, model 4 x 256"})
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1, ensure_ascii=False)
