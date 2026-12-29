# e25-revizie-motor, sesiunea 63: cate comenzi are un pas #513 cu paza pe doua locuri, pe forme.
# CALCUL: dreapta potrivita pe trei randuri MASURATE din rapoartele placii (hub, rezultate/os-automat):
#   12 x 768, 4 micro-loturi: 1964 lansari (2026-12-26 0902, paza, inainte de economii)
#   16 x 768, 4 micro-loturi: 2577 lansari, 124080 o. (2026-12-28 1909, PF-4, faza pe simboluri)
#   24 x 768, 8 micro-loturi: 7633 lansari, 367376 o. (2026-12-29 0313, proba-24)
# Model: lansari = a + mb * (b + c * straturi). c din 12 -> 16 la 4 micro-loturi; a, b din 16/4 si 24/8.
c = (2577 - 1964) / (4 * 4)
ab4 = 2577 - 4 * 16 * c      # a + 4b
ab8 = 7633 - 8 * 24 * c      # a + 8b
b = (ab8 - ab4) / 4
a = ab4 - 4 * b
B_PER = 367376 / 7633        # octeti pe lansare (masurat la 24 x 768; 124080 / 2577 = 48.15 la 16)
ZONA = 128 * 1024
print(f"c = {c:.2f} lansari pe strat si micro-lot, b = {b:.1f}, a = {a:.0f}; {B_PER:.2f} o. pe lansare")
print(f"zona de comenzi {ZONA} o. -> cel mult {int(ZONA / B_PER)} lansari pe pas")
print("forma        lot   lansari  octeti   in 128 KiB   2 pasi (cu urmatorul)")
for L in (12, 16, 17, 20, 24):
    for lot, mb in (("6 x 4", 4), ("3 x 8", 8)):
        n = a + mb * (b + c * L)
        o = n * B_PER
        print(f"{L:2d} x 768   {lot}  {n:7.0f}  {o:8.0f}   {'INCAPE' if o <= ZONA else 'NU INCAPE':10s}  {2 * o:8.0f}")
