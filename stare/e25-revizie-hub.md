GATA
# Stare: Echipa 25 — revizia hub-ului (`e25-revizie-hub`)

**Actualizat:** 2026-12-24 08:52 (ora României) · **de:** sesiunea e25-revizie-hub, a cincea (runda a cincea, nota centrului 24 dec 08:25)

## Acum
- **Runda a cincea gata**, toate trei părțile; nimic schimbat în afara dosarului meu.
- (1) Partea 4 refăcută pe hub-ul de acum: **16 fișiere schimbate, 5 mutate întregi, 0 sărite**, cu `diff -u` pe fiecare fișier. Îndreptate față de runda a patra: rândul 21 din `DECIZII.md` (orarul valului 2, rescris întreg), orarele din `PROIECTE.md` / `RESURSE.md`, și o greșeală a mea (copiile de dinaintea părții 4 s-ar fi sărit: merg acum în `arhiva/2026-12-24/partea-4/`).
- (2) Pragul pe comandă: 8.000 de octeți pe comandă, 1.500 pe notă, 800 / 1.500 pe `stare` / `rezultat`, fișierul 80.000 (`wc -c`); regula de mutare cu rândul `- în vigoare:`; butonul `gata/prag_comenzi.py`, probat pe o copie: 80.861 → 62.411 octeți, dar C-210 și C-205 rămân peste prag până își scurtează proiectele rândurile.
- (3) A doua trecere prin dosarele valului 2: 8 constatări; cea mai grabnică — semnul `in-lucru` se ia după 3 ore de la „început”, iar e25-sim-d / -sim-b / -sim-c lucrează 4–7 ore → două sesiuni pe același dosar, probabil de la ~11:45 (propunerea 3.5b).

## Predat
- PREDARE → centru: `echipa-25/e25-revizie-hub/gata/PARTEA-4.md` — diferența întreagă a părții 4; se pune cu `python3 echipa-25/e25-revizie-hub/gata/propuneri.py --aplica` (comanda de `git add` / commit e în fișier); se reface pe forma nouă a hub-ului cu `python3 echipa-25/e25-revizie-hub/gata/face_partea4.py`.
- PREDARE → centru: `echipa-25/e25-revizie-hub/gata/RUNDA-5.md` — A: ce s-a schimbat în partea 4; B: pragul pe comandă (textul gata: `propuneri.py --aplica --doar 3.7`; butonul `gata/prag_comenzi.py`, fără `--aplica` doar arată); C: a doua trecere (tabelul dosarelor + 8 constatări).
- `gata/CITESTE.md` (rând nou sus), `PREDICTIE.md` (rândul R5, cu „Ieșit”).

## Urmează
- Nimic. Doar dacă centrul lasă o notă nouă la sfârșitul `SARCINA.md`.

## Blocaje
- Aștept centrul: propunerea 3.5b (semnul reînnoit) e grabnică — de pus în `echipa-25/REGULI.md` și ca notă în `SARCINA.md` a lui e25-sim-b, -sim-c, -sim-d, -integrator înainte de ~11:30 (`gata/RUNDA-5.md`, C.1).
