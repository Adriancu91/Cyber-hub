# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-17 02:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S201 rulează în Windows** (fără bucăți la 608 min, sămânța 1164), pornită 19:00:27; la 02:15 (17 dec) minutul 434 din 608, pasul 79.892, 6.033 MB / 65 °C. Sfârșit ~05:09, plus examenele (~05:20).
- **1.6 citită** (raportul OS din hub): antrenată până la buget, R = 32.990, modelul scris și recitit; raportul final lipsește (blocajul de la 18:49). Nota la română nu există încă.
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163).
- Testele: 1744 trec, 1 sărit (16 dec, la S198).

## Urmează
- **S200 — nota modelului din 1.6**, în Windows (procesor), după S201, când `.kgr`-ul e adus. Toate cele 5 note. Regula scrisă pe 16 dec 11:15: fără raport final, rularea e formal „nevalidă”; dacă nota contează totuși ca K1 hotărăște Adrian (întrebat).
- **S202 — rezerva pentru 17 dec** (nouă, `aprobat`): cu bucăți la 76 min, sămânța 1164, ~1 h 20. **Mutată ziua** (planul centrului, 16 dec 23:59): pornește între 09:00 și 17:00, după probele OS E → F → 2.4 → D; nu mai pornește dimineața devreme.
- **S199 — dovada 1.5**, procesor, când vine fișierul. Noaptea 17→18 se scrie la 17:15. 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul de noapte S195, gata de copiat** (centrul, cu „da”-ul lui Adrian, `DECIZII.md` 15 dec 19:18). Sursa pe workstation, în dosarul Kronos: `lucru/pachet_os/S184_R0_t304_s1163_start/` (5 fișiere cu `SHA256SUMS`). Lista cu octeți și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos. `SHA256SUMS` are SHA-256 `585f7acc…eaf09d`.
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți (nota la română):** 2 h ≤ **1,3503** (Adrian, 15 dec 11:09), noapte ≤ **1,2818** (zgomot 0,0026 pe 4 semințe). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul, 1.6:** `model_513_pas_32990.kgr` (392.352.768 octeți, SHA-256 `62431d54…df891`) adus în Windows, într-un dosar al centrului (de ex. `C:\Kronos\cyber-test\kgr-din-os\`), cu locul scris în `placa/COADA.md`. Fără repornire și fără placă cât merge S201. Executantul Kronos nu ia nimic de pe `CYBERDATE` sau de pe stick.
- **Centrul, lista E (nota din OS; pe `cand-739b`, cererea OS de la 02:08):** dacă o rulați, varianta cu toate cele 5 note (`--note-kronos`) dă și comparația OS / Windows pe același model. Nota din OS are nevoie de același răspuns al lui Adrian ca S200.
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (rândurile `bucata SHA-256`; la `examen_bpb` trebuie `1f794ede…95deb`).
- **Centrul:** workstation-ul rămâne în Windows până când `laborator-ocupat.txt` = LIBER și cifrele S201 sunt urcate (~05:20–05:30); apoi placa e a probelor E, F, 2.4, D. Verdictul 1.6 se dă pe nota la **română**, nu pe `examen_bpb` (limita lui e 0,4693).

## Blocaje / nevoie de Adrian
- **Nou: nota modelului din 1.6 contează ca probă K1, deși raportul final s-a pierdut?** Recomandat da (oprire la buget, fără eroare, model recitit la octet); de răspuns înainte să se vadă nota (lista E o poate afla chiar în dimineața de 17 dec). Pragul rămâne 1,3503.
- **Accesul centrului la `CYBERDATE`** (îl cere centrul dimineața): fără el modelul din 1.6 nu ajunge în Windows și S200 nu se poate face.
- **Prag K1 de noapte și la 608 min?** Perechea din Windows există (S196, o sămânță: 1,2214); mai cere 1–2 nopți (S201, care rulează acum, e una din ele); recomandat da.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
