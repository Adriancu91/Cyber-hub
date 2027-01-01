# De ce conteaza zarul: media lui v (beta2 = 0,999) tinuta pe u8.8, cu si fara zar, fata de f32.
# 100.000 de "greutati" independente; gradientul e zgomot cu marimea sigma, care scade de 3 ori pe parcurs (ca intr-o antrenare).
import torch
torch.manual_seed(0); g = torch.Generator().manual_seed(1)
N, PASI, B2 = 100_000, 3000, 0.999
def cod(v, zar):
    b = v.contiguous().view(torch.int32)
    a = torch.randint(0, 1 << 15, v.shape, generator=g, dtype=torch.int32) if zar else torch.full_like(b, 1 << 14)
    return (((b + a) >> 15) << 15).view(torch.float32)
for nume, scade in (("marimea gradientului sta pe loc", 1.0), ("marimea gradientului scade de 3 ori", 3.0)):
    ve = torch.zeros(N); vz = torch.zeros(N); vn = torch.zeros(N)
    for t in range(1, PASI + 1):
        sigma = 1e-4 * scade ** (-(t / PASI))
        g2 = (torch.randn(N, generator=g) * sigma) ** 2
        ve = B2 * ve + (1 - B2) * g2
        vz = cod(B2 * vz + (1 - B2) * g2, True)
        vn = cod(B2 * vn + (1 - B2) * g2, False)
    r = lambda v: ((v / ve).median().item(), ((ve / v).sqrt()).median().item())
    (a1, b1), (a2, b2) = r(vz), r(vn)
    print(f"{nume}: v cu zar / v exact = {a1:.3f} (pasul greutatii x{b1:.3f}) ; v fara zar / v exact = {a2:.3f} (pasul greutatii x{b2:.3f})")

# cat de imprastiat e v "cu zar" in jurul celui exact (marimea gradientului pe loc): 1 %, 50 %, 99 % din valori
ve = torch.zeros(N); vz = torch.zeros(N)
for t in range(1, PASI + 1):
    g2 = (torch.randn(N, generator=g) * 1e-4) ** 2
    ve = B2 * ve + (1 - B2) * g2; vz = cod(B2 * vz + (1 - B2) * g2, True)
q = torch.quantile(vz / ve, torch.tensor([0.01, 0.5, 0.99]))
print(f"v cu zar / v exact: 1 % = {q[0]:.3f}, 50 % = {q[1]:.3f}, 99 % = {q[2]:.3f} ; pasul greutatii se misca cu cel mult +-{100 * max(abs(q[0] ** -0.5 - 1), abs(q[2] ** -0.5 - 1)):.1f} % la 98 % din valori")
