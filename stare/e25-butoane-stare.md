GATA
# e25-butoane-stare — starea (2026-12-28 19:40, ora României)

**Pasul:** toți cei patru pași din `SARCINA.md` sunt făcuți într-o singură sesiune (28 dec, 19:34–19:41).

## Ce e predat și unde
- `echipa-25/e25-butoane-stare/unelte/stare` — nivelul 1, 20 de rânduri la probă (limita 25).
- `echipa-25/e25-butoane-stare/unelte/stare-generala` — nivelul 2, 72 de rânduri la probă (limita 80).
- `echipa-25/e25-butoane-stare/unelte/analiza` — nivelul 3; proba: `echipa-25/e25-butoane-stare/ANALIZA-2026-12-28.md` (327 de rânduri, cu locurile `<centrul: …>`).
- `echipa-25/e25-butoane-stare/unelte/CITESTE.md` — cum se cheamă, ce nu fac, unde ghicesc.
- `echipa-25/e25-butoane-stare/IESIRE.txt` (ieșirile probei), `PREDICTIE.md` (scrisă înainte de probele 2 și 3; la `stare` am rulat întâi, e scris acolo).

PREDARE → centru: **trei unelte de stare, doar citire** (`stare`, `stare-generala`, `analiza`) în `echipa-25/e25-butoane-stare/unelte/`. Verificare: `git clone` al hub-ului într-un dosar de probă, apoi `HUB=<copia> echipa-25/e25-butoane-stare/unelte/stare` (la fel celelalte două); după rulare `git -C <copia> status --short` e gol (probat: 0 rânduri). Se compară cu `IESIRE.txt`.

## De știut la mutarea în `centru/unelte/`
- Acolo există deja un `stare` (cel vechi, cu `control`): centrul alege dacă îl înlocuiește sau dă alt nume celui nou. N-am atins `centru/`.
- Uneltele nu fac `git pull`: hub-ul se aduce la zi înainte.
- „Următoarea pornire” e citită din rândul „Orare după…” din `centru/PREDARE.md`; dacă centrul schimbă forma rândului, apare `?`.
- „sigur OS / sigur motor” e o căutare de text (codul și „sigur” pe același rând), nu verdictul reviziei.
- Probat o singură dată, pe hub-ul de azi (19:39). Nu am probat pe un hub cu fișiere lipsă.

## Ce urmează
Nimic în `SARCINA.md`. Echipa se închide la 20:00.

## Blocaje
Niciunul.
