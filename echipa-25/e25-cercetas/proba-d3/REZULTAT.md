# Proba D3 — „câte formulări ajung” — rezultatul (2026-12-24 22:45)
**SIMULARE pe procesor (2 fire), model 4 × 256, lumea inventată a probei D** (2.000 de oameni × 6 atribute; nimic pentru datele lui Kronos).
Programul `proba-d/antreneaza_d.py` neschimbat, brațul (b) cu k formulări pe om + ordinea amestecată, 7.200 + 1.200 de pași, lot 16 × 128,
**același buget la toate brațele**. Pragul și predicția: `PREDICTIE.md` (commit 14:16, înaintea rulărilor). Cifrele: `analiza-rezultat.txt`.

## Cifrele (nota pe cei 1.000 de oameni nevăzuți la întrebări, potrivire exactă)
| k formulări | sămânța 1 | 2 | 3 | media | treceri prin text |
|---|---|---|---|---|---|
| 1 (ordinea amestecată) | 3,43 % | 5,88 % | 3,33 % | **4,21 %** | 124 |
| 2 | 24,20 % | 24,85 % | 11,32 % | **20,12 %** | 62 |
| 3 | 24,18 % | 51,70 % | 49,33 % | **41,74 %** | 42 |
| 5 (din D și D2) | 32,15 % | 61,20 % | 16,52 % | **39,83 %** pe 6 semințe (4–6: 57,38 · 40,42 · 31,32); pe 1–3: 36,62 % | 25 |
| reper (a): o formulare, ordinea fixă, 6 semințe | | | | 7,70 % | |
Paza trece la toate cele 9 rulări noi: memoria biografiilor 98,8–99,9 %, întrebările văzute 98,9–99,5 %. Pierderea a scăzut lin.

## Verdictul la prag (pragul meu, scris dinainte)
- Câștigul lui 5 față de 1: G(5) = **35,6 puncte**; „cea mai mare parte” = 75 % = 26,7 puncte. Valabil: cea mai slabă sămânță la 5 (16,5 %)
  e peste cea mai bună la 1 (5,9 %).
- k = 2: G = 15,9 puncte = **45 %** din câștig → nu ajunge. k = 3: G = 37,5 puncte = **105 %** din câștig → trece; cea mai slabă sămânță
  la 3 (24,2 %) e peste cea mai bună la 1 (5,9 %).
- **VERDICT: ajung 3 formulări („sigur”, după regula scrisă dinainte).**
- Ce NU spune: că 3 e mai bun decât 5 (41,7 % față de 39,8 % e în zgomot: întinderea e de 28 de puncte la 3 și de 45 la 5). Spune doar
  că de la 3 formulări se vede tot câștigul măsurat la 5, la acest buget și la această mărime. Cu 3 semințe, saltul se află între 2 și 3.

## Ce a ieșit față de predicție
- k = 1: 4,2 % (prezis 10 %, 6–16 %) — **greșit**: amestecul ordinii singur nu ajută, ba chiar e **sub** ordinea fixă (a) (7,7 %).
- k = 2: 20,1 % (prezis 22 %) — da. k = 3: 41,7 % (prezis 29 %, 15–45 %) — în interval, sus.
- Verdictul: „k = 3” l-am dat cel mai probabil (~45 %) — da; „sigur” îl credeam puțin probabil (~25 %) — a ieșit „sigur”.

## Cât a durat, cum se reface
- 9 rulări × 47–62 de minute ≈ **8 ore 20 de minute** pe 2 fire (14:21 → 22:41), în bucăți de 1.800 de pași, fiecare urcată în hub.
- Refacere: lumile și vocabularul ca în capul lui `lant4.sh` (comenzile sunt acolo), apoi `bash lant4.sh`; verificarea doar din fișiere:
  `python3 analiza.py` (secunde). Verificarea reluării: pierderea la pașii 100 / 200 = 4,0081 / 1,7235, ca la D și D2.

## Ce înseamnă (pentru centru; doar despre această simulare)
- La un fapt, „de câte ori e spus altfel” contează mai mult decât „de câte ori e citit”: k = 1 citit de 124 de ori dă 4 %, k = 3 citit de
  42 de ori dă 42 %. Trei formulări diferite ale aceluiași fapt par să fie pragul la modelul 4 × 256; la alte mărimi nu știu.
- Granița rămâne: lumea și șabloanele sunt doar pentru SIMULARE; dacă așa ceva ar putea intra vreodată în textul lui Kronos e întrebarea
  centrului către Adrian, nu propunerea mea.
