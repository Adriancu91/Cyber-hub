# e25-sim-b, SIM-8: rezerva de fapte, mai departe (SIMULARE pe procesor, model mic 4 × 256). Scris de noi.
# Pornește de la sim7_mem.py (aceeași cheie: ln2 din ultimul bloc; aceeași căutare exactă L2; același amestec și aceeași grilă).
# Părțile (fiecare scrie rezultate/sim8/<parte>-<braț><sămânță>.json, mic):
#   m1   memoria de la SIM-7 (refacerea), cu paza λ = 0 și verificarea „cu prefixul”, plus diagnosticul pentru data nașterii
#   v    (doar (c)) memoria 1× + 4.280 de oameni cu nume vechi (martorul ~2,9×)
#   m4   (doar (c)) memoria 1× + primii 6.600 de oameni „noi” (4×);  m16: + toți cei 33.000 (16×)
#   f2   faptele oamenilor de probă și de reglaj în memorie în altă formulare (alt șablon pe fiecare propoziție, ordinea amestecată)
#   q2   întrebările formulate altfel (șabloanele noi din sim8_lume.py), memoria 1×
#   o2   ca f2, dar doar ordinea amestecată (aceleași șabloane ca bio1);  s2: ca f2, dar doar alt șablon (ordinea fixă)
#   tab  memoria numărată (tabelul MEMNUMv1 al lui e25-memoria, oracolul Python) din același text ca memoria 1×
#   python3 sim8_mem.py --brat c --samanta 1 --model /home/claude/sim8-date/model-c1.pt --parti m1,v,m4,m16,f2,q2,tab
import argparse, json, os, sys, time
import torch
import torch.nn.functional as F

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-memoria", "oracol"))
from model import Model  # noqa: E402
import bpe  # noqa: E402
import numarari_ref as NR  # noqa: E402

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True, choices=["a", "c"])
p.add_argument("--samanta", type=int, required=True)
p.add_argument("--model", required=True)
p.add_argument("--date", default="/home/claude/sim8-date")
p.add_argument("--rez", default=os.path.join(AICI, "..", "rezultate", "sim8"))
p.add_argument("--parti", default="m1,v,m4,m16,f2,q2,tab")
p.add_argument("--fire", type=int, default=2)
p.add_argument("--proba-test", type=int, default=0, help="doar pentru încercarea codului: primii N oameni de probă/reglaj")
p.add_argument("--noi-test", type=int, default=0, help="doar pentru încercarea codului: câți oameni noi")
a = p.parse_args()
torch.set_num_threads(a.fire)
FER = 128
T0 = time.time()

lume = json.load(open(os.path.join(a.date, "lume.json")))
s8 = json.load(open(os.path.join(a.date, "sim8-lume.json")))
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
NOI = s8["bio_noi"][:a.noi_test] if a.noi_test else s8["bio_noi"]
N4 = min(6600, len(NOI))
ATR = ["data", "oras", "univ", "spec", "firma", "oras_f"]
QA1, QA2 = lume["qa"], s8["qa2"]
BR = "b" if a.brat == "a" else "c"
os.makedirs(a.rez, exist_ok=True)


def qa_tok(q):
    return cod.codeaza(q["q"]), cod.codeaza(q["r"]) + NL


@torch.no_grad()
def stari(seqs, cu_logits=False, de_la=None):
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
                LP[i] = lp[j, de_la[i]:n].clone()
    return K, LP


# ---------- memoria de vecini ----------
def texte_1x(bio_de=None):
    """Memoria lui SIM-7: (a)→(b): cele 2.200 de biografii + întrebările celor 1.000 de învățare; (c): biografiile și întrebările
    celor 1.000 de învățare + biografiile celor de probă și de reglaj. bio_de(i) schimbă textul biografiei (partea f2)."""
    bio_de = bio_de or (lambda i: lume["bio1"][i])
    oameni_bio = list(range(len(lume["oameni"]))) if a.brat == "a" else inv + lume["proba"] + lume["reglaj"]
    out = [(cod.codeaza(bio_de(i)) + NL, i, 0) for i in oameni_bio]
    for i in inv:
        for q in QA1[i]:
            iq, ir = qa_tok(q)
            out.append((iq + ir, i, 1))
    return out


