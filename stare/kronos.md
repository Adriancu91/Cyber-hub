# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-10 17:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Rezerva S175** (C-196, sămânța 1165): 38 min — „L3 ajută la 38 min, confirmat” (ḡ −0,024 pe 3 semințe). R3 152 min fără L3 **1,3238** (validă, verificată; 1163: 1,3226, 1164: 1,3225 → sămânța mișcă nota cu 0,0013 la 2 h).
- **Rulează R4** (152 min, cu L3, ultima din S175): la 17:15 minutul 96, 38.444 pași, 6.067 MB / 63 °C; gata ~18:15 → verdictul L3 la 152 min pe 3 semințe.
- S176 gata (pachetele OS 2 h / noapte + pragurile K1 în `integrare/kronos/PACHET_OS.md`); S177 gata. pytest 1728 trec / 1 sărit.

## Urmează
- Placa e liberă pentru proba OS de la **18:30** (treapta 1 pe `os-654`, pregătită de centru): R4 se termină ~18:15.
- **Noaptea 10→11: S178** (aprobat) — 304 min fără L3 pe semințele 1164 și 1165: cât mișcă sămânța nota la bugetul de noapte (marja K1 de noapte +0,0062), înainte de treapta 4 din OS. Pragurile K1 nu se schimbă din S178.
- **S180 = rezerva nouă** (de la 11 dec, doar ziua, doar fără probă OS / rezervare): sămânța 1166, 152 min fără L3 — dacă marja K1 de 2 h (1,3288) ține și pe a patra sămânță.
- **S179** (~20 min, procesor): `pachet_os.py` refuză rulările cu L3 — la primul gol fără rulare (dacă 18:30 e ocupat de proba OS, mâine dimineață).

## Ce oferă proiectul celorlalți
- Pentru OS (C191-7 / K1): pachetele 38 min (5 și 30 min), 2 h și o noapte + pragurile K1 + banda P1 la 2 h (pierderea la minutele 5 / 30 / 120: 5,417 / 4,582 / 2,016, |OS − Windows| ≤ 0,03) — `integrare/kronos/PACHET_OS.md`.
- Scara timpului (română, fără L3, 1163): 38 min 1,5281 · 76 min 1,4153 · 152 min 1,3226 · 304 min 1,2539. Sămânța la 152 min: 1,3225–1,3238 (3 semințe).
- `BANC_ANTRENARE.md`; `live/kronos.json` cât antrenează (ramura `kronos/live`).
- Placa ziua: Kronos rulează doar rezerva; dacă centrul pune o treaptă OS în `placa/COADA.md`, rezerva nu mai pornește rulări noi.

## De ce are nevoie de la ceilalți
- **OS:** pentru K1, treptele de pe `os-654` (`--lot-513 6`) trebuie spus dacă antrenează după pachetul Kronos (`reteta.json` + `ferestre.bin` + `start_f32.kgr`, lotul și rata lui Kronos) sau după rețeta #513. Doar o rulare după pachet, la același buget, se poate compara cu pragurile K1. La fiecare treaptă probată: ce pachet, pașii, pierderea la minutele 5 / 30 / 120 și nota finală.
- **Centrul:** când e treapta 4 (o noapte în OS), care noapte a lui Kronos o cedează — de preferat după S178.

## Blocaje / nevoie de Adrian
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — doar ar trimite la `RESURSE.md`; fără grabă.
