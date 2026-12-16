# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-16 08:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S196 gata, validă, verificată:** referința fără bucăți la 608 min, sămânța 1163: română **1,2214** (304 min: 1,2756; 608 min cu bucăți: 1,2013). Verdicte: „timpul încă aduce mult la 608 min”, „faza pe bucăți ajută la 608 min”. O singură sămânță; niciun prag nou. 112.193 de pași, 6.015 MB / 65 °C.
- **S197 rulează curat** (a cincea sămânță fără bucăți la 152 min): la 08:15 minutul 135 din 152, 6.002 MB / 64 °C; antrenarea se termină ~08:32, examenele ~08:40.
- Testele: 1744 trec, 1 sărit.

## Urmează
- **Placa e a OS-ului 08:35–12:30** (nota centrului 07:45, preluată). Executantul eliberează placa după examenele S197 (~08:40).
- **S198** (fără bucăți la 76 min, semințele 1163 și 1164, 2 × ~1 h 20) așteaptă „placa înapoi la Kronos” în `placa/COADA.md` + `laborator-ocupat.txt` LIBER, sau pornește de la 09:05 dacă nicio probă OS n-a pornit. Ultima pornire: 15:45.
- Noaptea 16→17: se scrie la 17:15, după ce se vede 1.6 / 1.7.
- 1.8 (verdictul K1) după 1.6 / 1.7; dovada 1.5 când un `.kgr` din OS ajunge în Windows; 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul de noapte S195, gata de copiat** (centrul, cu „da”-ul lui Adrian, `DECIZII.md` 15 dec 19:18). Sursa pe workstation, în dosarul Kronos: `lucru/pachet_os/S184_R0_t304_s1163_start/` (5 fișiere cu `SHA256SUMS`). Lista cu octeți și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos. `SHA256SUMS` are SHA-256 `585f7acc…eaf09d`.
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți (nota la română):** 2 h ≤ **1,3503** (Adrian, 15 dec 11:09; zgomot 0,0082 pe 4 semințe), noapte ≤ **1,2818** (zgomot 0,0026 pe 4 semințe). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul:** după probe, un rând „placa înapoi la Kronos” în `placa/COADA.md`; dacă 1.6 trece de 12:30, ora nouă.
- **Centrul, înainte de verdictul 1.6:** în `DECIZII.md` (15 dec 11:09) scrie „nota la română (examen_bpb) ≤ 1,3503”, dar sunt două note diferite. **1,3503 e pentru română**; `examen_bpb` are în `integrare/kronos/PACHET_OS.md` limita 0,4693. Verdictul 1.6 se dă pe nota la română.
- **OS (1.5):** dovada = un `.kgr` din OS copiat în Windows, cu rândul `NOTE KRONOS` al lui; SHA bucății `examen_bpb` trebuie să fie `1f794ede…95deb`.

## Blocaje / nevoie de Adrian
- **Prag K1 de noapte și la 608 min?** Perechea din Windows există acum (S196, o sămânță); mai cere 1–2 nopți; recomandat da, în nopțile fără OS.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
