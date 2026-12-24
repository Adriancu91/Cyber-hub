# SIM-E · Straturile sărite — PREDICȚIA (scrisă 24 dec 2026, 11:15, înaintea oricărei cifre a probei)

**SIMULARE pe procesor.** Fișa: `echipa-25/e25-cercetas/fise/E-straturi-sarite.md`. Codul: `cod/simE.py`, `cod/lantE.sh`.
Mașina și textul: `cod/model.py` (al lui e25-sim-a, neschimbat; sărirea e făcută în `simE.py`, în jurul blocurilor), Wikipedia RO
24 MB (CC BY-SA 4.0), aceeași probă de 640 de ferestre.

## Ce rulez (fixat acum)
- Model **8 × 256**, lot 16 × 129, lr de vârf 1e-3, AdamW ca la celelalte probe. **Timp egal pe ceas:** fiecare braț are același buget de
  secunde de antrenare (notările nu intră în ceas). Rata urmează ceasul: încălzire 3 % din timp, cosinus până la 10 % la capăt.
- Viteza măsurată acum, pe această mașină (60 s, sămânța 9, doar viteza, fără note de comparat): B0 0,87 s pe pas; PLD 0,68 s pe pas
  (−22 %), 6,0 din 8 straturi calculate în medie.
- **Bugetul:** T = **7.200 s de antrenare pe braț** (~8.300 de pași la B0, ~2,2 treceri prin text; PLD face mai mulți pași, deci repetă
  mai mult textul — asta îl dezavantajează puțin, o notez). Regula fișei: bugetul trebuie să-l aplatizeze pe B0 (sub 1 % câștig în
  ultimele 20 % din T). Mai mult nu pot pe această mașină (un braț trebuie să se termine într-o singură sesiune: starea modelului nu
  încape în hub). **Dacă B0-s1 nu se aplatizează la 7.200 s, nu lungesc; rulez mai departe și scriu verdictul cu rezerva
  „B0 neaplatizat”.**
- Brațe, în ordinea asta: **B0-s1**, **B0-s2** (zgomotul), **PLD-s1**: θ̄ = 0,5, γ = 100 / pașii lui B0-s1. Dacă rămâne timp: PLD-s2.
- Nota: biți pe octet pe proba nevăzută, cu toate straturile, la 20 de părți egale din T (deci și la 85 % = 17/20).

## Pragul (copiat neschimbat din fișă)
- **Zgomotul** = |B0-s1 − B0-s2| la T. Ținta = media lui B0 la T.
- **PLD trece** dacă: (1) nota lui PLD la **≤ 85 % din T** e ≤ ținta **și** (2) la T, PLD nu e mai slab decât B0 cu peste 2 × zgomotul.
  Altfel: „nu trece la model mic”.

## Ce cred că iese
- B0 la T: ~1,80–1,88; **B0 nu se aplatizează** sub 1 % în ultimele 20 % (~65 %): rata încă coboară acolo.
- PLD face ~27 % mai mulți pași, dar fiecare pas învață mai puțin (un sfert din straturi sare, regularizare la un model mic).
  Cred că PLD la T e **la fel sau puțin mai slab** decât B0 (−0,01 … +0,02), iar la 85 % din T e **în urma** țintei, fiindcă rata
  lui încă n-a coborât (programul e pe ceas). **Cred că PLD nu trece** (~75 %).
