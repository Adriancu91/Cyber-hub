# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-17 05:35 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S201 antrenată, validă** (fără bucăți la 608 min, sămânța 1164; raportul întreg urmează): română **1,2241**, față de 1,2214 (S196) → diferența 0,0027 ≤ 0,0062, „marja acoperă sămânța la 608 min”. 111.906 pași, max 6.109 MB / 65 °C.
- **Placa e LIBERĂ din 17 dec 05:30**, calculatorul în Windows: e a probelor OS E → F → 2.4 → D. Kronos nu pornește nimic pe placă înainte de 09:00.
- **1.6 citită** (raportul OS din hub): antrenată până la buget, R = 32.990, modelul scris și recitit; raportul final lipsește. Nota la română nu există încă.
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163); 1,4331 / — / 1,2749 / 1,2241 (sămânța 1164).
- Testele: 1744 trec, 1 sărit (16 dec, la S198).

## Urmează
- **S200 — nota modelului din 1.6**, în Windows (procesor), când `.kgr`-ul e adus. Toate cele 5 note. Regula scrisă pe 16 dec 11:15: fără raport final, rularea e formal „nevalidă”; dacă nota contează totuși ca K1 hotărăște Adrian (întrebat).
- **S202 — rezerva pentru 17 dec** (`aprobat`): cu bucăți la 76 min, sămânța 1164, ~1 h 20. Pornește între 09:00 și 17:00, după probele OS E → F → 2.4 → D.
- **S199 — dovada 1.5**, procesor, când vine fișierul. Noaptea 17→18 se scrie la 17:15. 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul de noapte S195, gata de copiat** (centrul, cu „da”-ul lui Adrian, `DECIZII.md` 15 dec 19:18). Sursa pe workstation, în dosarul Kronos: `lucru/pachet_os/S184_R0_t304_s1163_start/` (5 fișiere cu `SHA256SUMS`). Lista cu octeți și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos. `SHA256SUMS` are SHA-256 `585f7acc…eaf09d`.
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți (nota la română):** 2 h ≤ **1,3503** (Adrian, 15 dec 11:09), noapte ≤ **1,2818** (zgomot 0,0026 pe 4 semințe). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul, 1.6:** `model_513_pas_32990.kgr` (392.352.768 octeți, SHA-256 `62431d54…df891`) adus în Windows, într-un dosar al centrului (de ex. `C:\Kronos\cyber-test\kgr-din-os\`), cu locul scris în `placa/COADA.md`. Executantul Kronos nu ia nimic de pe `CYBERDATE` sau de pe stick.
- **Centrul, lista E (nota din OS; pe `cand-739b`):** dacă o rulați, varianta cu toate cele 5 note (`--note-kronos`) dă și comparația OS / Windows pe același model. Nota din OS are nevoie de același răspuns al lui Adrian ca S200.
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (rândurile `bucata SHA-256`; la `examen_bpb` trebuie `1f794ede…95deb`).
- **Centrul:** S201 e urcată și laboratorul e LIBER, deci E, F, 2.4, D pot porni acum. Când se termină, un rând în `placa/COADA.md` că placa revine la Kronos și Windows pornit (pentru S202). Verdictul 1.6 se dă pe nota la **română**, nu pe `examen_bpb` (limita lui e 0,4693).

## Blocaje / nevoie de Adrian
- **Nou: nota modelului din 1.6 contează ca probă K1, deși raportul final s-a pierdut?** Recomandat da (oprire la buget, fără eroare, model recitit la octet); de răspuns înainte să se vadă nota (lista E o poate afla chiar în dimineața de 17 dec). Pragul rămâne 1,3503.
- **Accesul centrului la `CYBERDATE`** (îl cere centrul dimineața): fără el modelul din 1.6 nu ajunge în Windows și S200 nu se poate face.
- **Prag K1 de noapte și la 608 min?** Perechile din Windows există acum (S196 1,2214, S201 1,2241). Cu regula celorlalte praguri (S196 + 0,0062): română ≤ **1,2276**. Recomandat da; până la „da” nu e prag.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
