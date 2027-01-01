# Cat se strang FARA PIERDERE numerele f32 ale unei antrenari (greutati w, gradient g, starea m si v)?
# Masurat pe starea salvata de proba.py (model de jucarie). Trei feluri de a masura:
#   zlib / lzma pe octetii asa cum sunt; zlib pe cele 4 "plane" de octeti separat;
#   marginea unui cod ideal: exponentul si semnul codate dupa cat de des apar, mantisa lasata cum e.
import sys, os, zlib, lzma, numpy as np

d = sys.argv[1]
def H(b, n=256):
    c = np.bincount(b, minlength=n).astype(np.float64); p = c[c > 0] / c.sum()
    return float(-(p * np.log2(p)).sum())

def raport(nume, a):
    raw = a.astype('<f4').tobytes(); n = len(raw)
    pl = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 4)
    u = np.frombuffer(raw, dtype='<u4')
    e, s = ((u >> 23) & 0xff).astype(np.int64), (u >> 31).astype(np.int64)
    hp = [H(pl[:, k]) for k in range(4)]
    z_tot = len(zlib.compress(raw, 6)); x_tot = len(lzma.compress(raw, preset=6))
    z_pl = sum(len(zlib.compress(pl[:, k].tobytes(), 6)) for k in range(4))
    biti_ideal = H(e) + H(s, 2) + 23.0
    print(f"{nume:22s} zlib x{n / z_tot:5.3f}  lzma x{n / x_tot:5.3f}  zlib pe plane x{n / z_pl:5.3f}  "
          f"cod ideal (exp+semn) x{32 / biti_ideal:5.3f}  | exponent {H(e):4.2f} biti din 8, semn {H(s, 2):4.2f}, "
          f"plane (jos->sus) {hp[0]:4.2f} {hp[1]:4.2f} {hp[2]:4.2f} {hp[3]:4.2f}  | zerouri {100 * float((a == 0).mean()):5.2f} %")

w, w0 = np.load(os.path.join(d, 'w.npy')), np.load(os.path.join(d, 'w_inainte.npy'))
g, m, v = (np.load(os.path.join(d, k + '.npy')) for k in 'gmv')
print(f"numere pe fiecare tablou: {w.size}")
for nume, a in (('greutati w', w), ('gradient g', g), ('stare m', m), ('stare v', v)): raport(nume, a)

# diferenta intre doua versiuni vecine ale greutatilor (un pas de optimizator): XOR pe biti, exact
x = (w.view('<u4') ^ w0.view('<u4'))
pl = x.view(np.uint8).reshape(-1, 4); hp = [H(pl[:, k]) for k in range(4)]
z = sum(len(zlib.compress(pl[:, k].tobytes(), 6)) for k in range(4))
print(f"{'w(t) XOR w(t-1)':22s} zlib pe plane x{x.nbytes / z:5.3f}  cod ideal pe plane x{32 / sum(hp):5.3f}  "
      f"| plane {hp[0]:4.2f} {hp[1]:4.2f} {hp[2]:4.2f} {hp[3]:4.2f}  | neschimbate {100 * float((x == 0).mean()):5.2f} %")

# codul scurt pentru v: eroarea cea mai mare a treptei (32 de octave pe bloc de 4096)
for biti in (8, 16):
    pas = 32.0 / ((1 << biti) - 2)
    print(f"cod logaritmic pe {biti:2d} biti: treapta = x{2 ** pas:.5f} ; abaterea cea mai mare a lui v = +-{100 * (2 ** (pas / 2) - 1):.3f} % ; "
          f"a ratei (1/radical) = +-{100 * (2 ** (pas / 4) - 1):.3f} %")
# cate valori ale lui v cad sub fereastra de 32 de octave a blocului lor (s-ar rotunji in sus la marginea ferestrei)
BL = 4096; n = v.size; pad = (-n) % BL
vb = np.pad(v, (0, pad)).reshape(-1, BL); mx = vb.max(axis=1, keepdims=True)
sub = ((vb > 0) & (vb < mx * 2.0 ** -32)).sum()
print(f"valori v > 0 sub fereastra blocului: {int(sub)} din {n} ({100 * sub / n:.4f} %)")
