# e25-sim-b, SIM-6c: costul vecinilor (sim6c/PREDICTIE.md). SIMULARE pe procesor. Scris de noi; idei publice folosite doar ca idee:
# componentele principale (PCA), numere pe 8 biți cu scară pe coloană, împărțirea pe grupe cu k-means și căutarea doar în grupele
# cele mai apropiate (ideea veche, publică, a „fișierului inversat”). Fără cod preluat.
#   python3 sim6c.py pregateste --d /home/claude/sim6b --s 1            (PCA, cheile mici, grupele; din eșantionul de 200.000 din A)
#   python3 sim6c.py cauta --d /home/claude/sim6b --s 1 --fel mici --iesire DIR             (exact, chei 64 × 8 biți)
#   python3 sim6c.py cauta --d /home/claude/sim6b --s 1 --fel grupe --p 8 --iesire DIR      (cheile întregi, 8 din 1.024 de grupe)
#   python3 sim6c.py cauta ... --fel mici-grupe --p 8                                         (amândouă)
# Ieșirea are aceeași formă ca sim6.py cauta (R1-vec.*.npz, P1-vec.*.npz cu d0/v0 = doar A, d1/v1 = A + B), ca note6b.py s-o citească.
import argparse, json, os, time
import numpy as np
import torch

torch.set_num_threads(2)
DIM, K = 64, 256
G, NES = int(os.environ.get("SIM6C_G", 1024)), int(os.environ.get("SIM6C_NES", 200_000))   # doar testul mic le schimbă


def esantion(d, s):
    A = np.load(os.path.join(d, "A%d.chei.npy" % s), mmap_mode="r")
    idx = np.sort(np.random.default_rng(25).choice(A.shape[0], NES, replace=False))
    return torch.from_numpy(np.asarray(A[idx], dtype=np.float32))


def pregateste(a):
    d, s = a.d, a.s
    X = esantion(d, s)
    t0 = time.time()
    # 1) PCA pe eșantion: media, cele mai mari 64 de direcții, scara pe coloană pentru 8 biți
    mu = X.mean(0)
    Xc = X - mu
    val, vec = torch.linalg.eigh(Xc.t() @ Xc / X.shape[0])
    W = vec[:, torch.argsort(val, descending=True)[:DIM]].contiguous()
    Y = Xc @ W
    sc = Y.abs().max(0).values / 127.0
    pastrat = float(val.sort(descending=True).values[:DIM].sum() / val.sum())
    # 2) k-means pe eșantion (cheile întregi), 10 treceri
    g = torch.Generator().manual_seed(25)
    C = X[torch.randperm(X.shape[0], generator=g)[:G]].clone()
    xn = (X * X).sum(1)
    for it in range(10):
        dd = xn[:, None] - 2 * X @ C.t() + (C * C).sum(1)[None, :]
        lab = dd.argmin(1)
        cnt = torch.bincount(lab, minlength=G).float()
        Cn = torch.zeros_like(C).index_add_(0, lab, X)
        gol = cnt == 0
        C = torch.where(gol[:, None], X[torch.randint(0, X.shape[0], (G,), generator=g)], Cn / cnt.clamp_min(1)[:, None])
    np.savez(os.path.join(d, "c%d-pregatit.npz" % s), mu=mu.numpy(), W=W.numpy(), sc=sc.numpy(), C=C.numpy())
    info = {"pca_varianta_pastrata": round(pastrat, 4), "grupe_goale_ultima_trecere": int(gol.sum()), "sec_pca_kmeans": round(time.time() - t0, 1)}
    # 3) cheile mici și grupa fiecărei chei, pentru A și B
    Cn2 = (C * C).sum(1)
    for nume in ("A", "B"):
        Km = np.load(os.path.join(d, "%s%d.chei.npy" % (nume, s)), mmap_mode="r")
        Q8 = np.lib.format.open_memmap(os.path.join(d, "%s%d.chei8.npy" % (nume, s)), mode="w+", dtype=np.int8, shape=(Km.shape[0], DIM))
        GR = np.zeros(Km.shape[0], dtype=np.uint16)
        taiate = 0
        for c0 in range(0, Km.shape[0], 131072):
            x = torch.from_numpy(np.asarray(Km[c0:c0 + 131072], dtype=np.float32))
            y = torch.round(((x - mu) @ W) / sc)
            taiate += int((y.abs() > 127).sum())
            Q8[c0:c0 + x.shape[0]] = y.clamp(-127, 127).to(torch.int8).numpy()
            GR[c0:c0 + x.shape[0]] = (Cn2[None, :] - 2 * x @ C.t()).argmin(1).numpy().astype(np.uint16)
        Q8.flush()
        np.save(os.path.join(d, "%s%d.grupa.npy" % (nume, s)), GR)
        mar = np.bincount(GR, minlength=G)
        info[nume] = {"chei": int(Km.shape[0]), "numere_taiate_la_127": taiate, "grupa_min_med_max": [int(mar.min()), int(np.median(mar)), int(mar.max())]}
    info["sec_total"] = round(time.time() - t0, 1)
    json.dump(info, open(os.path.join(d, "c%d-pregatit.json" % s), "w"), indent=1)
    print(json.dumps(info), flush=True)


