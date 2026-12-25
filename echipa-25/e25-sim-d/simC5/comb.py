# e25-sim-d, SIM-C5 „combinațiile” (pasul 5; notele centrului din SARCINA.md, 25 dec 07:28 / 18:30). SIMULARE pe procesor. Scris de noi.
# Modelul și drumul blocurilor: ../simB/simB.py (al nostru); modelul echipei ../simB/model.py, vocabularul ../simB/bpe.py (neschimbate).
# Rețeta lui SIM-M16 (e25-sim-b/cod/simM16.py, cod al echipei, refăcut aici cu vorbele noastre): lot 16 x 128 împărțit în 4 loturi mici,
# lr 1e-3, încălzire 100, tăierea la 1,0, AdamW (0,9, 0,95), wd 0,1, ferestrele din np.random.default_rng(sămânța).
#   --m16     m și acc pe 16 biți (f16, .half(), citit înapoi pe 32) = varianta (3) din SIM-M16
#   --rf K    refacerea: blocurile drumului luate câte K; la drumul înapoi bucata se reface (torch.utils.checkpoint, fără reintrare)
#   --brat S4|L   (L = bucla 0,1,2,1,2,3)      --felie N: doar primele N simboluri de antrenare
# Moduri: antrenare (implicit; scrie json cu pierderile fiecărui pas și SHA-256 al greutăților), --memorie (doar măsoară), --timp (vezi timp.py).
#   python3 comb.py --brat S4 --m16 --rf 2 --pasi 200 --iesire rezultate/MR-200.json
import argparse, hashlib, json, math, os, sys, time
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.checkpoint import checkpoint

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "simB"))
from model import Model, optimizator
from bpe import Codor

BRATE = {"S4": (4, [0, 1, 2, 3]), "L": (4, [0, 1, 2, 1, 2, 3])}


def argumente(lista=None):
    p = argparse.ArgumentParser()
    p.add_argument("--brat", default="S4")
    p.add_argument("--samanta", type=int, default=1)
    p.add_argument("--pasi", type=int, default=200)
    p.add_argument("--lot", type=int, default=16)
    p.add_argument("--mici", type=int, default=4)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--incalzire", type=int, default=100)
    p.add_argument("--felie", type=int, default=0)
    p.add_argument("--m16", action="store_true")
    p.add_argument("--rf", type=int, default=0)
    p.add_argument("--date", default="/home/claude/simb-date")
    p.add_argument("--note_la", default="")
    p.add_argument("--memorie", action="store_true")
    p.add_argument("--iesire", default="")
    return p.parse_args(lista)


class ModelC(Model):
    def __init__(self, unice, drum, rf=0, d=256):
        super().__init__(straturi=unice, d=d)
        self.drum, self.rf = list(drum), rf
        self.inregistreaza = None   # la măsurarea memoriei: intrarea fiecărei bucăți (ținută de refacere, nu prin saved_tensors)
        if len(self.drum) != unice:
            for b in self.blocuri:
                for lin in (b.proj, b.out):
                    nn.init.normal_(lin.weight, std=0.02 / math.sqrt(2 * len(self.drum)))

    def _bucata(self, x, ii):
        for i in ii:
            x = self.blocuri[i](x)
        return x

    def forward(self, idx):
        B, T = idx.shape
        x = self.tok(idx) + self.poz(torch.arange(T, device=idx.device))
        if self.rf and self.training and torch.is_grad_enabled():
            for j in range(0, len(self.drum), self.rf):
                if self.inregistreaza:
                    self.inregistreaza(x)
                x = checkpoint(self._bucata, x, self.drum[j:j + self.rf], use_reentrant=False, preserve_rng_state=False)
        else:
            x = self._bucata(x, self.drum)
        x = self.ln_f(x)
        return x @ self.tok.weight.t()


class Contor:
    def __init__(self):
        self.nenule = self.zero = self.inf = 0; self.max = 0.0

    def vezi(self, x32, x16):
        nz = x32 != 0
        self.nenule += int(nz.sum()); self.zero += int((nz & (x16 == 0)).sum())
        self.inf += int(torch.isinf(x16).sum()); self.max = max(self.max, float(x32.abs().max()))

    def dict(self):
        return {"nenule": self.nenule, "la_zero": self.zero, "infinite": self.inf, "max_abs": self.max}


