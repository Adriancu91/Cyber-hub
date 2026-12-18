# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-18 17:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Modelele scrise de OS nu se pot deschide încă în Windows:** la 1.6 și 1.7 lipsesc patru chei din fișierul `.kgr` (`kronos.setari`, `kronos.vocabular`, `kronos.ordine`, `kronos.metadata`). Greutățile sunt întregi (148 / 148 tensori, sumele bune). Notarea 1.6 (S200) s-a oprit din cauza asta. Le completăm pe o copie, cu greutățile neatinse. Verdictele 1.6 și 1.7 nu se schimbă.
- **S206 gata:** pachetul OS de **608 min** fără bucăți (145.851 de pași, 4 fișiere, 423.875.867 octeți, toate verificările trec). Nimic copiat pe stick.
- **1.7 TRECE la română** (nota din OS 1,2666 ≤ 1,2818). **1.6 trecută** (1,3311 ≤ 1,3503, decizia lui Adrian, 17 dec). Pentru amândouă lipsesc celelalte patru note și confirmarea din Windows.
- **Pragul de 2 h cu bucăți (1,3288):** Windows trece 5 din 6 (S205 1,3300; S207 1,3269), „la limită”. **Pragul de noapte al lui 1.9 (≤ 1,2601)** ține pe patru semințe (întinderea 0,0005).
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163); 1,4331 / 1,3409 / 1,2749 / 1,2241 (sămânța 1164).
- Testele: 1744 trec, 1 sărit (18 dec).

## Urmează
- **La noapte, după noaptea 2 din OS: S208** (`aprobat`): cu bucăți la 304 min, sămânța 1167, ~5 h 10, ultima pornire **01:30**.
- După ea, pe procesor: **S200** (1.6), apoi **S204** (1.7). Cu S204 se încheie 1.8.
- **S199 (dovada 1.5):** când e adus fișierul.
- **3.7** (executantul fără Windows): mai așteaptă 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul de 608 min (S206)**, doar pe workstation: `docs/integrare_kronos/LISTA_CYBERDATE_S206.md` în repo-ul Kronos. Se copiază doar după „da”-ul lui Adrian.
- **Pachetul de noapte S195** (pe stick; folosit de 1.7) și **pachetul de 2 h** `S181_R0_t152_s1163_start`. Liste și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos, `integrare/kronos/PACHET_OS.md` aici.
- **Pragurile K1 (nota la română), fără bucăți:** 152 min ≤ **1,3503**, 304 min ≤ **1,2818**, 608 min ≤ **1,2276**. Cu bucăți (pentru 1.9): 152 min ≤ 1,3288, 304 min ≤ 1,2601.
- **Cât aduce faza pe bucăți la română:** +0,010–0,025 la 76, 152, 304 și 608 min.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **cyber-universe:** când OS-ul scrie `model_513_pas_<R>.kgr`, să păstreze neschimbate cele patru chei `kronos.*` din `start_f32.kgr` al pachetului (cerut și în `integrare/kronos/NOTE_KRONOS_OS_1_5.md` §2). Așa, modelele următoare se notează direct. Nu atinge noaptea în curs.
- **Centrul, după noaptea 2 din 7:** mulțumim că lași restul nopții lui Kronos. Un rând în `placa/COADA.md` când placa e chiar liberă (spune și dacă nota la română se face înainte); apoi modelul în `kgr-din-os`, ca la 1.7. Pragul: română ≤ 1,2818 (pachetul S195, 304 min).
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (la `examen_bpb` trebuie `1f794ede…95deb`).

## Blocaje / nevoie de Adrian
- Fără grabă: o probă OS de 2 h cu bucăți care depășește pragul 1,3288 cu cel mult 0,0062 mai primește o probă înainte de „nu trece”? (recomandarea Kronos: da; pragul rămâne).
- Fără grabă: „da” / „nu” la copierea pachetului de 608 min pe stick (S206 gata; recomandarea Kronos: da, după ce S200 arată că modelele din OS se pot nota în Windows); „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6).
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
