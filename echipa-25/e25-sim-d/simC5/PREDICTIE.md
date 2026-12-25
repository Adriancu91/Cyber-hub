# SIM-C5 „combinațiile” (pasul 5 din listă) — PREDICȚIA, scrisă înaintea oricărei cifre (2026-12-25 19:00, ora României)

Sursa: notele centrului din `echipa-25/e25-sim-d/SARCINA.md` (25 dec 07:28 pct. 5; 13:02; 18:30: „combinațiile fără Adam-mini și fără Rădăcina și forma”).
Totul SIMULARE pe procesor (2 nuclee, în cloud), model mic, 32 de biți afară de ce se rotunjește anume pe 16 biți. Nimic despre placă.
Scris în timp ce B4 (L272) rulează: **n-am văzut nicio notă a lui B4** când am scris regula de mai jos despre buclă.

## Ce a trecut singur (de aici se aleg combinațiile)
| piesa | proba | verdict | ce economisește |
|---|---|---|---|
| M16 (3): m și `acc` pe 16 biți | `e25-sim-b/simM16/REZULTAT.md` | TRECE (nedovedit „egal”, +0,0025 sub zgomotul 0,0033) | starea: 2 + 2 octeți pe greutate |
| RF k = 2: refac în loc să țin | `e25-sim-c/simRF/REZULTAT.md` | TRECE la bit | activările ținute (vârful −74 % la 12 × 256) |
| Bucla | `simB/REZULTAT.md` | B1 pică, B2 (b) pică, B2 (a) trece doar cu litera | parametrii și starea a 2 blocuri |
| Adam-mini, Rădăcina și forma | — | scoase de centru | — |

**Regula pentru buclă (scrisă acum, înainte de B4):** bucla intră în combinații **doar dacă B4 trece** (pragul din `simB/PREDICTIE.md`).
Altfel nu a trecut singură nicio probă a ei care să-i fie meritul, deci nu se combină (ar fi consum fără folos).

## Montajul
- `comb.py` (scris de noi): modelul și drumul blocurilor din `simB/simB.py`, rețeta lui SIM-M16 (lot 16 × 128 împărțit în 4 loturi mici,
  lr 1e-3, încălzire 100, tăierea la 1,0, AdamW 0,9 / 0,95, wd 0,1, ferestrele din `default_rng(sămânța)`), textul și vocabularul lui `aduceB.py`.
  M16 = aceeași rotunjire ca `e25-sim-b/cod/simM16.py` (scrierea pe f16 cu `.half()`, citire înapoi pe 32). RF k = blocurile drumului luate câte k,
  fiecare bucată refăcută la drumul înapoi (`torch.utils.checkpoint`, fără reintrare; se ține doar intrarea bucății).
- Brațele, pe 4 × 256, tot textul: **(0)** nimic; **M** = M16 (3); **R** = RF k = 2; **MR** = M16 (3) + RF k = 2.
  Dacă bucla intră: **L**, **LM**, **LR**, **LMR** pe felia lui B2 (192.000 de simboluri).

## Probele și pragurile (fixe de acum)
1. **La bit (200 de pași, sămânța 1):** R față de (0) și MR față de M: pierderea fiecărui pas și amprenta SHA-256 a greutăților de la capăt.
   **Trece („refacerea nu se mănâncă cu 16 biții”) dacă MR = M la bit** (și R = (0) la bit, ca martor că refacerea mea e corectă; dacă martorul pică, mă opresc și caut greșeala).
2. **Memoria (măsurată, un lot mic de 4 × 128; activările ținute după drumul înainte, cu `saved_tensors_hooks`; starea după formulă:
   w 4 + g 4 + m 4 / 2 + v 4 + `acc` 4 / 2 octeți pe greutate):** economia lui MR față de (0) ≥ 0,95 × (economia lui M + economia lui R) → **„se adună”**; altfel „se mănâncă”.
3. **Timpul (pas cu pas, intercalat, ordinea rotită, 40 de runde după 5 de încălzire):** costul lui MR față de (0) ≤ costul lui M + costul lui R + 5 puncte
   procentuale → **„se adună”**; altfel „se mănâncă”. (Pe procesor, M costă rotunjirea făcută în Python; pe placă nu e aceeași cifră.)
4. **Doar dacă bucla intră:** LM (1.500 de pași, felia, 3 semințe) față de L din B2: **trece dacă |media LM − media L| < zgomotul lui L (0,0254) și niciun infinit**
   la scrierea pe f16 (vârful de normă al buclei de la pasul 50 e motivul probei); LR = L și LMR = LM la bit pe 200 de pași, ca la proba 1.

## Ce cred că iese
- Proba 1: MR = M la bit și R = (0) la bit — **95 %** (refacerea pe procesor e deterministă; rotunjirea se face după drumul înapoi, pe aceleași numere).
- Proba 2: economiile se adună aproape exact (raport 0,98 … 1,02), fiindcă ating zone diferite (starea față de activări) — **97 %**.
  La 4 × 256, lot mic de 4: activări (0) ~40 MB, R ~12 MB; starea 20 → 16 octeți pe greutate (−17 MB din ~85).
- Proba 3: R +25 … +35 %, M +5 … +30 % (rotunjirea în Python), MR ≈ suma lor ± 5 → „se adună” **80 %**.
- Bucla: B4 trece ~30 % (predicția din `simB`), deci probabil nu intră. Dacă intră: LM trece 75 % (|acc| la vârf ~12 față de 65.504: încape).
- Socoteala la 12 × 768 (din cifrele deja predate, nu din proba asta): M16 (3) eliberează 4 octeți × 98.032.128 = **374,0 MiB**, RF k = 2 **1.389 MiB**
  (c = 16 al modelului mic; `e25-sim-c`), împreună **~1.763 MiB**; timpul: +29 % al refacerii, M16 ~0 pe placă (presupus: rotunjirea intră în `opt_step`).

## Ce nu va spune proba
Nimic despre placă, despre programele pe 8 / 16 biți ale motorului sau despre c-ul motorului (Cyber-GPU îl dă). „La aceeași memorie” nu se
cumpără nimic cu memoria eliberată (ar fi întrebarea lui SIM-A3, închisă ca „informativă”): doar se măsoară cât se eliberează împreună și cât costă.
