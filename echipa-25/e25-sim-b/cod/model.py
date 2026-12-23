# e25-sim-b: preluat neschimbat din echipa-25/e25-sim-a/cod/model.py (cod scris de echipă, commit f93228d86), ca vocabularul și modelul să fie aceleași în ambele simulări.
# e25-sim-a: modelul mic de simulare, scris de noi.
# Forma (SIMULARI-COMUN.md): poziții învățate, LayerNorm înainte de fiecare bloc, GELU,
# cap de ieșire legat de tabelul de simboluri, AdamW. Straturi x lățime, fereastră 128.
import math
import torch
import torch.nn as nn
import torch.nn.functional as F


class Bloc(nn.Module):
    def __init__(self, d, capete):
        super().__init__()
        self.ln1 = nn.LayerNorm(d)
        self.qkv = nn.Linear(d, 3 * d)
        self.proj = nn.Linear(d, d)
        self.ln2 = nn.LayerNorm(d)
        self.fc = nn.Linear(d, 4 * d)
        self.out = nn.Linear(4 * d, d)
        self.capete = capete

    def forward(self, x):
        B, T, D = x.shape
        h = self.ln1(x)
        q, k, v = self.qkv(h).split(D, dim=2)
        q = q.view(B, T, self.capete, -1).transpose(1, 2)
        k = k.view(B, T, self.capete, -1).transpose(1, 2)
        v = v.view(B, T, self.capete, -1).transpose(1, 2)
        a = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        a = a.transpose(1, 2).reshape(B, T, D)
        x = x + self.proj(a)
        x = x + self.out(F.gelu(self.fc(self.ln2(x))))
        return x

    def fa_transparent(self):
        # Ieșirile blocului pornesc de la zero: blocul nou nu schimbă nimic la început
        # (x + 0 + 0), deci modelul mărit dă exact aceleași rezultate.
        for lin in (self.proj, self.out):
            nn.init.zeros_(lin.weight)
            nn.init.zeros_(lin.bias)


class Model(nn.Module):
    def __init__(self, vocab=4096, d=256, straturi=4, capete=4, fereastra=128):
        super().__init__()
        self.tok = nn.Embedding(vocab, d)
        self.poz = nn.Embedding(fereastra, d)
        self.blocuri = nn.ModuleList([Bloc(d, capete) for _ in range(straturi)])
        self.ln_f = nn.LayerNorm(d)
        self.d, self.capete, self.vocab, self.fereastra = d, capete, vocab, fereastra
        self.apply(self._init)
        # ieșirile reziduale mai mici, după numărul de straturi
        for b in self.blocuri:
            for lin in (b.proj, b.out):
                nn.init.normal_(lin.weight, std=0.02 / math.sqrt(2 * straturi))

    @staticmethod
    def _init(m):
        if isinstance(m, nn.Linear):
            nn.init.normal_(m.weight, std=0.02)
            nn.init.zeros_(m.bias)
        elif isinstance(m, nn.Embedding):
            nn.init.normal_(m.weight, std=0.02)

    def forward(self, idx):
        B, T = idx.shape
        x = self.tok(idx) + self.poz(torch.arange(T, device=idx.device))
        for b in self.blocuri:
            x = b(x)
        x = self.ln_f(x)
        return x @ self.tok.weight.t()  # cap legat

    def mareste(self, straturi_noi):
        """Adaugă straturi noi, transparente, la capătul stivei."""
        for _ in range(straturi_noi):
            b = Bloc(self.d, self.capete)
            b.apply(self._init)
            b.fa_transparent()
            self.blocuri.append(b)


def optimizator(model, lr, wd=0.1):
    dec, nodec = [], []
    for n, p in model.named_parameters():
        (dec if p.dim() >= 2 and 'poz' not in n else nodec).append(p)
    return torch.optim.AdamW([{'params': dec, 'weight_decay': wd},
                              {'params': nodec, 'weight_decay': 0.0}],
                             lr=lr, betas=(0.9, 0.95))
