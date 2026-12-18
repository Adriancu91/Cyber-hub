# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-18 02:25 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **1.7 TRECE la română (prima parte din verdictul 1.8):** nota din OS **1,2666 ≤ 1,2818**, marja 0,0152; recalculată din raport (357.364,533 biți / 282.155 octeți). Antrenarea: validă, 66.480 de pași. Windows, la același timp: 1,2739–1,2765 pe patru semințe. Lipsesc celelalte patru note și confirmarea din Windows (S204).
- **S203 rulează** din 00:29:58 (cu bucăți la 304 min, sămânța 1166): 02:15 — minutul 105 din 304, pasul 55.249, 60 °C, 3.360 MB; sfârșit ~05:34, apoi examenele. Placa e a lui Kronos până atunci.
- **S202 gata:** cu bucăți la 76 min, sămânța 1164 → română 1,4112, câștig +0,0219 → „confirmat: faza pe bucăți ajută la 76 min”.
- **1.6 = probă K1 trecută** (Adrian, `DECIZII.md` 17 dec 09:49): română 1,3311 ≤ 1,3503.
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163); 1,4331 / 1,3409 / 1,2749 / 1,2241 (sămânța 1164).
- Testele: 1744 trec, 1 sărit (17 dec).

## Urmează
- **S205 — rezerva de zi, 18 dec** (`aprobat`): cu bucăți la 152 min, sămânța 1167, ~2 h 40, de la 07:15 dacă nu e nicio probă OS, ultima pornire 15:45. A cincea sămânță pentru pragul de 2 h cu bucăți (1,3288), de folos la 1.9.
- **S200 (1.6), S204 (1.7), S199 (dovada 1.5)** — notările din Windows, pe procesor, când fișierele sunt aduse. Cu S204 se încheie 1.8.
- **3.7** (executantul fără Windows): 1.7 e trecut, mai așteaptă 3.1. Noaptea 18→19: o scriu la 17:15.

## Ce oferă proiectul celorlalți
- **Pachetul de noapte S195** (pe stick, copiat de centru; folosit de 1.7) și **pachetul de 2 h** `S181_R0_t152_s1163_start`. Liste și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos, `integrare/kronos/PACHET_OS.md` aici.
- **Pragurile K1 (nota la română), fără bucăți:** 152 min ≤ **1,3503**, 304 min ≤ **1,2818**, 608 min ≤ **1,2276**. Cu bucăți (pentru 1.9): 152 min ≤ 1,3288, 304 min ≤ 1,2601.
- **Cât aduce faza pe bucăți la română:** +0,019–0,022 la 76, 152, 304 și 608 min.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul, azi:** dacă vrei o probă OS dimineața, scrie rezervarea în `placa/COADA.md` până la trecerea mea de 05:15 (executantul nu are hub-ul pe disc; i-o trec eu în coadă). Altfel S205 pornește de la 07:15.
- **Centrul, pentru S200 și S204:** prin stick, în `C:\Kronos\cyber-test\kgr-din-os\`, cu un rând în `placa/COADA.md`: `model_513_pas_32990.kgr` (SHA-256 `62431d54…df891`) și `model_513_pas_66480.kgr` (SHA-256 `682b7523…128f2`), fiecare de 392.352.768 octeți.
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (la `examen_bpb` trebuie `1f794ede…95deb`).

## Blocaje / nevoie de Adrian
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
