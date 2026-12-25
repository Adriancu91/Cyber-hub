# e25-sim-d, SIM-DI: nota cu arborele pornit / oprit, pe fiecare felie. Scris de noi.
#   python3 evalDI.py masti                 # stările și măștile arborelui, pe fiecare felie (o dată)
#   python3 evalDI.py model --samanta 1     # modelul: pe fiecare poziție log p(y), masa care iese din arbore
#   python3 evalDI.py tabel                 # tabelul numărat (1…5 simboluri, Witten-Bell) pe aceleași poziții
#   python3 evalDI.py analiza               # alege ε și ponderea pe „reglaj”, scrie ../rezultate/simDI/nota.json
# Lucrul greu stă în /home/claude/di-lucru (nu în hub); în hub intră doar ../rezultate/simDI/*.json (mici).
import argparse, json, math, os, sys, time
import numpy as np
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AICI); sys.path.insert(0, os.path.join(AICI, "..", "cod"))
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("stadiu")
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--date", default="/home/claude/di-date")
p.add_argument("--dict", default="/home/claude/di-dict")
p.add_argument("--lucru", default="/home/claude/di-lucru")
p.add_argument("--modele", default="/home/claude/di-modele")
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
os.makedirs(a.lucru, exist_ok=True)
REZ = os.path.join(AICI, "..", "rezultate", "simDI"); os.makedirs(REZ, exist_ok=True)
FELII = ["reglaj", "proba", "cifre", "cod", "conv"]
V, T, PAS_F = 4096, 128, 64
EPS = [1, 0.5, 0.3, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.001]
ALFA = [0, 0.02, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
MAN = json.load(open(os.path.join(a.date, "manifestDI.json")))


def ids_felie(f):
    return np.fromfile(os.path.join(a.date, f + ".bin"), dtype=np.uint16).astype(np.int64)


def ferestre(N):
    """(început, de la) pentru fiecare fereastră: se notează țintele ids[s+1+de : s+1+T]."""
    out, ultim = [], 0          # ultim = ultimul indice-țintă deja notat
    s = 0
    while True:
        if s + T + 1 > N:
            s = max(0, N - T - 1)
        de = max(0, ultim - s)  # ținta i = s+1+j; notăm j cu s+1+j > ultim
        out.append((s, de))
        ultim = s + T
        if s + T + 1 >= N:
            break
        s += PAS_F
    return out


if a.stadiu == "masti":
    from arboreDI import Arbore, Masti, stari
    t0 = time.time(); A = Arbore(a.dict); t_arb = time.time() - t0
    M = Masti(A, cod.octeti)
    info = {"arbore": A.marime(), "sec_construire_arbore": round(t_arb, 1), "felii": {}}
    for f in FELII:
        ids = ids_felie(f)
        t0 = time.time()
        st = stari(ids.tolist(), cod.octeti)
        unice = {}
        idx = np.array([unice.setdefault(s, len(unice)) for s in st], np.int32)
        lista = sorted(unice, key=unice.get)
        masti = np.stack([M.masca(s) for s in lista])
        dt = time.time() - t0
        np.savez(os.path.join(a.lucru, f + "_masti.npz"), idx=idx, masti=np.packbits(masti, axis=1))
        info["felii"][f] = {"pozitii": len(ids), "stari_unice": len(lista), "sec": round(dt, 1),
                            "ms_pe_simbol": round(1000 * dt / len(ids), 3)}
        print(f, info["felii"][f], flush=True)
    json.dump(info, open(os.path.join(REZ, "arbore.json"), "w"), indent=1)

elif a.stadiu == "model":
    import torch
    import torch.nn.functional as F
    from model import Model
    torch.set_num_threads(a.fire)
    m = Model(vocab=V, d=384, straturi=6, capete=6, fereastra=T)
    st = torch.load(os.path.join(a.modele, "s%d.pt" % a.samanta))
    m.load_state_dict(st["m"]); m.eval()
    info = {"samanta": a.samanta, "pas_model": st["pas"], "felii": {}}
    for f in FELII:
        ids = ids_felie(f); N = len(ids)
        z = np.load(os.path.join(a.lucru, f + "_masti.npz"))
        sidx, pm = z["idx"], z["masti"]
        logp = np.full(N, np.nan, np.float64); pout = np.full(N, np.nan, np.float64)
        fer = ferestre(N)
        t0 = time.time()
        with torch.no_grad():
            for b in range(0, len(fer), 32):
                lot = fer[b:b + 32]
                x = torch.from_numpy(np.stack([ids[s:s + T] for s, _ in lot]))
                lp = F.log_softmax(m(x).double(), -1)
                for k, (s, de) in enumerate(lot):
                    tinte = np.arange(s + 1 + de, s + 1 + T)
                    l = lp[k, de:]
                    logp[tinte] = l.gather(1, torch.from_numpy(ids[tinte])[:, None]).squeeze(1).numpy()
                    mk = torch.from_numpy(np.unpackbits(pm[sidx[tinte]], axis=1)[:, :V].astype(bool))
                    pr = l.exp()
                    pout[tinte] = (pr * (~mk)).sum(1).numpy()
        dt = time.time() - t0
        assert not np.isnan(logp[1:]).any()
        np.savez(os.path.join(a.lucru, "%s_model_s%d.npz" % (f, a.samanta)), logp=logp, pout=pout)
        info["felii"][f] = {"sec_model": round(dt, 1), "ms_pe_simbol_model": round(1000 * dt / (N - 1), 3)}
        print(f, info["felii"][f], flush=True)
    json.dump(info, open(os.path.join(REZ, "model-s%d.json" % a.samanta), "w"), indent=1)

elif a.stadiu == "tabel":
    # Numărări pe tot textul de antrenare: contexte de 0…4 simboluri, cheia exactă în baza 4096 (fără ciocniri: 5 × 12 biți = 60).
    import torch
    torch.set_num_threads(a.fire)
    antr = ids_felie("antr"); N = len(antr)
    t0 = time.time()
    uni = np.bincount(antr, minlength=V).astype(np.float64)
    p0 = (uni + 1) / (N + V)
    big = np.bincount(antr[:-1] * V + antr[1:], minlength=V * V).astype(np.float32).reshape(V, V)
    big_c = big.sum(1).astype(np.float64); big_u = (big > 0).sum(1).astype(np.float64)
    ordine = {}
    for k in (2, 3, 4):          # lungimea contextului
        key = np.zeros(N - k, np.int64)
        for j in range(k):
            key = key * V + antr[j:N - k + j]
        g = key * V + antr[k:N]
        gu, gc = np.unique(g, return_counts=True)
        cu, ci, cc = np.unique(gu // V, return_index=True, return_counts=True)
        tot = np.add.reduceat(gc, ci).astype(np.float64)
        ordine[k] = (gu, gc.astype(np.float64), cu, ci, cc.astype(np.float64), tot)
        print("ordinul", k, "n-grame", len(gu), flush=True)
    t_constr = time.time() - t0
    mib = (big.nbytes + sum(o[0].nbytes + o[1].nbytes + o[2].nbytes + o[3].nbytes + o[4].nbytes + o[5].nbytes
                            for o in ordine.values())) / 2 ** 20
    info = {"sec_construire": round(t_constr, 1), "MiB_in_RAM": round(mib, 1), "felii": {}}
    bigt = torch.from_numpy(big)
    for f in FELII:
        ids = ids_felie(f); Nf = len(ids)
        z = np.load(os.path.join(a.lucru, f + "_masti.npz"))
        sidx, pm = z["idx"], z["masti"]
        pos = np.arange(1, Nf)
        y = ids[pos]
        t0 = time.time()
        # ordinul 0 și 1
        py = p0[y]
        po = np.zeros(len(pos))
        for b in range(0, len(pos), 4096):
            pp = pos[b:b + 4096]
            mk = torch.from_numpy(np.unpackbits(pm[sidx[pp]], axis=1)[:, :V].astype(bool))
            po[b:b + 4096] = ((~mk).double() * torch.from_numpy(p0)[None]).sum(1).numpy()
            prev = ids[pp - 1]
            rows = bigt[torch.from_numpy(prev)].double()
            s_out = (rows * (~mk)).sum(1).numpy()
            c, u = big_c[prev], big_u[prev]
            cy = big[prev, ids[pp]].astype(np.float64)
            ok = c > 0
            py[b:b + 4096] = np.where(ok, (cy + u * py[b:b + 4096]) / np.maximum(c + u, 1), py[b:b + 4096])
            po[b:b + 4096] = np.where(ok, (s_out + u * po[b:b + 4096]) / np.maximum(c + u, 1), po[b:b + 4096])
        for k in (2, 3, 4):
            gu, gc, cu, ci, cc, tot = ordine[k]
            val = pos >= k
            pk = pos[val]
            key = np.zeros(len(pk), np.int64)
            for j in range(k):
                key = key * V + ids[pk - k + j]
            r = np.searchsorted(cu, key)
            r = np.minimum(r, len(cu) - 1)
            gas = cu[r] == key
            c = np.where(gas, tot[r], 0.0); u = np.where(gas, cc[r], 0.0)
            gy = key * V + ids[pk]
            ry = np.minimum(np.searchsorted(gu, gy), len(gu) - 1)
            cy = np.where(gu[ry] == gy, gc[ry], 0.0)
            # masa care iese: suma numărărilor continuărilor care ies din arbore, pe bucăți
            s_out = np.zeros(len(pk))
            w = np.nonzero(gas)[0]
            for b in range(0, len(w), 20000):
                ww = w[b:b + 20000]
                st0, ln = ci[r[ww]], cc[r[ww]].astype(np.int64)
                rep = np.repeat(np.arange(len(ww)), ln)
                off = np.arange(ln.sum()) - np.repeat(np.cumsum(ln) - ln, ln)
                gi = np.repeat(st0, ln) + off
                tt = (gu[gi] % V).astype(np.int64)
                rows = pm[sidx[pk[ww]]]
                bit = (rows[rep, tt >> 3] >> (7 - (tt & 7))) & 1
                s_out[ww] = np.bincount(rep, weights=gc[gi] * (bit == 0), minlength=len(ww))
            pyv, pov = py[pos >= k], po[pos >= k]
            pyv = np.where(gas, (cy + u * pyv) / np.maximum(c + u, 1), pyv)
            pov = np.where(gas, (s_out + u * pov) / np.maximum(c + u, 1), pov)
            py[pos >= k], po[pos >= k] = pyv, pov
        dt = time.time() - t0
        full_py = np.full(Nf, np.nan); full_po = np.full(Nf, np.nan)
        full_py[1:], full_po[1:] = py, po
        np.savez(os.path.join(a.lucru, f + "_tabel.npz"), py=full_py, pout=full_po)
        info["felii"][f] = {"sec": round(dt, 1)}
        print(f, info["felii"][f], flush=True)
    json.dump(info, open(os.path.join(REZ, "tabel.json"), "w"), indent=1)

elif a.stadiu == "analiza":
    LN2 = math.log(2)

    def bpo(lp, f):
        return float(-lp[1:].sum() / LN2 / MAN["felii"][f]["octeti"])

    def cu_arbore(py, pout, iese, eps):
        # p'(y) = p(y) · (ε dacă y iese) / (1 − P_out + ε · P_out)
        return np.log(py) + iese * math.log(eps) - np.log(1 - pout + eps * pout)

    rez = {"eps_lista": EPS, "alfa_lista": ALFA, "seminte": {}}
    sem = sorted(int(x.split("_s")[1].split(".")[0]) for x in os.listdir(a.lucru) if x.startswith("proba_model_s"))
    tab = {f: np.load(os.path.join(a.lucru, f + "_tabel.npz")) for f in FELII} if os.path.exists(
        os.path.join(a.lucru, "proba_tabel.npz")) else None
    iese, toate_ies = {}, {}
    for f in FELII:
        z = np.load(os.path.join(a.lucru, f + "_masti.npz"))
        mk = np.unpackbits(z["masti"], axis=1)[:, :V].astype(bool)
        ids = ids_felie(f)
        iese[f] = (~mk[z["idx"], ids]).astype(np.float64)
        toate_ies[f] = ~mk.any(1)[z["idx"]]
    for s in sem:
        R = {}
        md = {f: np.load(os.path.join(a.lucru, "%s_model_s%d.npz" % (f, s))) for f in FELII}
        # 1) modelul singur ± arbore; ε ales pe reglaj
        def note(eps, f, alfa=0.0):
            py, po = np.exp(md[f]["logp"]), md[f]["pout"]
            if alfa > 0:
                py = (1 - alfa) * py + alfa * tab[f]["py"]; po = (1 - alfa) * po + alfa * tab[f]["pout"]
            py, po = py.copy(), np.clip(po, 0, 1)
            py[0], po[0] = 1.0, 0.0
            return bpo(cu_arbore(py, po, iese[f], eps), f)
        reg = {e: note(e, "reglaj") for e in EPS}
        e_best = min(reg, key=reg.get)
        R["reglaj_eps"] = {str(e): round(v, 5) for e, v in reg.items()}
        R["eps_ales"] = e_best
        R["felii"] = {}
        for f in FELII:
            b0, b1 = note(1, f), note(e_best, f)
            R["felii"][f] = {"bpo_model": round(b0, 5), "bpo_cu_arbore": round(b1, 5),
                             "castig_pct": round(100 * (b0 - b1) / b0, 3),
                             "masa_iese_medie": round(float(np.nanmean(md[f]["pout"][1:][~toate_ies[f][1:]])), 4),
                             "pozitii_y_iese_pct": round(100 * float(iese[f][1:][~toate_ies[f][1:]].mean()), 2),
                             "pozitii_cuvant_deja_iesit_pct": round(100 * float(toate_ies[f][1:].mean()), 2)}
        # 2) peste tabelul numărat: α ales pe reglaj cu ε = 1, apoi ε ales pe reglaj cu acel α
        if tab is not None:
            ra = {al: note(1, "reglaj", al) for al in ALFA}
            al = min(ra, key=ra.get)
            re2 = {e: note(e, "reglaj", al) for e in EPS}
            e2 = min(re2, key=re2.get)
            R["tabel"] = {"reglaj_alfa": {str(k): round(v, 5) for k, v in ra.items()}, "alfa_ales": al, "eps_ales": e2,
                          "reglaj_eps": {str(k): round(v, 5) for k, v in re2.items()}, "felii": {}}
            for f in FELII:
                b0, bt, btt = note(1, f), note(1, f, al), note(e2, f, al)
                R["tabel"]["felii"][f] = {"bpo_model": round(b0, 5), "bpo_cu_tabel": round(bt, 5),
                                          "bpo_tabel_si_arbore": round(btt, 5),
                                          "castig_tabel_pct": round(100 * (b0 - bt) / b0, 3),
                                          "castig_arbore_peste_tabel_pct": round(100 * (bt - btt) / bt, 3)}
        rez["seminte"][str(s)] = R
    json.dump(rez, open(os.path.join(REZ, "nota.json"), "w"), indent=1)
    print(json.dumps(rez, indent=1)[:4000])
