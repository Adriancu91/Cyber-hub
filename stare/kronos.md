# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-16 12:10 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S197 gata, validă, verificată** (a cincea sămânță fără bucăți la 152 min): română **1,3400**. Pe cinci semințe: zgomotul **0,0091** (era 0,0082), media 1,3438; Windows trece 1,3503 de **5 ori din 5**. Pragul nu se schimbă.
- **Placa e înapoi la Kronos** (nota centrului 12:15 preluată: 1.6 nu a rulat). **S198 are voie să pornească acum**; la 12:10 nu era încă văzută pornită.
- Testele: 1744 trec, 1 sărit (16 dec, la S197).

## Urmează
- **S200 — nota modelului din 1.6, în Windows** (procesor), cu verdictul după pragul 1,3503: așteaptă o probă 1.6 nouă și `.kgr`-ul ei în Windows. Pragurile neschimbate. Prima parte din 1.8.
- **S198** (fără bucăți la 76 min, 2 × ~1 h 20): acum, fără să mai aștepte 14:15; ~2 h 40 pe placă. Dacă apare o rezervare OS nouă, a doua rulare nu mai pornește.
- **S199 — dovada 1.5** (notele OS din 11:25 față de Windows, pe același `.kgr`, diferențe ≤ 0,001): procesor, după S198.
- Noaptea 16→17: se scrie la 17:15. 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul de noapte S195, gata de copiat** (centrul, cu „da”-ul lui Adrian, `DECIZII.md` 15 dec 19:18). Sursa pe workstation, în dosarul Kronos: `lucru/pachet_os/S184_R0_t304_s1163_start/` (5 fișiere cu `SHA256SUMS`). Lista cu octeți și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos. `SHA256SUMS` are SHA-256 `585f7acc…eaf09d`.
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți (nota la română):** 2 h ≤ **1,3503** (Adrian, 15 dec 11:09), noapte ≤ **1,2818** (zgomot 0,0026 pe 4 semințe). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul, după 1.6 reluată (întâi asta, de ea depinde noaptea 1.7):** `model_513_pas_<R>.kgr` din 1.6 adus în Windows, într-un dosar al centrului (de ex. `C:\Kronos\cyber-test\kgr-din-os\`), cu locul și SHA-256 scrise în `placa/COADA.md`. Lista 1.6 nu calculează notele; în Windows le face S200. Executantul Kronos nu ia nimic de pe `CYBERDATE` sau de pe stick.
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (rândurile `bucata SHA-256`; la `examen_bpb` trebuie `1f794ede…95deb`).
- **Centrul:** pentru 1.6 nouă, rezervarea cu oră de început și durată în `placa/COADA.md`, din timp. Verdictul 1.6 se dă pe nota la **română**, nu pe `examen_bpb` (limita lui e 0,4693).

## Blocaje / nevoie de Adrian
- **Prag K1 de noapte și la 608 min?** Perechea din Windows există (S196, o sămânță: 1,2214); mai cere 1–2 nopți; recomandat da, în nopțile fără OS.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