class Antrenor:
    def __init__(self, a):
        self.a = a
        torch.set_num_threads(int(os.environ.get("FIRE", "2")))
        self.FER, self.NPROBA = 128, 640
        antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
        proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
        cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
        lung = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
        self.X_p = torch.stack([proba[i:i + self.FER + 1] for i in torch.arange(self.NPROBA) * (self.FER + 1)])
        self.oct_p = lung[self.X_p[:, 1:]].sum().item()
        self.antr = antr[:a.felie] if a.felie else antr
        torch.manual_seed(a.samanta)
        self.gen = np.random.default_rng(a.samanta)
        u, dr = BRATE[a.brat]
        self.model = ModelC(u, dr, rf=a.rf)
        self.opt = optimizator(self.model, a.lr)
        self.params = [q for g in self.opt.param_groups for q in g["params"]]
        self.acc = [torch.zeros_like(q) for q in self.params]
        self.cm, self.ca = Contor(), Contor()
        self.pas = 0

    def lot(self):
        s = self.gen.integers(0, self.antr.numel() - self.FER - 1, size=self.a.lot)
        return torch.stack([self.antr[int(i):int(i) + self.FER + 1] for i in s])

    def r16(self, x, c):
        x16 = x.half(); c.vezi(x, x16); return x16.float()

    def un_pas(self):
        a = self.a
        self.pas += 1
        lr = a.lr * min(1.0, self.pas / a.incalzire)
        for g in self.opt.param_groups:
            g["lr"] = lr
        x = self.lot(); mic = a.lot // a.mici; pierdere = 0.0
        for j in range(a.mici):
            xm = x[j * mic:(j + 1) * mic]
            y = self.model(xm[:, :-1])
            loss = F.cross_entropy(y.reshape(-1, y.size(-1)), xm[:, 1:].reshape(-1)) / a.mici
            for q in self.params:
                q.grad = None
            loss.backward()
            pierdere += loss.item()
            with torch.no_grad():
                for q, ac in zip(self.params, self.acc):
                    s = q.grad if j == 0 else ac + q.grad
                    if a.m16:
                        s = self.r16(s, self.ca)
                    ac.copy_(s)
        for q, ac in zip(self.params, self.acc):
            q.grad = ac.clone()
        gn = torch.nn.utils.clip_grad_norm_(self.params, 1.0)
        self.opt.step()
        if a.m16:
            with torch.no_grad():
                for q in self.params:
                    m = self.opt.state[q]["exp_avg"]; m.copy_(self.r16(m, self.cm))
        return pierdere, float(gn)

    @torch.no_grad()
    def nota(self):
        self.model.eval(); tot = 0.0
        for i in range(0, self.NPROBA, 64):
            x = self.X_p[i:i + 64]; y = self.model(x[:, :-1])
            tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
        self.model.train()
        return tot / math.log(2) / self.oct_p

    def amprenta(self):
        h = hashlib.sha256()
        for q in self.params:
            h.update(q.detach().contiguous().numpy().tobytes())
        return h.hexdigest()

    def memorie(self):
        """Activările ținute după drumul înainte (un lot mic), numărate o dată pe zonă; starea după formulă."""
        vazute, tot = set(), [0]

        def pune(t):
            k = (t.untyped_storage().data_ptr(), t.untyped_storage().nbytes())
            if k not in vazute:
                vazute.add(k); tot[0] += t.untyped_storage().nbytes()
            return t
        x = self.lot()[: self.a.lot // self.a.mici]
        self.model.inregistreaza = pune
        with torch.autograd.graph.saved_tensors_hooks(pune, lambda t: t):
            y = self.model(x[:, :-1])
            F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
        self.model.inregistreaza = None
        for q in self.params:
            k = (q.untyped_storage().data_ptr(), q.untyped_storage().nbytes())
            if k in vazute:
                tot[0] -= q.untyped_storage().nbytes()
        n = sum(q.numel() for q in self.params)
        pe = 4 + 4 + (2 if self.a.m16 else 4) + 4 + (2 if self.a.m16 else 4)
        return {"parametri": n, "octeti_pe_greutate": pe, "octeti_stare": pe * n, "octeti_activari": tot[0],
                "lot_mic": self.a.lot // self.a.mici}


if __name__ == "__main__":
    a = argumente()
    t = Antrenor(a)
    if a.memorie:
        rez = {"brat": a.brat, "m16": a.m16, "rf": a.rf, **t.memorie()}
        print(json.dumps(rez))
        if a.iesire:
            json.dump(rez, open(a.iesire, "w"), indent=1)
        raise SystemExit
    note_la = {int(v) for v in a.note_la.split(",") if v}
    istoric, pierderi = [], []
    if note_la:
        istoric.append({"pas": 0, "bpb": t.nota()})
    t0 = time.time()
    for _ in range(a.pasi):
        pl, gn = t.un_pas()
        pierderi.append(pl)
        if t.pas in note_la or (note_la and t.pas == a.pasi):
            istoric.append({"pas": t.pas, "bpb": t.nota(), "sec": round(time.time() - t0, 1)}); print(json.dumps(istoric[-1]), flush=True)
        if not math.isfinite(pl):
            istoric.append({"pas": t.pas, "nefinit": True}); break
    rez = {"proba": "SIM-C5", "brat": a.brat, "m16": a.m16, "rf": a.rf, "samanta": a.samanta, "pasi": a.pasi, "felie": a.felie or None,
           "pierderi_hex": [float(x).hex() for x in pierderi], "amprenta_greutati": t.amprenta(),
           "final": istoric[-1].get("bpb") if istoric else None, "istoric": istoric,
           "m": t.cm.dict(), "acc": t.ca.dict(), "sec_total": round(time.time() - t0, 1)}
    if a.iesire:
        os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
        json.dump(rez, open(a.iesire, "w"), indent=1)
    print(json.dumps({k: rez[k] for k in ("brat", "m16", "rf", "amprenta_greutati", "sec_total")}))
