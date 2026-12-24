# e25-sim-c, SIM-RF „refac în loc să țin” (economia motorului, R-4). SIMULARE pe procesor. Scris de noi.
# Nota centrului din 24 dec 2026, 21:26. Mașina: model.py din e25-sim-a, neschimbat (12 straturi x 256 aici).
#
# Brațele:  k = 0 : model(idx) obișnuit, toate calculele dinainte ținute pentru drumul înapoi.
#           k > 0 : se ține doar intrarea fiecărei bucăți de k straturi; la drumul înapoi bucata se reface
#                   (funcția Bucata de mai jos, scrisă de noi) și abia apoi se trece înapoi prin ea.
# Modurile:
#   grad  : 3 loturi, același model pornit la fel; gradientele fiecărui k față de k = 0 (la bit, cea mai mare abatere),
#           octeții ținuți după drumul înainte (numărați cu saved_tensors_hooks) și vârful memoriei (mallinfo2, după
#           fiecare operație, cu TorchDispatchMode). Scrie un json per k.
#   antren: 200 de pași AdamW de la aceeași pornire, aceleași loturi; pierderea la fiecare pas (la bit, în hex),
#           amprenta greutăților finale, timpul pe pas.
#   timp2 : ca timp, dar intercalat pas cu pas (ordinea rotită); din el se ia costul de timp.
#   timp  : timpul pe pas al tuturor brațelor, pe rând, în runde intercalate (același proces, aceeași mașină).
#   MALLOC_ARENA_MAX=1 python3 simRF.py --mod grad --k 0 --iesire ../rezultate/simRF/grad-k0.json   (întâi k = 0)
import argparse, ctypes, gc, hashlib, json, math, os, statistics, struct, sys, time
import numpy as np
import torch
import torch.nn.functional as F
from torch.utils._python_dispatch import TorchDispatchMode
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import Model, optimizator

DATE = os.environ.get("SIM_DATE", "/home/claude/sim-date")
L, D, CAPETE, FER, VOC = 12, 256, 4, 128, 4096
LOT = 8
BRATE = [0, 1, 2, 3, 4, 6]  # k = 1 adăugat de noi peste cererea centrului (fiecare strat refăcut singur)


# ---------- refacerea (scrisă de noi) ----------
class Bucata(torch.autograd.Function):
    """Rulează blocurile fără să țină nimic în afară de intrare; la drumul înapoi le reface și trece înapoi prin ele."""
    @staticmethod
    def forward(ctx, x, blocuri):
        ctx.blocuri = blocuri
        ctx.save_for_backward(x)
        with torch.no_grad():
            for b in blocuri:
                x = b(x)
        return x

    @staticmethod
    def backward(ctx, gy):
        (x,) = ctx.saved_tensors
        x = x.detach().requires_grad_(True)
        with torch.enable_grad():
            y = x
            for b in ctx.blocuri:
                y = b(y)
        torch.autograd.backward(y, gy)
        return x.grad, None


def inainte(model, idx, k):
    if k == 0:
        return model(idx)
    # aceleași operații, în aceeași ordine, ca Model.forward din model.py
    B, T = idx.shape
    x = model.tok(idx) + model.poz(torch.arange(T, device=idx.device))
    bl = list(model.blocuri)
    for i in range(0, len(bl), k):
        x = Bucata.apply(x, tuple(bl[i:i + k]))
    x = model.ln_f(x)
    return x @ model.tok.weight.t()


def pierdere(model, idx, k):
    lg = inainte(model, idx[:, :-1], k)
    return F.cross_entropy(lg.reshape(-1, lg.size(-1)), idx[:, 1:].reshape(-1))


# ---------- datele ----------
def loturi(n, samanta):
    a = np.fromfile(os.path.join(DATE, "antr.bin"), dtype=np.uint16)
    W = (len(a) - 1) // (FER + 1)
    ordine = np.random.default_rng(samanta).permutation(W)
    for i in range(n):
        f = ordine[i * LOT:(i + 1) * LOT]
        yield torch.from_numpy(np.stack([a[j * (FER + 1):(j + 1) * (FER + 1)] for j in f]).astype(np.int64))


