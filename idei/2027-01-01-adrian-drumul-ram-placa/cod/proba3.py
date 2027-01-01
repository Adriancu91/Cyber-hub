# Proba mica (model de jucarie, NU Kronos): aceeasi antrenare cu 5 feluri de a tine starea optimizatorului.
#   adamw : referinta (m si v intregi, f32, cate unul pe greutate)
#   mini  : "v pe bloc" (ideea Adam-mini): un singur v pe rand / cap / tabel -> v aproape dispare
#   v8    : v tinut pe 8 biti (cod logaritmic pe blocuri de 4096, rotunjire la intamplare, fara abatere in medie)
#   v16   : v tinut pe 16 biti (acelasi cod, mai fin)
#   mv8   : m si v pe 8 biti
# Aceeasi samanta => aceleasi greutati de pornire si aceleasi loturi la toate felurile (comparatie pereche).
import sys, json, math, time, os
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F

fel, samanta, pasi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
dosar = sys.argv[4]
salveaza = len(sys.argv) > 5 and sys.argv[5] == 'salveaza'
torch.set_num_threads(1)
V, L, H, E, T, B = 256, 4, 4, int(os.environ.get("LATIME", "128")), 64, 32
LR, WD, B1, B2, EPS, INCALZIRE = 1e-3, 0.1, 0.9, 0.999, 1e-8, 100

date = np.frombuffer(open(os.path.join(dosar, 'corpus.bin'), 'rb').read(), dtype=np.uint8)
n_inv = int(len(date) * 0.9)
inv, val = torch.from_numpy(date[:n_inv].astype(np.int64)), torch.from_numpy(date[n_inv:].astype(np.int64))

def lot(sursa, gen):
    i = torch.randint(0, len(sursa) - T - 1, (B,), generator=gen)
    x = torch.stack([sursa[j:j + T] for j in i]); y = torch.stack([sursa[j + 1:j + T + 1] for j in i])
    return x, y

class Strat(nn.Module):
    def __init__(s):
        super().__init__()
        s.ln1, s.ln2 = nn.LayerNorm(E), nn.LayerNorm(E)
        s.q, s.k, s.v, s.proj = nn.Linear(E, E), nn.Linear(E, E), nn.Linear(E, E), nn.Linear(E, E)
        s.fc, s.mproj = nn.Linear(E, 4 * E), nn.Linear(4 * E, E)
    def forward(s, x):
        b, t, _ = x.shape; h = s.ln1(x)
        f = lambda z: z.view(b, t, H, E // H).transpose(1, 2)
        a = F.scaled_dot_product_attention(f(s.q(h)), f(s.k(h)), f(s.v(h)), is_causal=True)
        x = x + s.proj(a.transpose(1, 2).reshape(b, t, E))
        return x + s.mproj(F.gelu(s.fc(s.ln2(x))))

class Model(nn.Module):
    def __init__(s):
        super().__init__()
        s.wte, s.wpe = nn.Embedding(V, E), nn.Embedding(T, E)
        s.straturi = nn.ModuleList([Strat() for _ in range(L)])
        s.lnf, s.cap = nn.LayerNorm(E), nn.Linear(E, V, bias=False)
        for n, p in s.named_parameters():
            if p.dim() == 2: nn.init.normal_(p, 0.0, 0.02 / math.sqrt(2 * L) if n.endswith(('proj.weight', 'mproj.weight')) else 0.02)
            elif n.endswith('bias'): nn.init.zeros_(p)
    def forward(s, x, y):
        h = s.wte(x) + s.wpe(torch.arange(x.shape[1]))
        for st in s.straturi: h = st(h)
        return F.cross_entropy(s.cap(s.lnf(h)).view(-1, V), y.view(-1))

torch.manual_seed(samanta); model = Model()
gen_lot = torch.Generator().manual_seed(1000 + samanta)
gen_zgomot = torch.Generator().manual_seed(5000 + samanta)
par = [(n, p) for n, p in model.named_parameters()]

# ---- blocurile pentru "v pe bloc" (regula Adam-mini): tabele pe rand (simbol); q, k pe cap; v, proj, mlp pe neuron de iesire; restul un bloc
def forma_bloc(n, p):
    if p.dim() != 2 or n.startswith('wpe'): return 'tot'
    if n.endswith(('.q.weight', '.k.weight')): return 'cap'
    return 'rand'
def medie_bloc(g2, f):
    if f == 'tot': return g2.mean().expand_as(g2)
    if f == 'rand': return g2.mean(dim=1, keepdim=True).expand_as(g2)
    r = g2.view(H, -1).mean(dim=1)  # pe cap: randurile unui cap impreuna
    return r.repeat_interleave(g2.numel() // H).view_as(g2)
def nr_bloc(p, f): return 1 if f == 'tot' else (p.shape[0] if f == 'rand' else H)

# ---- codul scurt: blocuri de 4096 de valori; pe bloc se tine maximul (f32) si cate un cod pe valoare
BL = 4096
def cod_log(v, biti, octave=32.0):   # v >= 0 -> valoare refacuta din cod logaritmic, rotunjit la intamplare intre cele doua trepte vecine
    n = v.numel(); pad = (-n) % BL
    x = F.pad(v.reshape(-1), (0, pad)).view(-1, BL)
    mx = x.max(dim=1, keepdim=True).values.clamp_min(1e-38)
    niv = (1 << biti) - 1; pas = octave / (niv - 1)
    lg = torch.log2((x / mx).clamp_min(2.0 ** (-octave)))           # in [-octave, 0]
    c = (lg + octave) / pas                                          # treapta reala, 0 .. niv-1
    c0 = c.floor(); jos = mx * torch.exp2(c0 * pas - octave); sus = mx * torch.exp2((c0 + 1) * pas - octave)
    p_sus = ((x - jos) / (sus - jos)).clamp(0, 1)                    # fara abatere in medie (in valoare, nu in logaritm)
    cod = (c0 + (torch.rand(x.shape, generator=gen_zgomot) < p_sus).float()).clamp(0, niv - 1) + 1
    cod = torch.where(x <= 0, torch.zeros_like(cod), cod)            # codul 0 = exact zero
    ref = torch.where(cod == 0, torch.zeros_like(x), mx * torch.exp2((cod - 1) * pas - octave))
    return ref.view(-1)[:n].view_as(v)
def cod_lin8(m):                     # m cu semn -> 8 biti liniari pe maximul blocului, rotunjire la intamplare
    n = m.numel(); pad = (-n) % BL
    x = F.pad(m.reshape(-1), (0, pad)).view(-1, BL)
    mx = x.abs().max(dim=1, keepdim=True).values.clamp_min(1e-38)
    c = x / mx * 127.0; c0 = c.floor()
    cod = (c0 + (torch.rand(x.shape, generator=gen_zgomot) < (c - c0)).float()).clamp(-127, 127)
    return (cod / 127.0 * mx).view(-1)[:n].view_as(m)

def cod_u16(v, zar):               # v >= 0 (f32) -> 16 biti: (tiparul f32 + adaos) >> 15 ; refacere: cod << 15. Doar operatii pe intregi.
    b = v.contiguous().view(torch.int32)
    adaos = torch.randint(0, 1 << 15, v.shape, generator=gen_zgomot, dtype=torch.int32) if zar else torch.full_like(b, 1 << 14)
    return (((b + adaos) >> 15) << 15).view(torch.float32)   # zar: fara abatere in medie ; fara zar: la cea mai apropiata treapta

stare = {n: dict(m=torch.zeros_like(p), v=torch.zeros_like(p) if fel != 'mini' else torch.zeros(1), f=forma_bloc(n, p)) for n, p in par}
if fel == 'mini':
    for n, p in par: stare[n]['v'] = torch.zeros_like(p)  # tinut latit doar ca sa fie codul scurt; memoria adevarata = nr_bloc

def rata(t):
    if t <= INCALZIRE: return LR * t / INCALZIRE
    return LR * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * (t - INCALZIRE) / (pasi - INCALZIRE))))

