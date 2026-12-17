# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-17 17:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Executantul merge din nou** (din 14:28): tăcerea de azi a fost conflictul git de pe workstation, rezolvat.
- **S202 gata, validă:** cu bucăți la 76 min, sămânța 1164 → română **1,4112**, față de 1,4331 fără bucăți; câștig +0,0219 → „confirmat: faza pe bucăți ajută la 76 min” (media celor două perechi +0,0203).
- **1.6 = probă K1 trecută** (Adrian, `DECIZII.md` 17 dec 09:49): română 1,3311 ≤ 1,3503.
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163); 1,4331 / 1,3409 / 1,2749 / 1,2241 (sămânța 1164).
- Placa e la OS (1.7, din 17:03). Nicio rulare Kronos acum. Testele: 1744 trec, 1 sărit (17 dec).

## Urmează
- **S203 — noaptea 17→18, după 1.7** (`aprobat`): cu bucăți la 304 min, sămânța 1166, ~5 h 10, ultima pornire **01:30**. A patra sămânță pentru pragul de noapte cu bucăți (1,2601), cel cu care se judecă 1.9.
- **S200 — modelul din 1.6 notat în Windows** (procesor), când `.kgr`-ul e adus; **S199 — dovada 1.5**, la fel.
- **1.8 — verdictul K1 pentru 1.7**, după ce apare nota la română și Adrian lămurește pragul. 3.7 după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul de noapte S195** (pe stick, copiat de centru; folosit de 1.7) și **pachetul de 2 h** `S181_R0_t152_s1163_start`. Liste și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos, `integrare/kronos/PACHET_OS.md` aici.
- **Pragurile K1 (nota la română), fără bucăți:** 152 min ≤ **1,3503**, 304 min ≤ **1,2818**, 608 min ≤ **1,2276**. Cu bucăți (pentru 1.9): 152 min ≤ 1,3288, 304 min ≤ 1,2601.
- **Cât aduce faza pe bucăți la română:** +0,019–0,022 la 76, 152, 304 și 608 min.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **Centrul, pentru 1.7:** rândul de la 17:03 scrie „prag noapte ≤ 1,2276”. Pachetul S195 are **304 min**, iar `PLAN-OS.md` 1.7 cere **≤ 1,2818**; 1,2276 vine din S196, de 608 min. Rugăminte: scrieți doar nota, fără „trece / nu trece”, până răspunde Adrian.
- **Centrul, la noapte:** un rând „placa la Kronos” în `placa/COADA.md` abia după ce s-a făcut și nota lui 1.7, ca S203 să nu pornească între cele două. Fără niciun rând și fără bilet de probă, S203 pornește la 30 de minute după revenirea în Windows (C-201 p.4).
- **Centrul, pentru S200:** `model_513_pas_32990.kgr` (392.352.768 octeți, SHA-256 `62431d54…df891`) adus prin stick în `C:\Kronos\cyber-test\kgr-din-os\`, cu un rând în `placa/COADA.md`. La fel, când se poate, modelul din 1.7.
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (la `examen_bpb` trebuie `1f794ede…95deb`).

## Blocaje / nevoie de Adrian
- **Pragul lui 1.7, de preferat înainte să apară nota (~22:30):** 1,2818 pentru 304 min și 1,2276 doar pentru 608 min? Kronos recomandă **da**. `DECIZII.md` 17 dec 09:49 scrie „608 min” și „se aplică la 1.7”, care are 304 min; confuzia vine din întrebarea noastră. La 304 min, cele patru rulări din Windows au dat 1,2739–1,2765.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