@torch.no_grad()
def cauta(a):
    d, s = a.d, a.s
    pr = np.load(os.path.join(d, "c%d-pregatit.npz" % s))
    mu, W, sc, C = (torch.from_numpy(pr[k]) for k in ("mu", "W", "sc", "C"))
    mici = a.fel in ("mici", "mici-grupe")
    grupe = a.fel in ("grupe", "mici-grupe")
    os.makedirs(a.iesire, exist_ok=True)
    for nq, (i0, i1) in (("R", (0, None)), ("P", (0, a.nproba))):
        Qf = torch.from_numpy(np.load(os.path.join(d, "%s%d.chei.npy" % (nq, s)), mmap_mode="r")[i0:i1].astype(np.float32))
        t0 = time.time()
        Q = ((Qf - mu) @ W) if mici else Qf
        qn = (Q * Q).sum(1)
        nQ = Q.shape[0]
        if grupe:
            dc = (C * C).sum(1)[None, :] - 2 * Qf @ C.t()
            pg = torch.topk(dc, a.p, dim=1, largest=False).indices          # grupele cercetate, pe cheile întregi
            perechi_q = torch.arange(nQ).repeat_interleave(a.p)
            perechi_g = pg.reshape(-1)
            ordine = torch.argsort(perechi_g, stable=True)
            perechi_q, perechi_g = perechi_q[ordine], perechi_g[ordine]
            ofq = torch.searchsorted(perechi_g, torch.arange(G + 1))
        best_d = torch.full((nQ, K), float("inf")); best_v = torch.zeros((nQ, K), dtype=torch.int64)
        rez, nk = {}, 0
        for mi, nume in enumerate(("A", "B")):
            Vm = torch.from_numpy(np.load(os.path.join(d, "%s%d.val.npy" % (nume, s))).astype(np.int64))
            if mici:
                Km = np.load(os.path.join(d, "%s%d.chei8.npy" % (nume, s)))           # 64 × 8 biți, în RAM
            else:
                Km = np.load(os.path.join(d, "%s%d.chei.npy" % (nume, s)), mmap_mode="r" if not grupe else None)
            tk = (lambda r: torch.from_numpy(np.asarray(r, dtype=np.float32)) * sc) if mici else \
                 (lambda r: torch.from_numpy(np.asarray(r, dtype=np.float32)))
            if not grupe:   # căutare exactă, ca sim6.py
                for c0 in range(0, Km.shape[0], 131072):
                    Kc = tk(Km[c0:c0 + 131072]); kn = (Kc * Kc).sum(1); vc = Vm[c0:c0 + 131072]
                    for q0 in range(0, nQ, 2048):
                        dd = torch.addmm(kn[None, :], Q[q0:q0 + 2048], Kc.t(), beta=1.0, alpha=-2.0)
                        dd.add_(qn[q0:q0 + 2048, None])
                        td, ti = torch.topk(dd, K, dim=1, largest=False, sorted=False)
                        cd = torch.cat([best_d[q0:q0 + 2048], td], 1); cv = torch.cat([best_v[q0:q0 + 2048], vc[ti]], 1)
                        bd, bi = torch.topk(cd, K, dim=1, largest=False, sorted=False)
                        best_d[q0:q0 + 2048] = bd; best_v[q0:q0 + 2048] = cv.gather(1, bi)
                    nk += Kc.shape[0]
            else:
                GR = torch.from_numpy(np.load(os.path.join(d, "%s%d.grupa.npy" % (nume, s))).astype(np.int64))
                ok = torch.argsort(GR, stable=True)
                ofk = torch.searchsorted(GR[ok], torch.arange(G + 1))
                for g in range(G):
                    q = perechi_q[ofq[g]:ofq[g + 1]]
                    if q.numel() == 0 or ofk[g + 1] == ofk[g]:
                        continue
                    rows = ok[ofk[g]:ofk[g + 1]].numpy()
                    Kc = tk(Km[rows]); kn = (Kc * Kc).sum(1); vc = Vm[rows]
                    dd = torch.addmm(kn[None, :], Q[q], Kc.t(), beta=1.0, alpha=-2.0); dd.add_(qn[q, None])
                    kk = min(K, Kc.shape[0])
                    td, ti = torch.topk(dd, kk, dim=1, largest=False, sorted=False)
                    cd = torch.cat([best_d[q], td], 1); cv = torch.cat([best_v[q], vc[ti]], 1)
                    bd, bi = torch.topk(cd, K, dim=1, largest=False, sorted=False)
                    best_d[q] = bd; best_v[q] = cv.gather(1, bi)
                    nk += Kc.shape[0] * q.numel()
            o = torch.sort(best_d, 1)
            rez[mi] = (o.values.clamp_min(0).numpy().astype(np.float32), best_v.gather(1, o.indices).numpy().astype(np.uint16))
            del Km
        sec = time.time() - t0
        iesire = os.path.join(a.iesire, "%s%d-vec" % (nq, s))
        np.savez(iesire + ".%d-%d.npz" % (0, nQ), **{"d%d" % m: rez[m][0] for m in rez}, **{"v%d" % m: rez[m][1] for m in rez})
        print(json.dumps({"gata": iesire, "bucata": [0, nQ], "sec": round(sec, 1), "fel": a.fel, "p": a.p,
                          "chei_comparate_pe_intrebare": round(nk / nQ) if grupe else None}), flush=True)
    # legăturile pentru note6b.py (aceleași fișiere ale modelului)
    for f in os.listdir(d):
        if f.split(".")[0] in ("R%d" % s, "P%d" % s, "A%d" % s, "B%d" % s) and f.endswith((".lp.npy", ".val.npy", ".poz.npy")):
            dst = os.path.join(a.iesire, f)
            if not os.path.exists(dst):
                os.symlink(os.path.join(d, f), dst)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("ce"); p.add_argument("--d", default="/home/claude/sim6b"); p.add_argument("--s", type=int, default=1)
    p.add_argument("--fel", default="mici"); p.add_argument("--p", type=int, default=8)
    p.add_argument("--nproba", type=int, default=20480); p.add_argument("--iesire")
    a = p.parse_args()
    {"pregateste": pregateste, "cauta": cauta}[a.ce](a)
