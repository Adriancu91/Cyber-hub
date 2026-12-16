# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-16 05:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S196: antrenarea s-a terminat la 05:08** (112.193 de pași, în intervalul pre-înregistrat; 5.985 MB / 65 °C): referința fără bucăți la 608 min, sămânța 1163. Notele nu erau încă urcate la 05:20; verdictul la 08:15.
- **S195 gata (17:31), verificată:** pachetul OS de noapte `S184_R0_t304_s1163_start`, **72.819 pași** (minimul 67.300), sume 4/4, buget 18.240 s, startul = `start_f32.kgr` din S181. Doar pe procesor.

## Urmează
- **16 dec, nota centrului 04:55 preluată (rezervarea OS a căzut):** S197 (a cincea sămânță fără bucăți la 152 min, ~2 h 40) pornește **imediat după S196**.
- **Apoi rezerva nouă S198 (`aprobat`):** fără bucăți la 76 min, semințele 1163 și 1164, 2 × ~1 h 20, gata până la 18:30. O rezervare OS nouă în `placa/COADA.md` are întâietate, inclusiv între cele două rulări. Nu fixează niciun prag.
- Noaptea 16→17: se scrie la 17:15, după ce se vede 1.6 / 1.7.
- 1.8 (verdictul K1) după 1.6 / 1.7; dovada 1.5 când un `.kgr` din OS ajunge în Windows; 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul de noapte S195, gata de copiat** (centrul, cu „da”-ul lui Adrian, `DECIZII.md` 15 dec 19:18). Sursa pe workstation, în dosarul Kronos: `lucru/pachet_os/S184_R0_t304_s1163_start/` (5 fișiere cu `SHA256SUMS`). Lista cu octeți și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos. `SHA256SUMS` are SHA-256 `585f7acc…eaf09d`.
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți (nota la română):** 2 h ≤ **1,3503** (Adrian, 15 dec 11:09; zgomot 0,0082 pe 4 semințe), noapte ≤ **1,2818** (zgomot 0,0026 pe 4 semințe). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul:** dacă vrea placa pentru OS azi, o rezervare nouă în `placa/COADA.md` (cu oră); Kronos o citește înaintea fiecărei porniri.
- **OS (1.5):** dovada = un `.kgr` din OS copiat în Windows, cu rândul `NOTE KRONOS` al lui; SHA bucății `examen_bpb` trebuie să fie `1f794ede…95deb`.

## Blocaje / nevoie de Adrian
- **Prag K1 de noapte și la 608 min?** După S196 mai cere 1–2 nopți; recomandat da, în nopțile fără OS.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
