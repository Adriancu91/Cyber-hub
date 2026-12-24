# SIM-E · Straturile sărite — REZULTATUL (24 dec 2026, 17:20)

**SIMULARE pe procesor**, model mic **8 × 256**, Wikipedia RO (CC BY-SA 4.0), 24 MB de antrenare, aceeași probă de 640 de ferestre.
Fișa: `echipa-25/e25-cercetas/fise/E-straturi-sarite.md`. Predicția: `simE/PREDICTIE.md` (commit `85cb2de6e`, înaintea cifrelor).
Cifrele: `rezultate/simE/B0-s1.json`, `B0-s2.json`, `PLD-s1.json`. Tabelul și verdictul le reface `python3 cod/analizaE.py`
(citește doar json-urile). Timp egal: **7.200 s de antrenare pe braț** (notările nu intră în ceas), rata pe ceas (cosinus până la 10 %).
PLD: θ̄ = 0,5, γ = 100 / 8.436 (pașii lui B0-s1).

## Pe scurt
**PLD nu trece la model mic.** Face cu 22 % mai mulți pași în același timp (sare în medie 2,25 din 8 straturi), dar fiecare pas învață
mai puțin: la capăt e **mai slab cu +0,034 biți pe octet** decât B0, peste 2 × zgomotul, și nu ajunge niciodată la nota lui B0.

## Tabelul (biți pe octet pe proba nevăzută; mai mic = mai bine)
| braț | pași în 7.200 s | s pe pas | straturi calculate (medie) | la 80 % din T | la 85 % din T | la T |
|---|---|---|---|---|---|---|
| B0-s1 | 8.436 | 0,853 | 8,00 | 1,7109 | 1,6959 | **1,6737** |
| B0-s2 | 7.779 | 0,926 | 8,00 | 1,7266 | 1,7122 | **1,6878** |
| PLD-s1 | 10.313 | 0,698 | 5,75 | 1,7484 | 1,7371 | **1,7142** |

**Zgomotul** = |B0-s1 − B0-s2| = **0,0141**; 2 × zgomotul = **0,0282**. Ținta (media lui B0 la T) = **1,6807**.
Zgomotul e mare fiindcă mașina a mers cu ~8 % mai încet la B0-s2 (7.779 de pași față de 8.436 în același timp): la timp egal pe ceas,
viteza mașinii intră în zgomot. O notez, nu schimb nimic.

## Verdictul, după pragul din fișă
- **(1) PLD ajunge la ținta 1,6807 în ≤ 85 % din T?** La 85 % are 1,7371; nu ajunge nici la T (1,7142) → **NU**.
- **(2) La T, PLD nu e mai slab decât B0 peste 2 × zgomotul?** PLD − B0 = **+0,0335** > 0,0282 → **NU**.
- **PRAGUL: NU TRECE** → „nu trece la model mic; rămâne pentru după Kronos mărit”, cum scrie fișa.
- **Rezerva scrisă dinainte:** B0 **nu s-a aplatizat** cum cere fișa: de la 80 % la T a mai câștigat 2,18 % (s1) și 2,25 % (s2), nu sub 1 %.
  Mai mult nu încape pe această mașină (un braț trebuie terminat într-o sesiune). Verdictul e deci pe un buget la care modelul încă învață.

## Ce am prezis și ce a ieșit
- B0 la T ~1,80–1,88 → a ieșit 1,674 / 1,688 (mai bun; am subestimat 8 straturi la 2 h). „B0 nu se aplatizează” ✔.
- PLD la T „−0,01 … +0,02 față de B0” → a ieșit **+0,034** (mai slab decât credeam). „La 85 % în urma țintei” ✔. „PLD nu trece” ✔.

## Ce s-a mai văzut (în afara pragului)
- **Câștigul de viteză e cel promis:** 0,698 s pe pas față de 0,889 (media lui B0) = **−21,5 %** pe pas; fișa socotea −23,5 % la 12 × 768.
- **La același calcul** (strat-pași = pași × straturi calculate; nu depinde de viteza mașinii), PLD e înainte doar la început și apoi
  rămâne în urmă tot mai mult: la 12,7 mii strat-pași −0,011; la 26,1 mii +0,004; la 37,6 mii +0,013; la 48,7 mii +0,017; la 59,3 mii
  (capătul lui PLD) +0,023 față de B0 la același calcul — iar acolo B0 nici nu-și terminase răcirea. Comparația asta pune față în față
  puncte cu rate diferite (rata merge pe ceas), deci e doar orientativă.
- PLD a învățat lin, fără salturi (nota scade la fiecare notare), ca și B0; nimic nu a divergent.

## Paza liniei de bază
- B0-s1 și B0-s2: nota scade la fiecare din cele 20 de notări (3,89 → 1,67 / 1,69) ✔; se reiau corect după fiecare bucată de ~19 min
  (6–7 bucăți pe braț; notele continuă fără salt la reluare) ✔. O singură mărime de model, deci regula „cel mare îl ajunge pe cel mic” nu se aplică.

## Ce nu spune proba
- Un singur PLD (o sămânță); zgomotul vine din două B0. Diferența PLD − B0 (+0,034) e doar puțin peste 2 × zgomotul (0,028), dar și
  condiția (1) cade clar, deci verdictul nu atârnă de o sămânță.
- Model de 8 straturi, departe de palier, text puțin (~2,7 treceri la PLD, ~2,1–2,2 la B0; PLD a repetat ceva mai mult textul, ceea ce îl
  dezavantajează puțin). Lucrarea din fișă e pe codoare de ~110 M+, nu pe generatoare mici; la Kronos mărit (mai multe straturi, mai
  aproape de palier) răspunsul poate fi altul. Nu am încercat θ̄ mai mare (mai puțin sărit).
- Totul e SIMULARE pe procesor; viteza de aici nu spune nimic despre placă.
