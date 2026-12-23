# e25-cercetas, tema R: SOCOTEALA pe procesor (nu antrenare, nu placa). Scris de la zero de noi.
# (1) treceri prin text pe noapte + textul echivalent dupa formula datelor repetate (Muennighoff et al. 2023, Ec. 5,
#     rescrisa de noi: D' = U + U * R* * (1 - exp(-R / R*)), R = treceri - 1, R* ~ 15);
# (2) aria ratei de invatare: noaptea de azi, racirea 1-radical (Hagele et al. 2024), lantul de nopti;
# (3) media ultimelor k puncte (LAWA) tinuta in RAM.
import math, sys

# --- cifrele de intrare (de unde vin: PREDICTIE.md, P-R1) ---
PASI_NOAPTE = 117_204          # K-C1, stare/kronos.md
SECUNDE_NOAPTE = 18_240        # 304 min
SIMB_PE_PAS = 24 * 512         # PARITATE.md r. 14-15 (aceleasi 24 de ferestre si pe bucati)
TEXT_UNIC = 1.34e9             # idei/2026-11-24 (amestecul V1 poate fi altul) -> se poate da ca argument
if len(sys.argv) > 1:
    TEXT_UNIC = float(sys.argv[1])
R_STAR = 15.0                  # Muennighoff 2023, sect. 6
PARAMETRI = 98_032_128         # 12 x 768
BANDA_MB_S = 11_780            # RAM <-> VRAM, sus, PROBE-1.md (masurat de OS)

print("== (1) Cat text vede o noapte si cat valoreaza repetarea ==")
simb = PASI_NOAPTE * SIMB_PE_PAS
tr = simb / TEXT_UNIC
print(f"simboluri pe noapte: {simb/1e9:.3f} mld.; text unic {TEXT_UNIC/1e9:.2f} mld. -> {tr:.2f} treceri pe noapte")
print(f"(viteza medie: {simb/SECUNDE_NOAPTE:,.0f} simboluri/s, cu faza pe bucati)")
print("nopti la rand | treceri | text nominal (mld.) | echivalent D' (mld.) | D'/nominal | castig al noptii (% din o noapte pe text nou)")
prev = 0.0
for n in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32):
    ep = n * tr
    U = TEXT_UNIC
    D = ep * U
    R = max(ep - 1.0, 0.0)
    if ep < 1:
        Dp = D
    else:
        Dp = U + U * R_STAR * (1 - math.exp(-R / R_STAR))
    # castigul marginal al noptii n: dD'/dnoapte la n (derivata) raportat la o noapte de text nou
    if ep < 1:
        marg = 1.0
    else:
        marg = math.exp(-R / R_STAR)
    print(f"{n:13d} | {ep:7.2f} | {D/1e9:19.2f} | {Dp/1e9:20.2f} | {Dp/D*100:9.1f} % | {marg*100:6.1f} %")
print(f"plafonul formulei: D' <= U * (1 + R*) = {TEXT_UNIC*(1+R_STAR)/1e9:.1f} mld. (oricat s-ar repeta)")

print()
print("== (2) Aria ratei (rata de varf = 1) ==")
inc, rac = 912 / SECUNDE_NOAPTE, 4560 / SECUNDE_NOAPTE
pal = 1 - inc - rac
def arie(rac_frac, forma):
    a_inc = inc * 0.5
    a_pal = (1 - inc - rac_frac)
    a_rac = rac_frac * (0.5 if forma == "liniar" else 1 - 2 / 3)   # integrala lui 1 - sqrt(x) pe [0,1] = 1/3
    return a_inc + a_pal + a_rac
a0 = arie(rac, "liniar")
a1 = arie(rac, "radical")
print(f"azi: incalzire {inc*100:.1f} %, palier {pal*100:.1f} %, racire liniara {rac*100:.1f} % -> aria {a0:.4f}")
print(f"racire 1-radical, aceeasi lungime -> aria {a1:.4f} ({(a1/a0-1)*100:+.1f} %)")
print("lantul de nopti: noaptea urmatoare continua din punctul dinaintea racirii, la rata de varf, fara incalzire;")
print("racirea se face doar pe o ramura, pentru note:")
for ram in (0.25, 0.20, 0.10, 0.05):
    varf = 1 - ram
    print(f"  ramura {ram*100:4.0f} % din noapte -> la rata de varf {varf*100:.0f} % din noapte "
          f"(azi {pal*100:.0f} %; +{(varf-pal)*100:.0f} puncte), incalziri dupa prima noapte: 0")

print()
print("== (3) Media ultimelor k puncte (LAWA) in RAM ==")
mb = PARAMETRI * 4 / 2**20
t = mb / BANDA_MB_S * 1000
for k in (5, 10):
    print(f"k = {k:2d}: {k*mb/1024:.2f} GiB de RAM (f32), copierea unui punct ~{t:.0f} ms; la un punct pe 1.000 de pasi "
          f"(~{1000*SECUNDE_NOAPTE/PASI_NOAPTE:.0f} s) = {t/(1000*SECUNDE_NOAPTE/PASI_NOAPTE*1000)*100:.3f} % din timp")
for nume, p in (("16 x 768", 126_383_616), ("26 x 768", 197_000_000)):
    print(f"{nume}: un punct {p*4/2**20:.0f} MiB, k = 5 -> {5*p*4/2**30:.2f} GiB de RAM")