@torch.no_grad()
def fa_memoria(tx):
    """Cheile direct într-un tablou alocat o dată (la 16× sunt ~2 milioane de chei; fără copii în plus)."""
    n = sum(len(t) - 1 for t, _, _ in tx)
    chei = torch.empty((n, 256)); val = torch.empty(n, dtype=torch.long)
    om = torch.empty(n, dtype=torch.long); fel = torch.empty(n, dtype=torch.long)
    poz = 0
    for s in range(0, len(tx), 256):
        bucata = tx[s:s + 256]
        L = max(len(t) for t, _, _ in bucata)
        x = torch.tensor([t + [0] * (L - len(t)) for t, _, _ in bucata])
        model(x)
        k = prins["k"]
        for j, (t, o, f) in enumerate(bucata):
            m = len(t) - 1
            chei[poz:poz + m] = k[j, :m]
            val[poz:poz + m] = torch.tensor(t[1:]); om[poz:poz + m] = o; fel[poz:poz + m] = f
            poz += m
    n2 = torch.empty(n)
    for c0 in range(0, n, 65536):   # pe bucăți: (chei * chei) întreg ar mai cere încă o dată toată memoria
        n2[c0:c0 + 65536] = (chei[c0:c0 + 65536] ** 2).sum(1)
    return {"chei": chei, "n2": n2, "val": val, "om": om, "fel": fel}


def taie(M, n):
    return {x: v[:n] for x, v in M.items()}


@torch.no_grad()
def vecini(Q, M, k):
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


# ---------- memoria numărată (tabelul lui e25-memoria) ----------
class Numarata:
    """Tabelul MEMNUMv1 (oracolul Python al lui e25-memoria: numărarea, fișierul, citirea) și prezicerea pe tot vocabularul,
    scrisă aici vectorizat cu aceeași formulă: p_k = (cnt_k + α·p_{k−1}) / (tot_k + α), coborârea când lipsește contextul."""
    def __init__(self, tx):
        simb = [t for s, _, _ in tx for t in s]
        self.octeti = NR.serializeaza(simb, V, 4)
        self.T = NR.Tabel(self.octeti)
        self.N = len(simb)
        self.uni = torch.tensor(self.T.uni, dtype=torch.float64)

    def dist(self, ctx, alfa):
        p = torch.full((V,), 1.0 / V, dtype=torch.float64)
        p = (self.uni + alfa * p) / (float(self.N) + alfa)
        for k in range(1, 5):
            if len(ctx) < k:
                break
            e = self.T.niv[k].get(NR.cheie(ctx[len(ctx) - k:]))
            if e is None:
                break
            tot, urm = e
            c = torch.zeros(V, dtype=torch.float64)
            c[list(urm.keys())] = torch.tensor(list(urm.values()), dtype=torch.float64)
            p = (c + alfa * p) / (float(tot) + alfa)
        return p

    def verifica(self, ctxs, alfa=0.1):
        """Prezicerea vectorizată față de Tabel.prob al oracolului, pe câteva poziții și simboluri."""
        dif = 0.0
        for ctx in ctxs:
            pv = self.dist(ctx, alfa)
            for y in list(range(0, V, 97)) + [int(pv.argmax())]:
                dif = max(dif, abs(float(pv[y]) - self.T.prob(ctx, y, alfa)))
        return dif


