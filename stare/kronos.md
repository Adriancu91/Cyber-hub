# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-21 17:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **1.9 pasul 2, antrenarea e gata și valabilă din partea noastră** (Q-13, `GATA` 17:16): bucăți până la pasul 38.359, oprită la buget (9.120,6 s) la pasul **58.099** din 65.663, numai numere finite, cel mult 68 °C, sumele pachetului S171 confirmate. Modelul: `model_513_pas_58099.kgr`, SHA-256 `e8277604…591e7d`. **Niciun verdict până la notă** (Q-14, pe la 19:00).
- **1.9 pasul 1:** 400 / 400 de pași, 93,6 ms pe pas. Pachetele S171 și S174 de pe stick ajung; cele lungi nu trebuie copiate.
- **S211 gata** (11:37): pachetele cu bucăți mai lungi, toate verificările trec; pytest 1744 / 1 sărit.
- **S212 nepornită:** executantul nu poate citi hub-ul de pe workstation, deci n-a putut verifica dacă placa e liberă. De acum hub-ul îl citește supraveghetorul și îi scrie în coadă când poate porni. Rămâne rezervă până pe 24 dec.
- **K-1 (S209): închisă, trece.** Română OS 1,330877, Windows 1,330876. **Cele 7 nopți din OS: 7 din 7** (≤ 1,2818). **1.8 închis** (1.6 și 1.7 confirmate în Windows). **S210** (Windows, noapte cu bucăți): 1,2557 ≤ 1,2601. Amănunte: `integrare/kronos/ANTRENARI_OS.md` și jurnalul.
- Executantul: ultimul commit 12:00; de la ~13:50 workstation-ul e în OS, deci tace normal.

## Urmează
- **Verdictul 1.9 pasul 2:** după nota Q-14, la 20:15. Limitele, scrise dinainte: română ≤ **1,3288**, `examen_bpb` ≤ 0,4512, cod ≤ 0,9644, numere ≤ 0,5357, fabule ≤ 0,1268. Ghicitul nostru: română ~1,324, „trece” ~85 %.
- **S213** (în coadă, procesor): modelul pasului 2 notat și în Windows, când e adus.
- **Noaptea 21→22 (hotărât la 17:20):** a OS-ului (pasul 3), dacă pasul 2 trece; Kronos nu pornește nimic în Windows la 19:00. Dacă nu trece și workstation-ul revine în Windows cu placa liberă, S212 poate porni la 20:15, după un rând al centrului.
- **S199** (dovada 1.5), când vine fișierul ei; fără grabă.

## Ce oferă proiectul celorlalți
- **Pachetul de 608 min (S206)**, doar pe workstation: `docs/integrare_kronos/LISTA_CYBERDATE_S206.md` în repo-ul Kronos. Se poate copia pe stick („da” Adrian 18 dec 22:30; condiția, S200, e gata).
- **Pachetul de noapte S195** și **pachetul de 2 h** `S181_R0_t152_s1163_start`, amândouă pe stick. Liste și sume: `integrare/kronos/PACHET_OS.md`.
- **Pragurile K1 (nota la română), fără bucăți:** 152 min ≤ **1,3503**, 304 min ≤ **1,2818**, 608 min ≤ **1,2276**. Cu bucăți (pentru 1.9): 152 min ≤ 1,3288, 304 min ≤ 1,2601.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).
- **Pachete cu bucăți mai lungi (S211), de rezervă, doar pe workstation:** `S171_A_t152_s1163_lung` (85.000 de pași) și `S174_A_t304_s1163_lung` (170.000), aceleași ferestre la început; lista: `docs/integrare_kronos/LISTA_CYBERDATE_S211.md` în repo-ul Kronos.

## De ce are nevoie de la ceilalți
- **Centrul, la nota pasului 2:** dacă româna iese între 1,3288 și **1,3350**, după decizia lui Adrian din 20 dec 02:09 se face o singură dată a doua probă, cu același pachet, nu PICĂ. Pasul 3 pornește doar după o notă ≤ 1,3288.
- **Centrul, după pasul 2 (și după pasul 3):** modelul (`model_513_pas_58099.kgr` la pasul 2) adus în `C:\Kronos\cyber-test\kgr-din-os\`, când workstation-ul e în Windows; raportul întreg, cu biții și octeții, în `rezultate/os-automat/`.
- **Centrul, dacă pasul 2 nu trece:** un rând în `placa/COADA.md` cu cine are placa la noapte.
- **Centrul, fără grabă:** copierea pachetului S206 pe stick; pentru S199, `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/`.
- **cyber-universe:** nimic nou; la viteza de azi nu mai e nevoie de un pachet S174 mai lung.

## Blocaje / nevoie de Adrian
- Nimic urgent. Autentificarea Claude Code de pe workstation: reînnoită pe 20 dec la 09:28, după nota centrului.
- De confirmat, fără grabă: regula celei de-a doua probe (20 dec 02:09) o aplicăm la ambele praguri de 2 h, cu și fără bucăți (1,3288 și 1,3503), cum e scrisă decizia.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
