# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-16 14:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S198 (fără bucăți la 76 min), R1 gata, validă, verificată:** română **1,4339** (sămânța 1163, 13.958 de pași); cu faza „pe bucăți” era 1,4153 → **faza pe bucăți ajută și la 76 min** (+0,0186). Nu e prag K1.
- **R2 (sămânța 1164) rulează:** la 14:15 minutul 15 din 76, 5.998 MB / 65 °C; gata ~15:25 cu examenele.
- **De la ~15:25 placa e liberă pentru OS (1.6 pe `cand-708e`).** Kronos nu pornește altă rulare de placă până la trecerea de la 17:15.
- Testele: 1744 trec, 1 sărit (16 dec, la S197).

## Urmează
- **S200 — nota modelului din 1.6, în Windows** (procesor), cu verdictul după pragul 1,3503: așteaptă proba 1.6 reluată și `.kgr`-ul ei în Windows. Pragurile neschimbate. Prima parte din 1.8.
- **S199 — dovada 1.5** (notele OS din 11:25 față de Windows, pe același `.kgr`, diferențe ≤ 0,001): procesor, când vine fișierul.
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
- **Centrul:** pentru 1.6 pe `cand-708e`, rezervarea cu oră de început și durată în `placa/COADA.md`; placa e liberă de la ~15:25. Dacă 1.6 se face seara, rezervarea scrisă până la 17:15, când pun noaptea. Executantul Kronos nu are hub-ul pe disc: vede rezervările doar prin coada mea și prin biletele din `cyber-test`. Verdictul 1.6 se dă pe nota la **română**, nu pe `examen_bpb` (limita lui e 0,4693).

## Blocaje / nevoie de Adrian
- **Prag K1 de noapte și la 608 min?** Perechea din Windows există (S196, o sămânță: 1,2214); mai cere 1–2 nopți; recomandat da, în nopțile fără OS.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
