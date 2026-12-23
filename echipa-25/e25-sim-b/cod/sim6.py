# e25-sim-b, SIM-6: „vecinii din RAM” la 4 × 256 (fișa echipa-25/e25-cercetas/fise/A-vecini.md).
# SIMULARE pe procesor, model mic. Scris de noi; ideea (amestecul modelului cu vecinii cei mai apropiați ai
# stării ascunse) din lucrarea publică Khandelwal et al. 2019 (arXiv 1911.00172), fără cod preluat.
#   python3 sim6.py chei   --model m1.pt --text antr.bin --pas 128 --iesire D/A1      (magazia: toate pozițiile)
#   python3 sim6.py chei   --model m1.pt --text proba.bin --pas 129 --ferestre 160 --iesire D/P1   (întrebări)
#   python3 sim6.py cauta  --intrebari D/P1 --magazii D/A1,D/B1 --iesire D/P1-vec --bucata 0:10240
#   python3 sim6.py noteaza ...   (vezi note6.py)
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model

torch.set_num_threads(2)
FER = 128


def incarca(cale):
    st = torch.load(cale, weights_only=False)
    m = Model(straturi=st["straturi"]); m.load_state_dict(st["model"]); m.eval()
    return m


@torch.no_grad()
def chei(a):
    model = incarca(a.model)
    txt = torch.from_numpy(np.fromfile(a.text, dtype=np.uint16).astype(np.int64))
    nfer = (txt.numel() - FER - 1) // a.pas + 1
    if a.ferestre:
        nfer = min(nfer, a.ferestre)
    N = nfer * FER
    K = np.lib.format.open_memmap(a.iesire + ".chei.npy", mode="w+", dtype=np.float16, shape=(N, 256))
    V = np.zeros(N, dtype=np.uint16)
    LP = np.zeros(N, dtype=np.float32)   # log p_model(ținta), logaritm natural
    prins = {}
    h = model.blocuri[-1].ln2.register_forward_hook(lambda mod, i, o: prins.__setitem__("k", o))
    t0 = time.time()
    for s in range(0, nfer, 32):
        st = torch.arange(s, min(nfer, s + 32)) * a.pas
        x = torch.stack([txt[int(i):int(i) + FER + 1] for i in st])
        if a.pas == FER:   # magazia: doar cheile (fără capul de ieșire, ca să meargă mai repede)
            xi = x[:, :-1]
            hh = model.tok(xi) + model.poz(torch.arange(FER))
            for b in model.blocuri[:-1]:
                hh = b(hh)
            bl = model.blocuri[-1]
            # partea de atenție a ultimului bloc, apoi ln2 = cheia (aceeași ca în Bloc.forward)
            B_, T_, D_ = hh.shape
            q, kk, v = bl.qkv(bl.ln1(hh)).split(D_, dim=2)
            q, kk, v = (t.view(B_, T_, bl.capete, -1).transpose(1, 2) for t in (q, kk, v))
            at = F.scaled_dot_product_attention(q, kk, v, is_causal=True).transpose(1, 2).reshape(B_, T_, D_)
            prins["k"] = bl.ln2(hh + bl.proj(at))
            lp = torch.zeros(x.shape[0], FER)
        else:
            y = model(x[:, :-1])
            lp = F.log_softmax(y.float(), dim=-1).gather(-1, x[:, 1:, None])[..., 0]
        a0, a1 = s * FER, (s + len(st)) * FER
        K[a0:a1] = prins["k"].reshape(-1, 256).numpy().astype(np.float16)
        V[a0:a1] = x[:, 1:].reshape(-1).numpy()
        LP[a0:a1] = lp.reshape(-1).numpy()
    h.remove()
    K.flush()
    np.save(a.iesire + ".val.npy", V); np.save(a.iesire + ".lp.npy", LP)
    # pozițiile în șirul textului (pentru împărțirea „context văzut”): ținta de la poziția j din fereastra i
    # e simbolul txt[i*pas + j + 1]
    poz = (np.arange(nfer)[:, None] * a.pas + np.arange(FER)[None, :] + 1).reshape(-1)
    np.save(a.iesire + ".poz.npy", poz.astype(np.int64))
    print(json.dumps({"fisier": a.iesire, "pozitii": N, "ferestre": nfer, "sec": round(time.time() - t0, 1)}),
          flush=True)


@torch.no_grad()
def cauta(a):
    Q = torch.from_numpy(np.load(a.intrebari + ".chei.npy").astype(np.float32))
    i0, i1 = (int(v) for v in a.bucata.split(":")) if a.bucata else (0, Q.shape[0])
    i1 = min(i1, Q.shape[0])
    Q = Q[i0:i1]
    qn = (Q * Q).sum(1)
    k = a.k
    best_d = torch.full((Q.shape[0], k), float("inf")); best_v = torch.zeros((Q.shape[0], k), dtype=torch.int64)
    rez, t0, nk = {}, time.time(), 0
    for mi, mag in enumerate(a.magazii.split(",")):
        Km = np.load(mag + ".chei.npy", mmap_mode="r")
        Vm = torch.from_numpy(np.load(mag + ".val.npy").astype(np.int64))
        for c0 in range(0, Km.shape[0], a.cheibuc):
            Kc = torch.from_numpy(np.asarray(Km[c0:c0 + a.cheibuc], dtype=np.float32))
            kn = (Kc * Kc).sum(1)
            vc = Vm[c0:c0 + a.cheibuc]
            for q0 in range(0, Q.shape[0], a.qbuc):
                q = Q[q0:q0 + a.qbuc]
                d = torch.addmm(kn[None, :], q, Kc.t(), beta=1.0, alpha=-2.0)
                d.add_(qn[q0:q0 + a.qbuc, None])
                td, ti = torch.topk(d, k, dim=1, largest=False, sorted=False)
                cd = torch.cat([best_d[q0:q0 + a.qbuc], td], 1)
                cv = torch.cat([best_v[q0:q0 + a.qbuc], vc[ti]], 1)
                bd, bi = torch.topk(cd, k, dim=1, largest=False, sorted=False)
                best_d[q0:q0 + a.qbuc] = bd
                best_v[q0:q0 + a.qbuc] = cv.gather(1, bi)
            nk += Kc.shape[0]
        # instantaneu după fiecare magazie: după prima = magazia (a), după a doua = (a) + B
        o = torch.sort(best_d, 1)
        rez[mi] = (o.values.clamp_min(0).numpy().astype(np.float32), best_v.gather(1, o.indices).numpy().astype(np.uint16))
        print(json.dumps({"magazia": mag, "chei_pana_acum": nk, "sec": round(time.time() - t0, 1)}), flush=True)
    np.savez(a.iesire + ".%d-%d.npz" % (i0, i1), **{"d%d" % m: rez[m][0] for m in rez},
             **{"v%d" % m: rez[m][1] for m in rez})
    print(json.dumps({"gata": a.iesire, "bucata": [i0, i1], "sec": round(time.time() - t0, 1)}), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("ce")
    p.add_argument("--model"); p.add_argument("--text"); p.add_argument("--pas", type=int, default=128)
    p.add_argument("--ferestre", type=int, default=0); p.add_argument("--iesire")
    p.add_argument("--intrebari"); p.add_argument("--magazii"); p.add_argument("--bucata", default="")
    p.add_argument("--k", type=int, default=64); p.add_argument("--cheibuc", type=int, default=131072)
    p.add_argument("--qbuc", type=int, default=2048)
    a = p.parse_args()
    {"chei": chei, "cauta": cauta}[a.ce](a)
