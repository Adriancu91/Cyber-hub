# SIM-MA · Media punctelor din răcirea lui A — REZULTATUL (24 dec 2026, 18:50)

**SIMULARE pe procesor**, model mic 4 × 256, Wikipedia RO (CC BY-SA 4.0), același montaj ca SIM-L. Cerută de nota centrului
din 24 dec, 11:16, p. (2). Predicția: `simMA/PREDICTIE.md` (în hub înaintea cifrelor, commit `e5307e049`).
Cifrele: `rezultate/simMA/media-A-s1.json`, `media-A-s2.json` (+ `media-Ap-s*.json`, în plus); notele finale în `rezultate/simT/A-s*.json`.
Tabelul îl reface `python3 cod/analizaMA.py`, doar din aceste fișiere. Punctele le-a salvat `cod/simT.py`, mediile le face `cod/mediaA.py`.
**Abatere (scrisă și în predicție):** punctele SIM-L se pierduseră cu mașina; am refăcut n1 și A. Refacerea dă **la bit** notele
SIM-L (n1, A, A′, ambele semințe: diferența 0,000000), deci punctele sunt ale acelorași rulări.

## Tabelul (biți pe octet pe proba nevăzută; mai mic = mai bine), brațul A, răcirea liniară 1.125 → 1.500
| punctul (pasul nopții a doua) | lr | s1 | s2 |
|---|---|---|---|
| 1.200 | 8,0e-4 | 2,0102 | 2,0096 |
| 1.275 | 6,0e-4 | 1,9795 | 1,9825 |
| 1.350 | 4,0e-4 | 1,9526 | 1,9544 |
| 1.425 | 2,0e-4 | 1,9325 | 1,9303 |
| **1.500 = final** | 0 | **1,9183** | **1,9172** |
| media 3 (1.350 … 1.500) | | 1,9222 | 1,9217 |
| media 5 (1.200 … 1.500) | | 1,9221 | 1,9228 |
| **media 3 − final** | | +0,0039 | +0,0045 |
| **media 5 − final** | | +0,0038 | +0,0056 |

**Zgomotul** = |A-s1 − A-s2| = **0,0011**; 2 × zgomotul = **0,0022**.

## Verdictul, după pragul centrului (scris dinainte)
- „Ajută dacă media bate finalul cu peste 2 × zgomotul”: media 3 − final = **+0,0042**, media 5 − final = **+0,0047** (media semințelor)
  → **NU AJUTĂ**, la ambele semințe. Mai mult: media e **mai slabă** decât finalul, cu peste 2 × zgomotul.
- În plus (fără prag), pe A′: media 3 − final = +0,0045, media 5 − final = +0,0055: același semn.

## Ce am prezis și ce a ieșit
- „Nu ajută” ✔. Media 3 − final: am zis +0,002 … +0,010 → +0,004 ✔. Media 5 − final: am zis +0,010 … +0,030 → **+0,005, greșit**:
  media celor 5 iese aproape cât media celor 3, deși punctul 1.200 e cu 0,09 mai slab decât finalul. Media greutăților e mult mai bună
  decât media notelor (care ar fi ~1,96): punctele stau pe aceeași vale, iar media lor cade aproape de fund, dar nu chiar în el.

## Paza
- Notele punctelor scad la fiecare punct (răcirea lucrează până la capăt) ✔. n1, A, A′ refăcute = SIM-L la bit ✔.

## Ce nu spune proba
- La acest model, mic și departe de capăt, răcirea liniară până la 0 lasă finalul cel mai bun; media nu mai are ce netezi.
  Cu rata care nu coboară până la 0, sau pe un model aproape plat (Kronos), media poate ieși altfel; aici n-am încercat.
- Media pe palier (SIM-M, brațul B) **a** ajutat (−0,059 față de cel mai bun punct de palier); cele două nu se bat cap în cap:
  pe palier media ține locul răcirii, după răcire n-are ce adăuga.
- Totul e SIMULARE pe procesor; nimic de aici nu e măsurat pe placă.

## Ce înseamnă (citire, nu ordin)
Media ultimelor puncte din răcire **nu e un câștig gratuit** la acest montaj: punctul final rămâne cel de dat mai departe.
