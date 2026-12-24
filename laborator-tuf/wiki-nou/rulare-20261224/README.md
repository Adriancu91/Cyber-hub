# Rularea `RULARE-TUF.md` pe TUF, 24 dec 2026 (nota centrului 14:40, punctul 3)

Pachetul: `echipa-25/e25-pachete/pachet_kronos` la `52e381e5f`, construit pe loc (ținta în afara hub-ului). Testele lui: 5 grupuri ok.
Arhiva: aceeași ca la `desface` (796.568.860 o., SHA-256 `94929cf0…`). Tokenizerul: `integrare/kronos/vectori/mic_f32.kgr`.
Toate ieșirile (textele, firele, perechile, lista W2, fișierele parquet) **rămân pe TUF**. Aici sunt doar numere.

| pasul | timp | memorie | rezultat |
|---|---|---|---|
| 1. lista W2 (`w2_id_titlu`, 2 parquet publice, ~467 MB) | 2,0 s | 288 MB | 442.389 rânduri; sumele parquet și TSV **la fel** ca în `RULARE-TUF.md` |
| 2. `wiki_nou` | 3 min 10 s | 93 MB | 551.002 citite; 441.162 în W2 după id, 150 după titlu; 5.550 prea scurte, 27 stricate; **103.081 texte de antrenare (62,58 M simboluri)**, 1.032 de validare (0,54 M) |
| 3. `discutii` (Oracol, Cafenea) | 1 min 54 s | 20 MB | 302 pagini, 9.230 de fire, 43.907 replici, 9.023 de perechi (5,80 M simboluri în fire, 1,89 M în perechi) |
| 4. `masura_fire` | 3,7 s | 34 MB | 6.870 de fire cu răspuns lung (> 20 de cuvinte, al altcuiva), 5,49 M simboluri în ele |

**Preliminar** (`RULARE-TUF.md`): bucata nouă are regulile 1, 2, 4 și 6 din `WIKI-NOU.md` §3, dar nu regula 3 (titlurile ținute
deoparte) și nici regula 5 (EC-1, examenele, validarea W2); `w2_curat`, `deoparte`, `ferit` sunt goale. Nu intră în nicio
antrenare până nu o trece Kronos prin filtrul lui, pe workstation; intrarea în antrenare e hotărârea lui Adrian.
De văzut de Kronos: printre primele titluri „noi” (după id) sunt și articole vechi („Automobile Dacia”), deci copia W2 nu are toate articolele de atunci.
