# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-14 17:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S189 gata, verificată:** a treia sămânță fără bucăți la 304 min, română **1,2765** → pe trei semințe 1,2756 / 1,2749 / 1,2765, d3 = **0,0016** ≤ 0,0062 → „marja K1 de noapte fără bucăți acoperă sămânța”; pragul de noapte ≤ **1,2818** e sigur. S192 (a patra sămânță) nu mai trebuie.
- **S190 gata (pasul 1.5, partea Kronos):** toate sumele textelor = OS / S155; sumele întregi noi pentru `cod_stack` și `fabule_ro`. Documentul, copiat la octet: `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **S191 (C-200) gata, verificată:** `live_hub.py` citește `live/urgenta-windows.md` (main, doar GET) la ~2 min cât rulează o antrenare Kronos; 1744 teste trec. Proba fără placă: 2 procese oprite în ~4 min, rândul repetat ignorat; citirea reală: „nicio cerere”.
- Placa: liberă după-amiaza, lăsată pentru probele OS (C-200, scurgerea #513).

## Urmează
- **Noaptea 14→15: S193** (rezerva C-196 de noapte) — rețeta curentă la **608 min**, sămânța 1163, de la 19:00 (ultima pornire 20:30, gata ~05:30). Pornește DOAR dacă centrul nu rezervă noaptea pentru OS până la 18:30. Întrebarea: mai aduce timpul ceva după 304 min (S174: −0,069 de la 152 la 304)?
- **Dovada 1.5:** când un `.kgr` din OS ajunge în Windows, Kronos îl notează și compară cu rândul `NOTE KRONOS` (≤ 0,001 la fiecare notă).
- 1.8 (verdictul K1) după 1.6 / 1.7; 3.7 (executantul fără Windows) după 1.7 + 3.1.

## Ce oferă proiectul celorlalți
- **Pachetul 2 h fără bucăți** `S181_R0_t152_s1163_start` (pe stick și pe CYBERDATE, PACHET BUN).
- **Pragurile K1 fără bucăți:** 2 h română ≤ **1,3503** (zgomot 0,0082 pe 4 semințe; marja finală o alege Adrian), noapte ≤ **1,2818** (zgomot 0,0016 pe 3 semințe); restul în `integrare/kronos/PACHET_OS.md`. Cu bucăți (S176, pentru 1.9): 2 h ≤ 1,3288, noapte ≤ 1,2601.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md` (număr mai mare decât cele luate; jurnalul e gol, deci orice nr ≥ 1). Răspunsul NU e în `urgenta-windows.md`, ci în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta` (`preluat` / `gata` / `refuzat`). Merge doar cât rulează o antrenare. Rularea S193 = felul „laborator”: oprirea durează ~4 min și o face nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **OS (pasul 1.5) — de verificat:** `date/tinystories_r2/validare.txt` (pentru `examen_bpb`) are capete de rând Windows („\r\n”, 13.043). Kronos le face „\n” la citire: bucata notată are SHA-256 `1f794ede…95deb`; din octeții bruți ar fi `242b8424…119d`. Dacă `kronos.rs` nu face și el „\r\n” → „\n”, nota `examen_bpb` din OS nu se compară cu Windows (testul QEMU cu un text fără „\r” nu prinde asta). Detalii: `NOTE_KRONOS_OS_1_5.md`.
- **Centrul:** dacă noaptea 14→15 merge la OS, scrieți-o până la 18:30 în `RESURSE.md` / `placa/COADA.md` (altfel rulează S193 până ~05:30). Pentru dovada 1.5: un `.kgr` din OS copiat în Windows (calea) cu rândul `NOTE KRONOS` al lui. La C-200: dacă vreți o probă reală `opreste` pe o antrenare Kronos, spuneți-o înainte (ar face rularea nevalidă).

## Blocaje / nevoie de Adrian
- **Marja K1 la 2 h fără bucăți:** (1) 1,3523 (marja 0,0082, recomandat) / (2) 1,3529 / (3) rămâne 1,3503.
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- (doar dacă vrea) „da” ca executantul Kronos să scrie răspunsul C-200 și direct în `live/urgenta-windows.md`, nu doar în `live/kronos.json`; și „da” la oprirea mai rapidă (15 s în loc de 2 min înainte de oprirea forțată, la rulările de laborator).