def model_nou(samanta):
    torch.manual_seed(samanta)
    return Model(vocab=VOC, d=D, straturi=L, capete=CAPETE, fereastra=FER)


# ---------- memoria ----------
_libc = ctypes.CDLL("libc.so.6")
class _MI2(ctypes.Structure):
    _fields_ = [(n, ctypes.c_size_t) for n in
                ("arena", "ordblks", "smblks", "hblks", "hblkhd", "usmblks", "fsmblks", "uordblks", "fordblks", "keepcost")]
_libc.mallinfo2.restype = _MI2
def malloc_acum():
    m = _libc.mallinfo2()
    return m.uordblks + m.hblkhd


class Varf(TorchDispatchMode):
    def __init__(self):
        super().__init__(); self.varf = malloc_acum()
    def __torch_dispatch__(self, func, types, args=(), kwargs=None):
        r = func(*args, **(kwargs or {}))
        v = malloc_acum()
        if v > self.varf:
            self.varf = v
        return r


def tinute_dupa_inainte(model, idx, k):
    """Octeții calculelor ținute pentru drumul înapoi (fără greutăți), numărați o dată pe zonă de memorie."""
    param = {p.untyped_storage().data_ptr() for p in model.parameters()}
    vazute, tot, in_bloc = {}, [0, 0], [False]
    hooks = []
    for b in model.blocuri:
        hooks.append(b.register_forward_pre_hook(lambda m, a: in_bloc.__setitem__(0, True)))
        hooks.append(b.register_forward_hook(lambda m, a, o: in_bloc.__setitem__(0, False)))
    def pack(t):
        s = t.untyped_storage()
        p = s.data_ptr()
        if p not in param and p not in vazute:
            vazute[p] = s.nbytes()
            tot[0 if in_bloc[0] else 1] += s.nbytes()
        return t
    with torch.autograd.graph.saved_tensors_hooks(pack, lambda t: t):
        loss = pierdere(model, idx, k)
    for h in hooks:
        h.remove()
    return loss, tot[0], tot[1]


def hexf(x):
    return struct.pack(">f", float(x)).hex()


# ---------- modurile ----------
def mod_grad(args):
    # câte un proces nou pentru fiecare k (vârful măsurat altfel ține și resturile brațului dinainte);
    # gradientele lui k = 0 se păstrează în afara hub-ului și se compară aici.
    torch.set_num_threads(2)
    k = args.k
    lot = list(loturi(3, 7))
    model = model_nou(1)
    for p in model.parameters():
        p.grad = torch.zeros_like(p)  # gradientele există dinainte, ca să nu intre în vârf
    pierdere(model, lot[0], k).backward()  # încălzire
    gc.collect()
    r = {"k": k, "forma": f"{L} x {D}, fereastra {FER}, lot {LOT}", "N_simboluri": LOT * FER, "loturi": []}
    grads = []
    for idx in lot:
        for p in model.parameters():
            p.grad.zero_()
        loss, tb, tr = tinute_dupa_inainte(model, idx, k)
        loss.backward()
        del loss
        gc.collect()
        for p in model.parameters():
            p.grad.zero_()
        baza = malloc_acum()
        with Varf() as vm:
            loss2 = pierdere(model, idx, k)
            dupa_inainte = malloc_acum() - baza
            loss2.backward()
        grads.append([p.grad.clone() for p in model.parameters()])
        r["loturi"].append({"pierdere_hex": hexf(loss2.detach()), "pierdere": float(loss2.detach()),
                            "tinute_straturi_octeti": tb, "tinute_rest_octeti": tr,
                            "malloc_dupa_inainte_octeti": dupa_inainte,
                            "varf_peste_baza_octeti": vm.varf - baza})
        del loss2
        gc.collect()
    f0 = os.path.join(DATE, "simRF-grad-k0.pt")
    if k == 0:
        torch.save(grads, f0)
        r["gradiente_identice_la_bit"], r["abatere_maxima"] = True, 0.0
    else:
        ref = torch.load(f0)
        identic, abat, n = True, 0.0, 0
        for g1, g0 in zip(grads, ref):
            for a, b in zip(g1, g0):
                n += 1
                if not torch.equal(a, b):
                    identic = False
                    abat = max(abat, (a - b).abs().max().item())
        r["gradiente_identice_la_bit"], r["abatere_maxima"], r["tensori_comparati"] = identic, abat, n
    json.dump(r, open(args.iesire, "w"), indent=1)
    print(k, r["gradiente_identice_la_bit"], r["abatere_maxima"], r["loturi"][0], flush=True)


