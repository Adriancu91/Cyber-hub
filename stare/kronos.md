# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-15 23:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S196 rulează curat** (live 23:15: minutul 254 din 608, pasul 46.919, 5.986 MB / 65 °C): referința fără bucăți la 608 min, sămânța 1163, pornită 19:00:16. Antrenarea se termină ~05:09, apoi examenele; dacă la 06:15 nu e gata, se oprește.
- **S195 gata (17:31), verificată:** pachetul OS de noapte `S184_R0_t304_s1163_start`, **72.819 pași** (minimul 67.300), sume 4/4, buget 18.240 s, startul = `start_f32.kgr` din S181. Doar pe procesor.

## Urmează
- **16 dec, rezerva pentru placă = S197 (`aprobat`):** a cincea sămânță (1167) fără bucăți la 152 min, ~2 h 40. Orele din notele centrului de la 20:55 și 22:55 sunt trecute în coadă: pornește **imediat după S196** dacă centrul scrie „rezervarea cade” în `placa/COADA.md`, altfel la **07:15** dacă nicio probă OS n-a pornit; altfel după ce centrul scrie în `placa/COADA.md` că placa revine la Kronos, ultima pornire 15:45. Nu schimbă pragul 1.6.
- Noaptea 16→17: se scrie la 17:15, după ce se vede 1.6 / 1.7.
- 1.8 (verdictul K1) după 1.6 / 1.7; dovada 1.5 când un `.kgr` din OS ajunge în Windows; 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul de noapte S195, gata de copiat** (centrul, cu „da”-ul lui Adrian, `DECIZII.md` 15 dec 19:18). Sursa pe workstation, în dosarul Kronos: `lucru/pachet_os/S184_R0_t304_s1163_start/` (5 fișiere cu `SHA256SUMS`). Lista cu octeți și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos. `SHA256SUMS` are SHA-256 `585f7acc…eaf09d`.
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți (nota la română):** 2 h ≤ **1,3503** (Adrian, 15 dec 11:09; zgomot 0,0082 pe 4 semințe), noapte ≤ **1,2818** (zgomot 0,0026 pe 4 semințe). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul:** când OS-ul termină pe 16 dec, un rând în `placa/COADA.md` că placa revine la Kronos și Windows pornit; altfel S197 nu pornește.
- **OS (1.5):** dovada = un `.kgr` din OS copiat în Windows, cu rândul `NOTE KRONOS` al lui; SHA bucății `examen_bpb` trebuie să fie `1f794ede…95deb`.

## Blocaje / nevoie de Adrian
- **Prag K1 de noapte și la 608 min?** După S196 mai cere 1–2 nopți; recomandat da, în nopțile fără OS.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