# ---------- reglajul și verificarea: cu prefixul bun ----------
KS = [1, 4, 8, 16, 32, 64]
LAMBDE = [0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
TAUS = [0.25, 0.5, 1.0, 2.0, 4.0]
ALFE = [0.01, 0.1, 1.0, 10.0]


@torch.no_grad()
def pregateste(oameni, QA):
    qs = [(i, q) for i in oameni for q in QA[i]]
    seqs = [sum(qa_tok(q), []) for _, q in qs]
    lqs = [len(qa_tok(q)[0]) for _, q in qs]
    K, LP = stari(seqs, cu_logits=True, de_la=[lq - 1 for lq in lqs])
    Q, P, tinta, cui, pozitie, ctxs = [], [], [], [], [], []
    for n, ((i, q), s) in enumerate(zip(qs, seqs)):
        lq = lqs[n]
        Q.append(K[n][lq - 1:len(s) - 1]); P.append(LP[n][:len(s) - lq].exp())
        tinta.append(torch.tensor(s[lq:])); cui += [n] * (len(s) - lq); pozitie += list(range(len(s) - lq))
        ctxs += [s[:lq + j] for j in range(len(s) - lq)]
    return {"qs": qs, "Q": torch.cat(Q).float(), "P": torch.cat(P), "tinta": torch.cat(tinta), "cui": torch.tensor(cui),
            "poz": torch.tensor(pozitie), "ctxs": ctxs}


def exacte(ok, X):
    return torch.zeros(len(X["qs"])).scatter_reduce_(0, X["cui"], ok, "amin", include_self=False)


@torch.no_grad()
def cu_prefix(X, M, ks, taus_rel, lambde, med=None):
    d, v, om, fel = vecini(X["Q"], M, max(ks))
    if med is None:
        med = float(d[:, 0].median())
    rez = {}
    for k in ks:
        for tr in taus_rel:
            pv = p_vecini(d, v, k, tr * med)
            for lam in lambde:
                ok = (((1 - lam) * X["P"] + lam * pv).argmax(1) == X["tinta"]).float()
                rez[(k, tr, lam)] = float(exacte(ok, X).mean())
    return rez, med, (d, v, om, fel)


def diagnostic(X, vec, k, tr, lam, med):
    """Pe atribut și pe poziția din răspuns: cât de des cel mai apropiat vecin e din biografia aceluiași om / din biografia
    altcuiva / dintr-o întrebare (învățată) a altcuiva; cât de des e omul bun printre primii 8 / 64; simbolul bun ales."""
    d, v, om, fel = vec
    om_q = torch.tensor([X["qs"][int(c)][0] for c in X["cui"]])
    atr_q = [X["qs"][int(c)][1]["atr"] for c in X["cui"]]
    pv = p_vecini(d, v, k, tr * med)
    ok = (((1 - lam) * X["P"] + lam * pv).argmax(1) == X["tinta"])
    ok_model = (X["P"].argmax(1) == X["tinta"])
    ok_vecini = (pv.argmax(1) == X["tinta"])
    acelasi = (om == om_q[:, None]) & (fel == 0)
    out = {}
    for t in ATR:
        for j in range(4):
            sel = torch.tensor([at == t for at in atr_q]) & (X["poz"] == j)
            if sel.sum() == 0:
                continue
            s = sel
            out[f"{t}/{j}"] = {
                "n": int(s.sum()),
                "vecin1_bio_acelasi_om": round(float(acelasi[s, 0].float().mean()), 4),
                "vecin1_bio_alt_om": round(float(((fel[s, 0] == 0) & ~acelasi[s, 0]).float().mean()), 4),
                "vecin1_intrebare": round(float((fel[s, 0] == 1).float().mean()), 4),
                "acelasi_om_in_8": round(float(acelasi[s, :8].any(1).float().mean()), 4),
                "acelasi_om_in_64": round(float(acelasi[s, :64].any(1).float().mean()), 4),
                "bun_model": round(float(ok_model[s].float().mean()), 4),
                "bun_vecini": round(float(ok_vecini[s].float().mean()), 4),
                "bun_amestec": round(float(ok[s].float().mean()), 4)}
    return out


def alege(rez):
    best = max(rez.values())
    cand = [c for c, v in rez.items() if v == best]
    return min(cand, key=lambda c: (c[2], c[0], c[1])), best


# ---------- nota pe probă: alegere lacomă reală ----------
@torch.no_grad()
def nota_lacoma(oameni, QA, M=None, k=1, tau=1.0, lam=0.0, tab=None, alfa=0.1):
    """M: memoria de vecini (sau None); tab: memoria numărată (sau None). Cu lam = 0 se ia exact modelul."""
    pe_atr, bune, tot, raspunsuri = {}, 0, 0, []
    grupe = {}
    for i in oameni:
        for q in QA[i]:
            iq = cod.codeaza(q["q"])
            grupe.setdefault(len(iq), []).append((iq, q, i))
    for L in sorted(grupe):
        el = grupe[L]
        for s in range(0, len(el), 256):
            bucata = el[s:s + 256]
            x = torch.tensor([iq for iq, _, _ in bucata])
            gata = [None] * len(bucata)
            gen_ = [[] for _ in bucata]
            for _ in range(16):
                y = model(x[:, -FER:])[:, -1]
                if M is not None and lam > 0:
                    act = torch.tensor([g is None for g in gata])
                    pm = torch.softmax(y.float(), -1)
                    q_ = prins["k"][act, -1].float()
                    d, v, _, _ = vecini(q_, M, k)
                    pm[act] = (1 - lam) * pm[act] + lam * p_vecini(d, v, k, tau)
                    nxt = pm.argmax(-1)
                elif tab is not None and lam > 0:
                    pm = torch.softmax(y.double(), -1)
                    for j in range(len(bucata)):
                        if gata[j] is None:
                            pm[j] = (1 - lam) * pm[j] + lam * tab.dist(x[j].tolist(), alfa)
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
            for j, (_, q, i) in enumerate(bucata):
                ok = gata[j] is not None and cod.decodeaza(gen_[j]).strip() == q["r"].strip()
                tinta = cod.codeaza(q["r"])
                raspunsuri.append({"om": i, "atr": q["atr"], "ok": bool(ok),
                                   "bucati_bune": [int(j_ < len(gen_[j]) and gen_[j][j_] == t_) for j_, t_ in enumerate(tinta)]})
                s_ = pe_atr.setdefault(q["atr"], [0, 0])
                s_[0] += ok; s_[1] += 1
                bune += ok; tot += 1
    return {"exact": round(bune / tot, 4), "pe_atribut": {k_: round(v_[0] / v_[1], 4) for k_, v_ in pe_atr.items()}}, raspunsuri


def regleaza(M, QA, med=None):
    X = pregateste(rgl, QA)
    rez, med, _ = cu_prefix(X, M, KS, TAUS, LAMBDE, med)
    (k, tr, lam), best = alege(rez)
    largit = False
    if k == max(KS) or tr == max(TAUS):
        largit = True
        rez2, _, _ = cu_prefix(X, M, KS + [128, 256], TAUS + [8.0, 16.0], LAMBDE, med)
        rez.update(rez2)
        (k, tr, lam), best = alege(rez)
    return {"k": k, "tau_rel": tr, "lambda": lam}, best, med, rez, largit


def formulare_data(i):
    return s8["sabloane_bio1"][i]["data"]   # 0..4, în ordinea din genereaza7.py (3 = „Pe {X} s-a născut {N}.”)


def scrie(nume, d):
    d.update({"brat": BR, "model_brat": a.brat, "samanta": a.samanta, "SIMULARE": "procesor, model 4 x 256",
              "proba_test": a.proba_test})
    cale = os.path.join(a.rez, f"{nume}-{BR}{a.samanta}.json")
    json.dump(d, open(cale, "w"), indent=1, ensure_ascii=False)
    print(json.dumps({"parte": nume, **{x: d.get(x) for x in ("chei", "ales", "proba_cu_memorie", "proba_fara_memorie",
                                                               "paza_lambda0_identic", "sec")}}, ensure_ascii=False), flush=True)


def parte_vecini(nume, M, QA, extra=None, paza=False, diag_data=False):
    t1 = time.time()
    ales, best, med, rez, largit = regleaza(M, QA)
    k, tr, lam = ales["k"], ales["tau_rel"], ales["lambda"]
    n_mem, r_mem = nota_lacoma(prb, QA, M, k, tr * med, lam)
    n_fara, r_fara = nota_lacoma(prb, QA)
    out = {"chei": int(M["chei"].shape[0]), "GB_chei_f32": round(M["chei"].shape[0] * 256 * 4 / 1e9, 3),
           "mediana_d1_reglaj": round(med, 4), "ales": ales, "largit": largit, "reglaj_exact_ales": round(best, 4),
           "reglaj_cel_mai_bun_pe_lambda": {str(l): round(max(v for c, v in rez.items() if c[2] == l), 4) for l in LAMBDE},
           "proba_cu_memorie": n_mem, "proba_fara_memorie": n_fara}
    if paza:
        n_l0, r_l0 = nota_lacoma(prb, QA, M, k, tr * med, 0.0 + 1e-300)   # drumul cu memorie, ponderea practic 0
        out["paza_lambda0_identic"] = [r["ok"] for r in r_l0] == [r["ok"] for r in r_fara]
        Xp = pregateste(prb, QA)
        rez_p, _, vec = cu_prefix(Xp, M, [k], [tr], [0.0, lam], med)
        out["proba_cu_prefix"] = {"lambda0": round(rez_p[(k, tr, 0.0)], 4), "ales": round(rez_p[(k, tr, lam)], 4)}
        out["diagnostic_proba"] = diagnostic(Xp, vec, k, tr, lam, med)
    if diag_data:
        # data nașterii: bucățile (ziua, luna, anul) la alegerea lacomă, și nota pe formularea propoziției cu data din biografie
        for eticheta, rr in (("cu_memorie", r_mem), ("fara_memorie", r_fara)):
            dd = [r for r in rr if r["atr"] == "data"]
            out[f"data_{eticheta}"] = {
                "bucati_bune": [round(sum(r["bucati_bune"][j] for r in dd if len(r["bucati_bune"]) > j) / len(dd), 4) for j in range(3)],
                "lungimi_raspuns": {str(L): sum(1 for r in dd if len(r["bucati_bune"]) == L) for L in range(1, 6)},
                "pe_formulare": {str(f): (lambda s: {"n": len(s), "exact": round(sum(r["ok"] for r in s) / max(1, len(s)), 4),
                                                      "ziua": round(sum(r["bucati_bune"][0] for r in s) / max(1, len(s)), 4),
                                                      "luna": round(sum(r["bucati_bune"][1] for r in s if len(r["bucati_bune"]) > 1) / max(1, len(s)), 4)})(
                    [r for r in dd if formulare_data(r["om"]) == f]) for f in range(5)}}
        out["raspunsuri_proba_ok"] = "".join("1" if r["ok"] else "0" for r in r_mem)
    if extra:
        out.update(extra)
    out["sec"] = round(time.time() - t1, 1)
    scrie(nume, out)
    return out


parti = a.parti.split(",")
tx1 = texte_1x()
if any(x in parti for x in ("m1", "q2", "m4", "m16")):
    if "m4" in parti or "m16" in parti:
        assert a.brat == "c"
        # biografiile cu nume noi au ~83 de simboluri (față de ~60): numele noi se taie în mai multe bucăți; 9 din 33.000 trec de
        # fereastra de 128 și se taie la 128 de simboluri (se pierd doar ultimele simboluri ale ultimei propoziții)
        tx = tx1 + [((cod.codeaza(b) + NL)[:FER], 100000 + j, 0) for j, b in enumerate(NOI)]
    else:
        tx = tx1
    M = fa_memoria(tx)
    n1 = sum(len(t) - 1 for t, _, _ in tx1)
    n4 = n1 + sum(len(t) - 1 for t, _, _ in tx[len(tx1):len(tx1) + N4])
    M1 = taie(M, n1)
    if "m1" in parti:
        parte_vecini("m1", M1, QA1, paza=True, diag_data=True, extra={"oameni_in_memorie": 2200})
    if "q2" in parti:
        parte_vecini("q2", M1, QA2, paza=True, extra={"oameni_in_memorie": 2200, "intrebari": "sabloanele noi"})
    if "m4" in parti:
        parte_vecini("m4", taie(M, n4), QA1, extra={"oameni_in_memorie": 2200 + N4})
    if "m16" in parti:
        parte_vecini("m16", M, QA1, extra={"oameni_in_memorie": 2200 + len(NOI)})
    del M, M1
if "v" in parti:
    assert a.brat == "c"
    Mv = fa_memoria(tx1 + [(cod.codeaza(b) + NL, 10000 + j, 0) for j, b in enumerate(s8["bio_vechi"][:a.noi_test or None])])
    parte_vecini("v", Mv, QA1, extra={"oameni_in_memorie": 2200 + len(s8["bio_vechi"][:a.noi_test or None]),
                                      "nume": "doar din listele vechi"})
    del Mv
if "f2" in parti:
    alt = set(lume["proba"]) | set(lume["reglaj"])
    Mf = fa_memoria(texte_1x(lambda i: s8["bio_alt"][i] if i in alt else lume["bio1"][i]))
    parte_vecini("f2", Mf, QA1, extra={"oameni_in_memorie": 2200,
                                       "memorie": "la proba si reglaj: alt sablon pe fiecare propozitie + ordinea amestecata"})
    del Mf
for parte, cheie_bio, descr in (("o2", "bio_ordine", "aceleasi sabloane ca bio1, ordinea amestecata"),
                                ("s2", "bio_sablon", "alt sablon pe fiecare propozitie, ordinea fixa (data prima)")):
    if parte in parti:   # partea (4): care din cele două schimbări din f2 face să iasă data
        alt = set(lume["proba"]) | set(lume["reglaj"])
        Mx = fa_memoria(texte_1x(lambda i: s8[cheie_bio][i] if i in alt else lume["bio1"][i]))
        parte_vecini(parte, Mx, QA1, extra={"oameni_in_memorie": 2200, "memorie": "la proba si reglaj: " + descr})
        del Mx
if "tab" in parti:
    t1 = time.time()
    tb = Numarata(tx1)
    Xr = pregateste(rgl, QA1)
    dif = tb.verifica(Xr["ctxs"][:20])
    Pt = {al: torch.stack([tb.dist(c, al) for c in Xr["ctxs"]]).float() for al in ALFE}
    rez = {}
    for al in ALFE:
        for lam in LAMBDE:
            ok = (((1 - lam) * Xr["P"] + lam * Pt[al]).argmax(1) == Xr["tinta"]).float()
            rez[(al, 0, lam)] = float(exacte(ok, Xr).mean())
    best = max(rez.values())
    al, _, lam = min([c for c, v in rez.items() if v == best], key=lambda c: (c[2], c[0]))
    n_tab, _ = nota_lacoma(prb, QA1, tab=tb, alfa=al, lam=lam)
    n_fara, _ = nota_lacoma(prb, QA1)
    fapte = 2200 * 6
    scrie("tab", {"octeti_tabel": len(tb.octeti), "simboluri_numarate": tb.N, "octeti_pe_fapt": round(len(tb.octeti) / fapte, 1),
                  "dif_max_fata_de_oracol": dif, "ales": {"alfa": al, "lambda": lam}, "reglaj_exact_ales": round(best, 4),
                  "reglaj_cel_mai_bun_pe_lambda": {str(l): round(max(v for c, v in rez.items() if c[2] == l), 4) for l in LAMBDE},
                  "proba_cu_memorie": n_tab, "proba_fara_memorie": n_fara,
                  "octeti_vecini_f32_pe_fapt": round(sum(len(t) - 1 for t, _, _ in tx1) * (256 * 4 + 2) / fapte, 1),
                  "octeti_vecini_8biti_64_pe_fapt": round(sum(len(t) - 1 for t, _, _ in tx1) * (64 + 2) / fapte, 1),
                  "sec": round(time.time() - t1, 1)})
print(json.dumps({"gata": parti, "sec_total": round(time.time() - T0, 1)}), flush=True)
