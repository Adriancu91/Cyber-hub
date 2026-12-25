# SIM-M16 (R-7, „starea pe 16 biți”) — PREDICȚIA, scrisă înaintea rulărilor (2026-12-25 06:10, ora României)

**SIMULARE pe procesor** (2 nuclee, în cloud), model mic 4 × 256, Wikipedia RO (CC BY-SA 4.0; aceeași împărțire și același vocabular ca SIM-5,
refăcute cu `cod/aduce.py`: sha256 al sursei și numărul de simboluri ies identice cu `date/MANIFEST.json`). Nimic de aici nu spune ceva despre placă.

## Montajul (scris înainte)
- Rețeta lui SIM-5 (`cod/sim5.py`): lot 16 ferestre × 128, lr 1e-3 constant după 100 de pași de încălzire, tăierea gradientului la 1,0,
  AdamW β = (0,9, 0,95), wd 0,1, aceeași alegere a ferestrelor. **Lotul se împarte în 4 loturi mici de câte 4 ferestre** (ca adunarea de 4 a motorului);
  `acc` = suma gradientelor lor (fiecare pierdere împărțită la 4), apoi tăierea, apoi pasul AdamW. Codul: `cod/simM16.py`.
- **16 biți = IEEE f16** (formatul copiilor f16 ale motorului), rotunjire la cel mai apropiat.
  (1) m citit, folosit pe 32, scris înapoi rotunjit după fiecare pas; (2) `acc` scris rotunjit după fiecare lot mic; (3) amândouă.
- **T = 1.500 de pași** (ca un braț să stea sub 20 de minute: ~0,44–0,60 s pe pas aici); nota (biți pe octet, proba nevăzută, 640 de ferestre)
  la pașii 375, 750, 1.125 (cele 3 puncte de pe drum) și 1.500, plus din 100 în 100. Semințele 1, 2, 3 la fiecare variantă (12 rulări).
- Se numără la fiecare scriere pe f16: valorile nenule ajunse la zero, cele infinite, cele subnormale, cel mai mare |m| și |acc|.
  La variantele pe 32 de biți se numără, din 10 în 10 pași, ce s-ar fi pierdut.

## Pragul (al centrului, neschimbat)
**Trece** dacă |media celor 3 semințe ale variantei − media celor 3 semințe ale lui (0)| la T este **sub zgomotul lui (0)**,
iar zgomotul = cea mai mare − cea mai mică notă dintre cele 3 semințe ale lui (0) la T. Diferențele pe aceeași sămânță le dau lângă, fără prag.
**Dacă o variantă pică cu rotunjirea simplă:** o singură încercare cu o scară pe tensor (putere a lui 2, pe 32 de biți, aleasă la fiecare scriere
din max|x|; `--scara`), aceleași 3 semințe, același prag; costul spus (octeți, reduceri pe pas, timp).

## Paza liniei de bază (înaintea oricărei comparații)
(0)-s1 trebuie să scadă lin (nicio urcare între două note din 100 în 100 mai mare de 0,02) și să stea la cel mult 0,02 de S4-s1 din SIM-5
(același lot, doar împărțit în 4) la pașii 300 … 1.500 comuni. Altfel mă opresc și caut greșeala.

## Ce cred că iese (înainte de cifre)
Am văzut doar o probă de viteză de 30 de pași (sămânța 1): la pasul 30 nota lui (3) diferă de (0) cu ~1e-7, nicio valoare infinită,
max|m| ~0,05, max|acc| ~0,1–0,2; ~1 % din m și ~2–3 % din `acc` ar ajunge la zero, iar ~2/3 din m sunt subnormale pe f16.
- Zgomotul lui (0) la 1.500: **0,005–0,015** biți pe octet (nota ~2,16–2,18).
- **Nicio valoare infinită** în nicio variantă (max|m| < 1, max|acc| < 10, departe de 65.504) → intervalul de sus **încape fără scară**.
  Problema, dacă e, vine de jos: valorile foarte mici (subnormale / zero), mai ales la rândurile simbolurilor rare din tabelul de intrare.
- (1) m pe 16 biți: diferența **+0,000 … +0,008**; șansa să treacă ~65 %.
- (2) `acc` pe 16 biți: **+0,000 … +0,004**; șansa ~80 % (rotunjirea unei sume de 4 e mică față de zgomotul lotului).
- (3) amândouă: **+0,000 … +0,010**; șansa ~55 %.
- Fracția ajunsă la zero rămâne **sub 5 %** la m și la `acc` și crește spre capăt (gradientele se micșorează).

## Ce nu va spune proba
Nimic despre placă, despre 12 × 768 sau despre zeci de mii de pași; nu spune nimic despre v (rămâne pe 32), nici despre bf16.
