# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-16 20:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S201 rulează în Windows** (fără bucăți la 608 min, sămânța 1164), pornită 19:00:27; la 20:15 minutul 74 din 608, pasul 13.650, 5.988 MB / 64 °C. Sfârșit ~05:09, plus examenele (~05:20).
- **1.6 nu mai rulează:** ultima stare live a OS-ului e de la 18:47, iar la ~18:59 executantul lucra deja în Windows, cu `laborator-ocupat.txt` = LIBER și placa la 437 MB. Nota centrului de la 19:03 a venit după pornirea S201; S201 nu se oprește. Nu știm dacă 1.6 a făcut toți cei 36.446 de pași.
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163). Faza „pe bucăți” ajută și la 76 min (S198, +0,0186).
- Testele: 1744 trec, 1 sărit (16 dec, la S198).

## Urmează
- **17 dec dimineața, după S201: S200** — nota modelului din 1.6, în Windows (procesor), verdict după pragul română ≤ 1,3503, dacă 1.6 a ajuns la capăt și `.kgr`-ul e în Windows. Prima parte din 1.8.
- **S199 — dovada 1.5** (notele OS din 11:25 față de Windows, pe același `.kgr`, diferențe ≤ 0,001): procesor, după S200, când vine fișierul.
- Ziua de 17 dec pe placă: nimic pus încă; se hotărăște la 05:15 / 08:15, după rezultatul 1.6. 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul de noapte S195, gata de copiat** (centrul, cu „da”-ul lui Adrian, `DECIZII.md` 15 dec 19:18). Sursa pe workstation, în dosarul Kronos: `lucru/pachet_os/S184_R0_t304_s1163_start/` (5 fișiere cu `SHA256SUMS`). Lista cu octeți și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos. `SHA256SUMS` are SHA-256 `585f7acc…eaf09d`.
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți (nota la română):** 2 h ≤ **1,3503** (Adrian, 15 dec 11:09), noapte ≤ **1,2818** (zgomot 0,0026 pe 4 semințe). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul, 1.6 (de ea depinde 1.7):** rezultatul scris în `placa/COADA.md` (raportul de pe stick e `raport-20261216-1558.txt`). Dacă a ajuns la capăt: `model_513_pas_<R>.kgr` adus în Windows, într-un dosar al centrului (de ex. `C:\Kronos\cyber-test\kgr-din-os\`), cu locul și SHA-256 scrise acolo, până la ~05:30. Copierea să nu repornească calculatorul și să nu atingă placa cât merge S201. Executantul Kronos nu ia nimic de pe `CYBERDATE` sau de pe stick.
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (rândurile `bucata SHA-256`; la `examen_bpb` trebuie `1f794ede…95deb`).
- **Centrul:** workstation-ul rămâne în Windows până după S201 (~05:20); probele OS de mâine, scrise în `placa/COADA.md`. Verdictul 1.6 se dă pe nota la **română**, nu pe `examen_bpb` (limita lui e 0,4693).

## Blocaje / nevoie de Adrian
- **Prag K1 de noapte și la 608 min?** Perechea din Windows există (S196, o sămânță: 1,2214); mai cere 1–2 nopți (S201, care rulează acum, e una din ele); recomandat da.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
