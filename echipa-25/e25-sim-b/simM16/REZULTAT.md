# SIM-M16 (R-7, „starea pe 16 biți”) — REZULTAT (2026-12-25 08:55, ora României)

**Toate trei variantele TREC pragul centrului; nicio valoare infinită; încape în f16 fără scară.** Dar (1) și (3) sunt puțin mai slabe în 2 din 3 semințe
(+0,002 / +0,0025 în medie, sub zgomotul de 0,0033): „la fel” e **nedovedit în ambele sensuri**, nu „dovedit egal”.

**SIMULARE pe procesor** (2 nuclee, în cloud), model mic 4 × 256, 1.500 de pași, Wikipedia RO (CC BY-SA 4.0). Nu spune nimic despre placă.
Condițiile și pragul: `PREDICTIE.md` (commit 0f71ee02c, înaintea oricărei rulări). Codul: `cod/simM16.py`, lanțul `cod/lantM16.sh`.
Cifrele: `rezultate/simM16/v<var>-s<sămânță>.json`. **Se verifică cu `python3 -I cod/raportM16.py`** (din `echipa-25/e25-sim-b/`; doar citește fișierele; ieșirea în `raport.txt`).
Notă de ordine: notele centrului din 24 dec 21:18 / 21:26 cereau SIM-M16 **înaintea** lui SIM-8; sesiunea de azi-noapte a făcut SIM-8 și a scris GATA fără ea. Am făcut-o acum.

## Paza liniei de bază — TRECE
(0)-s1 scade lin (fiecare notă din 100 în 100 mai mică decât cea dinainte) și reface S4-s1 din SIM-5 la a patra zecimală la 300 … 1.500
(același lot, doar împărțit în 4 loturi mici: diferențe sub 0,00005).

## Tabelul (biți pe octet pe proba nevăzută, 640 de ferestre; media a 3 semințe; mai mic = mai bine)
| variantă | la 375 | la 750 | la 1.125 | **la 1.500** | față de (0) | pe aceeași sămânță (s1; s2; s3) | verdict |
|---|---|---|---|---|---|---|---|
| (0) tot pe 32 de biți | 2,5919 | 2,3772 | 2,2533 | **2,1674** | — | (2,1684; 2,1652; 2,1686) | — |
| (1) m pe 16 biți | 2,5914 | 2,3774 | 2,2543 | **2,1694** | +0,0020 | −0,0014; +0,0040; +0,0036 | **TRECE** |
| (2) `acc` pe 16 biți | 2,5919 | 2,3767 | 2,2537 | **2,1673** | −0,0001 | −0,0001; −0,0005; +0,0003 | **TRECE** |
| (3) amândouă | 2,5913 | 2,3771 | 2,2537 | **2,1699** | +0,0025 | −0,0004; +0,0053; +0,0026 | **TRECE** |

**Zgomotul** lui (0) = 2,1686 − 2,1652 = **0,0033** (prag: |diferența| < 0,0033).

## Ce s-a pierdut la scrierea pe f16 (însumat pe 3 semințe)
| | ajunse la zero (din cele nenule) | infinite | subnormale | cel mai mare \|x\| văzut |
|---|---|---|---|---|
| m, la (1) | 0,23 % | **0** | 81 % | 0,058 |
| m, la (3) | 0,16 % | **0** | 81 % | 0,058 |
| `acc`, la (2) | 0,59 % | **0** | 56 % | 1,76 |
| `acc`, la (3) | 0,60 % | **0** | 56 % | 1,77 |
| la (0), doar numărat din 10 în 10 pași | m 0,47 %, `acc` 0,58 % | 0 | m 81 %, `acc` 57 % | m 0,052, `acc` 0,20 |

- **Sus încape fără scară:** cel mai mare `acc` e de ~37.000 de ori sub 65.504, cel mai mare m de ~1 milion de ori.
- **Jos se pierde precizie, dar nu se vede în notă:** 4 din 5 valori ale lui m și peste jumătate din `acc` sunt subnormale (mai puțin de 11 biți de precizie),
  iar ~0,2–0,6 % ajung la zero. La m, numărătoarea „doar numărat” (din 10 în 10 pași) și cea de la fiecare pas nu sunt aceeași măsură; ordinul de mărime e același.
- **Scara pe tensor nu a fost încercată:** regula cerea s-o încerc doar dacă rotunjirea simplă pică. Codul ei e gata (`--scara`, o putere a lui 2 pe tensor,
  4 octeți pe tensor, o căutare a maximului pe tensor la fiecare scriere) și ar muta valorile mici din subnormale în normale.
- Timpul pe pas aici (cu numărătoarea inclusă, deci nu e costul formatului): 0,435 / 0,449 / 0,560 / 0,565 s.

## Față de ce am crezut (`PREDICTIE.md`)
- Zgomotul: am zis 0,005–0,015 → 0,0033 (mai mic; pragul a ieșit mai strâmt decât credeam).
- (1): am zis +0,000 … +0,008 → +0,0020 (în interval); (2): +0,000 … +0,004 → −0,0001 (practic zero); (3): +0,000 … +0,010 → +0,0025 (în interval).
- Șansele (65 / 80 / 55 %) → toate trei au trecut. Nicio valoare infinită: potrivit. Fracția ajunsă la zero sub 5 %: potrivit (sub 1 %).
- N-am verificat dacă fracția ajunsă la zero crește spre capăt (am numărat doar totalul): rămâne nedovedit.

## Ce n-a mers / limite
- Diferențele pe aceeași sămânță (până la +0,005) arată că o rotunjire mică schimbă drumul antrenării cam cât o altă sămânță; n-am rulat un martor
  „(0) cu o perturbare fără sens de aceeași mărime”, deci nu pot despărți „f16 strică puțin” de „orice mică schimbare mută nota ±0,004”.
- m pe 16 biți e mai slab în 2 din 3 semințe: dacă e un efect real, e sub 0,003 biți pe octet aici. Cu mai multe semințe s-ar putea afla.
- `acc` ține aici gradientul fiecărei pierderi **împărțite la 4**; dacă motorul adună gradientele neîmpărțite, valorile sunt de 4 ori mai mari (mai puține subnormale).

## Ce nu spune proba
Nimic despre placă, despre 12 × 768 sau despre zeci de mii de pași. La un model mai mare gradientul tăiat la 1,0 se împarte pe mai mulți parametri,
deci fiecare valoare e mai mică: **acolo pot fi mai multe subnormale și zerouri decât aici** — de aceea, la Kronos, R-7 intră doar prin A/B, cu regula lui.
Nu spune nimic despre v (rămas pe 32 de biți), despre bf16 sau despre câștigul de memorie (−187 MiB fiecare, socoteala din `ECONOMIA-MOTORULUI.md`, nu măsurată aici).
