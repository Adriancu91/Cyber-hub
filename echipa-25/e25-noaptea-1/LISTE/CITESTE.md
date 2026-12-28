# LISTE — listele `teste.txt` ale primei nopți la 16 × 768 (pasul 1 al sarcinii)

Scris de `e25-noaptea-1`, 28 dec 2026. **Doar hârtii: nimic de aici nu a pornit și nu pornește nimic.**
Rândurile sunt cele din `docs/LISTA-NOPTII.md` (depozitul OS); eu doar le-am combinat, cu programul `fa-listele.py` (scris aici).
Fiecare listă a trecut prin `tools/verifica-rand.py` la commitul OS **`b5bc6f0`** (P6-661, ultimul `[candidat]` din `main` la 28 dec, 19:35):
**toate rândurile `PRIMIT`**, ieșirea întreagă, mărimea și SHA-256 ale fiecărei liste în `DOVADA.txt`.

## Cum am citit alegerile
- **Discul** (acordul din `centru/PENTRU-ADRIAN-3-IAN.md` §2): **A** = întâi copia întreagă a punctului 117.064 (`antrenare punct-deoparte`), apoi acordul (`antrenare punct-nou 117064`); **B** = doar acordul; **Z** = niciun acord în listă („de la zero” pe un loc de lucru gol).
- **Economiile** (alegerea 3 a lui Adrian): „cu” = lucrul pe bucăți (`--faza-bucati`) + paza (`--garda-scara --garda-creste 250`); „fără” = rândul fără aceste trei cuvinte.
- **Forma pachetului**: listele simple sunt pentru un pachet care are deja 16 straturi (așa scrie ciorna lui Kronos, §2.1: „din prima, fără mărire pe drum”); cele cu `-mareste16` în nume sunt pentru un pachet de 12 straturi crescut la 16.

| Alegerea | Pachet de 16 straturi | Pachet de 12 crescut la 16 |
|---|---|---|
| A, cu economii (recomandarea de azi) | `A-economii.txt` | `A-economii-mareste16.txt` |
| B, cu economii | `B-economii.txt` | `B-economii-mareste16.txt` |
| Z, cu economii | `Z-economii.txt` | `Z-economii-mareste16.txt` |
| A, fără economii | `A-fara-economii.txt` | `A-fara-economii-mareste16.txt` |
| B, fără economii | `B-fara-economii.txt` | `B-fara-economii-mareste16.txt` |
| Z, fără economii | `Z-fara-economii.txt` | `Z-fara-economii-mareste16.txt` |

## Ce depinde de hotărâri încă neluate (în fiecare listă)
1. **A sau B** — hotărârea lui Adrian de pe ~3 ianuarie (copia deoparte întâi, sau direct). Nu se poate da înapoi.
2. **Cu sau fără economii** — alegerea 3 a lui Adrian.
3. **`--mareste-16`** — de forma pachetului pe care îl face Kronos (B2, ~3–4 ian). Se alege coloana din tabel după pachetul de pe disc.
4. **`--pasi-513 170000`, `--punct-513 4000`, `ceas 30`, `ore-max 10`, `reia 2`** — sunt exemplul sesiunii OS; cifrele adevărate le pun Kronos (bugetul, ciorna §8) și centrul (orele nopții). O cifră schimbată = altă sumă: se rulează din nou `fa-listele.py`.
5. **Candidatul** — verificarea e la `b5bc6f0`. Dacă noaptea pleacă pe un candidat mai nou, listele se trec din nou prin unealtă la acel commit (`python3 fa-listele.py <depozitul OS>`).
6. **`117064`** — pasul punctului de pe disc; se compară cu ce arată `antrenare punct-513` în seara de 5.

## De știut, cinstit
- **Unealta judecă doar forma rândului**, nu dacă rândul se potrivește cu pachetul de pe disc (lecția din 24 dec, `placa/GHID_OPUS.md` §7).
- **Listele Z:** pe discul de azi (punctul 117.064, de 12 straturi) rândul de 16 straturi ar fi **refuzat înainte de primul pas** (T46-2; `stare/cyber-universe.md` r. 16) — probabil, citit din stare, nu urmărit de două ori în cod. Z are rost doar dacă locul de lucru e gol în seara de 5.
- **Listele „fără economii”:** pornirea rapidă (ZERO-ACC) e în program, nu în rând — nu se scoate din listă. Fără `--faza-bucati` rândul e scris o singură dată și cere un pachet fără fază pe bucăți (alt pachet de la Kronos). **N-am găsit nicio probă pe placă la 16 × 768 fără lucrul pe bucăți și fără pază**; cuvintele de memorie (`--zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit`) le-am lăsat, fiindcă fără ele mărimea asta probabil nu încape. Dacă Adrian alege „fără”, centrul cere întâi sesiunii OS rândul și o probă.
- **Lista întreagă nu a fost repetată într-o singură pornire în simulare** (`docs/LISTA-NOPTII.md` §6); bucățile ei da.
