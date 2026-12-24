# e25-sim-d, SIM-A: Adam-mini, scris de noi de la zero după ideea din fișa `e25-cercetas/fise/M-adam-mini.md`
# (Zhang și alții, arXiv 2406.16793; licența neafișată → doar ideea, niciun cod preluat).
# Ideea: m rămâne pe fiecare greutate, ca la AdamW; v (media pătratelor gradientului) devine UN SINGUR număr pe bloc.
# Împărțirea pe blocuri (din fișă), pe forma mașinii comune (`../cod/model.py`):
#   - înglobarea simbolurilor (legată de ieșire) și a pozițiilor: un bloc pe rând (pe simbol / pe poziție);
#   - qkv.weight [3d, d]: Q și K câte un bloc pe cap (d/capete rânduri × d), V un bloc pe neuron de ieșire (pe rând);
#   - proj, fc, out: un bloc pe neuron de ieșire (pe rând);
#   - abaterile (bias) și LayerNorm: v pe fiecare element, ca la AdamW (hotărât de noi: fișa nu le pomenește; sunt < 1 %).
# Restul pasului e ca la AdamW din PyTorch: β1, β2, eps, corecția începutului, scăderea greutăților decuplată
# (aceleași grupe ca `optimizator` din mașina comună: 0,1 pe matrice, 0 pe poziții, abateri și LayerNorm).
import math
import torch


def blocuri(nume, p, capete):
    """Întoarce (forma în care se regrupează p, axele pe care se face media lui g²) sau None = pe element."""
    if p.dim() < 2:
        return None
    if nume.endswith("qkv.weight"):
        return "qkv"
    return "rand"          # tok, poz, proj, fc, out: un bloc pe rând


class AdamMini(torch.optim.Optimizer):
    def __init__(self, model, lr, betas=(0.9, 0.95), eps=1e-8, wd=0.1):
        self.capete = model.capete
        grupe = {"dec": [], "nodec": []}
        self.fel = {}
        for n, p in model.named_parameters():
            (grupe["dec"] if p.dim() >= 2 and "poz" not in n else grupe["nodec"]).append(p)
            self.fel[p] = blocuri(n, p, model.capete)
        super().__init__([{"params": grupe["dec"], "weight_decay": wd},
                          {"params": grupe["nodec"], "weight_decay": 0.0}],
                         dict(lr=lr, betas=betas, eps=eps, weight_decay=wd))

    def _g2(self, p, g):
        fel = self.fel[p]
        if fel is None:
            return g * g                                   # pe element
        if fel == "rand":
            return (g * g).mean(dim=1, keepdim=True)        # [rânduri, 1]
        # qkv: [3d, d] → Q pe cap, K pe cap, V pe rând
        d = g.shape[1]
        h, dh = self.capete, d // self.capete
        gq, gk, gv = g[:d], g[d:2 * d], g[2 * d:]
        vq = (gq * gq).view(h, dh * d).mean(1)               # [h]
        vk = (gk * gk).view(h, dh * d).mean(1)               # [h]
        vv = (gv * gv).mean(1)                                # [d]
        return torch.cat([vq, vk, vv])                        # [2h + d]

    def _intinde(self, p, v):
        fel = self.fel[p]
        if fel is None or fel == "rand":
            return v
        d = p.shape[1]
        h, dh = self.capete, d // self.capete
        vq = v[:h].repeat_interleave(dh)
        vk = v[h:2 * h].repeat_interleave(dh)
        vv = v[2 * h:]
        return torch.cat([vq, vk, vv])[:, None]               # [3d, 1]

    @torch.no_grad()
    def step(self):
        for gr in self.param_groups:
            b1, b2 = gr["betas"]
            for p in gr["params"]:
                if p.grad is None:
                    continue
                g = p.grad
                st = self.state[p]
                if not st:
                    st["pas"] = 0
                    st["m"] = torch.zeros_like(p)
                    st["v"] = torch.zeros_like(self._g2(p, g))
                st["pas"] += 1
                t = st["pas"]
                p.mul_(1 - gr["lr"] * gr["weight_decay"])
                st["m"].mul_(b1).add_(g, alpha=1 - b1)
                st["v"].mul_(b2).add_(self._g2(p, g), alpha=1 - b2)
                c1 = 1 - b1 ** t
                c2 = 1 - b2 ** t
                numitor = (self._intinde(p, st["v"]).sqrt() / math.sqrt(c2)).add_(gr["eps"])
                p.addcdiv_(st["m"], numitor, value=-gr["lr"] / c1)

    def numere_v(self):
        return sum(st["v"].numel() for st in self.state.values())
