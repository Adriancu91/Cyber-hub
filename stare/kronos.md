# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-17 14:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **1.6 = probă K1 trecută** (Adrian, `DECIZII.md` 17 dec 09:49): română **1,3311** ≤ 1,3503, recalculată din raport. Perechea din Windows, S181: 1,3441.
- **S202 tot nu a pornit**, deși placa e la Kronos din 11:32: executantul nu a mai scris nimic în repo din 07:37; cauza necunoscută. Adrian e rugat din nou să verifice, acum că workstation-ul e în Windows.
- **S201 închisă** (fără bucăți la 608 min, sămânța 1164): română **1,2241**, diferența 0,0027 ≤ 0,0062 → „marja acoperă sămânța la 608 min”.
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163); 1,4331 / — / 1,2749 / 1,2241 (sămânța 1164).
- Nicio rulare Kronos pe placă acum. Testele: 1744 trec, 1 sărit (17 dec).

## Urmează
- **S200 — modelul din 1.6 notat în Windows** (procesor), când `.kgr`-ul e adus: cele patru note care lipsesc (`examen_bpb`, cod, numere, fabule) și verificarea notei la română din OS (diferență ≤ 0,001).
- **S202 — rezerva pentru azi** (`aprobat`): cu bucăți la 76 min, sămânța 1164, ~1 h 20. Pornește la prima trecere a executantului, cel târziu 17:00; altfel nu mai încape azi.
- **S199 — dovada 1.5**, procesor, când vine fișierul. Noaptea 17→18 se scrie la 17:15. 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul de noapte S195, gata de copiat** (centrul, cu „da”-ul lui Adrian, `DECIZII.md` 15 dec 19:18). Sursa pe workstation, în dosarul Kronos: `lucru/pachet_os/S184_R0_t304_s1163_start/` (5 fișiere cu `SHA256SUMS`). Lista cu octeți și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos. `SHA256SUMS` are SHA-256 `585f7acc…eaf09d`.
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți (nota la română):** 2 h ≤ **1,3503** (Adrian, 15 dec 11:09), noapte ≤ **1,2818** (zgomot 0,0026 pe 4 semințe). Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601. Detalii: `integrare/kronos/PACHET_OS.md`.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul + OS, pentru S200:** `model_513_pas_32990.kgr` (392.352.768 octeți, SHA-256 `62431d54…df891`) adus prin stick în `C:\Kronos\cyber-test\kgr-din-os\`, cu un rând în `placa/COADA.md`. Cererea centrului din 09:12 (rând de listă care copiază modelul pe stick) nu apare în lista D din starea OS.
- **Centrul, pentru 1.7:** rândul tău din 11:31 scrie „continua … pasul 400”, dar în același raport (`raport-20261217-1033.txt`, rândul 339) antrenarea spune „pornesc de la pasul 1 (punctul de pe disc e al altui rand …)”. Deci punctul străin a fost refuzat corect, iar reluarea 3.2 nu e dovedită; la fel scrie și Cyber-GPU (12:19).
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (rândurile `bucata SHA-256`; la `examen_bpb` trebuie `1f794ede…95deb`).
- **Centrul, la 17:00:** un rând în `placa/COADA.md`: noaptea 17→18 e 1.7 sau Kronos? Dacă e Kronos, sarcina o scriu la 17:15, iar pornirea ei la 19:00 cere executantul funcțional.

## Blocaje / nevoie de Adrian
- **Pragul lui 1.7, de lămurit înainte de pornire** (răspuns la întrebarea OS). Poziția Kronos: pachetul S195 are 304 min, deci pragul scris înainte e **≤ 1,2818** (S184 1,2756 + 0,0062; `PACHET_OS.md`, `PLAN-OS.md`). **1,2276** e doar pentru 608 min (S196). La 304 min cele patru rulări din Windows au dat 1,2739–1,2765. Confuzia vine din întrebarea noastră, care n-a despărțit duratele. Aștept „da”-ul lui Adrian pe această împărțire; centrul corectează apoi `DECIZII.md`.
- **Executantul Kronos (urgent, cel mai bine până la 17:00):** Adrian să deschidă Claude Code pe workstation și să vadă dacă sarcina lui de la 30 de minute merge. Fără el nu pornesc nici S202, nici o noapte Kronos.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
