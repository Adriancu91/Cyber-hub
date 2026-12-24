# Proba D2c — brațul (c) cu încă 2 semințe (informativ) · e25-cercetas, 2026-12-25 01:12

**Pe scurt:** SIMULARE pe procesor, model 4 × 256, lumea inventată (2.000 de oameni fictivi × 6 atribute). Brațul (c) = o singură
formulare a biografiei + întrebările jumătății „învățare” amestecate în pregătire. Semințele noi: **c3 39,03 %**, **c4 47,15 %** la
oamenii nevăzuți (potrivire exactă). Cu semințele vechi (23,10 / 59,55 %): **media (c) pe 4 semințe 42,21 %**, față de (b)
(5 formulări) **39,83 %** pe 6 semințe și (a) (o formulare, întrebările după) **7,70 %** pe 6 semințe. Fără prag (cerută informativ).

| Braț | Semințe | Media | Cea mai slabă | Cea mai bună |
|---|---|---|---|---|
| (a) o formulare, întrebările după | 6 (D, D2) | 7,70 % | — | 10,38 % |
| (b) 5 formulări + ordinea amestecată | 6 (D, D2) | 39,83 % | 16,52 % | — |
| (c) o formulare + întrebările amestecate în pregătire | 4 (D2, D2c) | **42,21 %** | 23,10 % | 59,55 % |

- **Citirile scrise dinainte (`PREDICTIE.md`, commit 23:15):** (1) ambele semințe noi peste cea mai bună (a) (10,38 %): **da**;
  (2) media (c) în ±10 puncte de media (b): **da** (+2,38). Deci: (c) e „sigur” peste (a) pe toate 4 semințele; față de (b), „cam cât”
  — nu spun că unul e mai bun.
- **Pe atribute (nevăzuți), c3 / c4:** universitatea 68,7 / 64,9 %, firma 60,0 / 77,0 %, specializarea 46,1 / 65,1 %; cele mai slabe:
  orașul unde lucrează 13,6 / 15,4 % și data nașterii 16,7 / 26,7 %. Ca la c1 / c2: (c) urcă mai ales la atributele cu puține valori.
- **Paza liniei de bază:** trece — memoria biografiilor 99,8 / 99,9 %, întrebările văzute 100 %; pierderea scade lin (0,43 la capăt).
- **Ce nu spune proba:** totul e o lume inventată, pe un model mic, pe procesor. Întinderea dintre semințe rămâne mare la (c)
  (de la 23 la 60 %). La (c) modelul vede și forma întrebării în pregătire, deci câștigul poate veni în parte din formă, nu din fapte.
- **Cât a durat:** 2 rulări, ~1 h 54 min (23:16–01:10), pe rând, 2 fire (c3 56,5 min, c4 57,9 min).
- **Cum se reface:** `python3 ../proba-d/genereaza.py --iesire /home/claude/proba-d-date` apoi `bash lant5.sh` (din acest dosar; torch
  pentru procesor). **Cum se verifică (secunde):** `python3 -I analiza.py` → `analiza-rezultat.txt`.
- Datele probei sunt doar pentru SIMULARE (oameni inventați); nimic din ele nu intră în textele lui Kronos.