@torch.no_grad()
def nota_val():
    g = torch.Generator().manual_seed(777); model.eval(); s = 0.0
    for _ in range(40):
        x, y = lot(val, g); s += model(x, y).item()
    model.train(); return s / 40

curba, t0 = [], time.time(); anterior = None
for t in range(1, pasi + 1):
    x, y = lot(inv, gen_lot)
    pierdere = model(x, y)
    for _, p in par: p.grad = None
    pierdere.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    lr = rata(t)
    if salveaza and t == pasi: anterior = {n: p.detach().clone() for n, p in par}
    with torch.no_grad():
        for n, p in par:
            s, g = stare[n], p.grad
            m = B1 * s['m'] + (1 - B1) * g
            g2 = g * g if fel != 'mini' else medie_bloc(g * g, s['f'])
            v = B2 * s['v'] + (1 - B2) * g2
            if p.dim() == 2: p.mul_(1 - lr * WD)
            p.addcdiv_(m / (1 - B1 ** t), (v / (1 - B2 ** t)).sqrt() + EPS, value=-lr)
            s['m'] = cod_lin8(m) if fel == 'mv8' else (m.half().float() if fel == 'mu16' else m)
            s['v'] = cod_u16(v, fel != 'u16n') if fel in ('u16', 'u16n', 'mu16') else v
    if t % 500 == 0 or t == pasi:
        curba.append((t, round(nota_val(), 4)))

n_par = sum(p.numel() for _, p in par)
oct_stare = {'adamw': 8.0, 'u16': 6.0, 'u16n': 6.0, 'mu16': 4.0,
             }[fel]
print(json.dumps(dict(fel=fel, samanta=samanta, pasi=pasi, greutati=n_par, val=curba, val_final=curba[-1][1],
                      octeti_stare_pe_greutate=round(oct_stare, 4), secunde=round(time.time() - t0, 1))))
if salveaza:
    os.makedirs(os.path.join(dosar, 'stare'), exist_ok=True)
    cat = lambda d: np.concatenate([d[n].detach().reshape(-1).numpy() for n, _ in par]).astype('<f4')
    np.save(os.path.join(dosar, 'stare', 'w.npy'), cat({n: p for n, p in par}))
    np.save(os.path.join(dosar, 'stare', 'w_inainte.npy'), cat(anterior))
    np.save(os.path.join(dosar, 'stare', 'g.npy'), cat({n: p.grad for n, p in par}))
    np.save(os.path.join(dosar, 'stare', 'm.npy'), cat({n: stare[n]['m'] for n, _ in par}))
    np.save(os.path.join(dosar, 'stare', 'v.npy'), cat({n: stare[n]['v'] for n, _ in par}))