def mod_antren(args):
    torch.set_num_threads(2)
    model = model_nou(args.samanta)
    opt = optimizator(model, 1e-3)
    pasi, inc = args.pasi, max(1, args.pasi // 20)
    pierderi, timpi = [], []
    for i, idx in enumerate(loturi(pasi, 100 + args.samanta)):
        for g in opt.param_groups:
            g["lr"] = 1e-3 * min(1.0, (i + 1) / inc)
        t0 = time.perf_counter()
        loss = pierdere(model, idx, args.k)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        timpi.append(time.perf_counter() - t0)
        pierderi.append(hexf(loss.detach()))
    h = hashlib.sha256()
    for p in model.parameters():
        h.update(p.detach().numpy().tobytes())
    json.dump({"k": args.k, "samanta": args.samanta, "pasi": pasi, "pierderi_hex": pierderi,
               "pierdere_finala": struct.unpack(">f", bytes.fromhex(pierderi[-1]))[0],
               "amprenta_greutati": h.hexdigest(),
               "timp_pas_mediana_s": statistics.median(timpi[5:])}, open(args.iesire, "w"), indent=1)
    print(args.k, pierderi[-1], h.hexdigest()[:16], statistics.median(timpi[5:]), flush=True)


def mod_timp(args):
    torch.set_num_threads(2)
    lot = list(loturi(args.pasi, 11))
    modele = {k: model_nou(1) for k in BRATE}
    timpi = {k: [] for k in BRATE}
    for runda in range(args.runde):
        for k in BRATE:
            m = modele[k]
            for idx in lot:
                t0 = time.perf_counter()
                loss = pierdere(m, idx, k)
                m.zero_grad(set_to_none=True)
                loss.backward()
                timpi[k].append(time.perf_counter() - t0)
        print("runda", runda, {k: round(statistics.median(timpi[k][-args.pasi:]), 4) for k in BRATE}, flush=True)
    json.dump({"pasi_pe_runda": args.pasi, "runde": args.runde,
               "timpi_s": {str(k): v for k, v in timpi.items()}}, open(args.iesire, "w"), indent=1)


def mod_timp2(args):
    # pas cu pas: la fiecare trecere, fiecare braț face un pas (înainte + înapoi), în ordine rotită;
    # zgomotul mașinii (care se schimbă de la un minut la altul) cade la fel pe toate brațele.
    torch.set_num_threads(2)
    lot = list(loturi(args.pasi, 11))
    modele = {k: model_nou(1) for k in BRATE}
    timpi = {k: [] for k in BRATE}
    for i, idx in enumerate(lot):
        ordine = BRATE[i % len(BRATE):] + BRATE[:i % len(BRATE)]
        for k in ordine:
            m = modele[k]
            t0 = time.perf_counter()
            loss = pierdere(m, idx, k)
            m.zero_grad(set_to_none=True)
            loss.backward()
            timpi[k].append(time.perf_counter() - t0)
        if i % 20 == 19:
            print(i + 1, {k: round(statistics.median(timpi[k][5:]), 4) for k in BRATE}, flush=True)
    json.dump({"treceri": args.pasi, "incalzire": 5, "timpi_s": {str(k): v for k, v in timpi.items()}},
              open(args.iesire, "w"), indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mod", required=True, choices=["grad", "antren", "timp", "timp2"])
    ap.add_argument("--k", type=int, default=0)
    ap.add_argument("--samanta", type=int, default=1)
    ap.add_argument("--pasi", type=int, default=200)
    ap.add_argument("--runde", type=int, default=4)
    ap.add_argument("--iesire", required=True)
    a = ap.parse_args()
    {"grad": mod_grad, "antren": mod_antren, "timp": mod_timp, "timp2": mod_timp2}[a.mod](a)
