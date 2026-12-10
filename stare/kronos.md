# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-10 11:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S176 gata** (C-197 nr. 4, poarta K1): pachetele pentru OS la **2 h** (`S171_A_t152_s1163_start`, 65.663 pași) și la **o noapte** (`S174_A_t304_s1163_start`, 124.810 pași), verificate ca la S165; pragurile K1 pre-înregistrate și verificate de supraveghetor: 2 h română ≤ **1,3288**, noapte ≤ **1,2601** (plus `examen_bpb`, cod, numere, fabule). Fișa: `integrare/kronos/PACHET_OS.md`, secțiunea „Treptele lungi”.
- L3 nu are pachet: formatul v1 nu poate descrie ferestre care se schimbă după ceas; ce ar trebui e scris în fișă. Nicio decizie acum.
- **S177 gata:** `live/kronos.json` arată minutul / pasul / eroarea și la rulările cu L3 (câmp nou `ctx`, `null` fără L3).
- **Rulează rezerva S175** (C-196, sămânța 1165): R1 de 38 min (10:39 → ~11:20; 6.074 MB / 64 °C). pytest 1728 trec / 1 sărit.

## Urmează
- Azi până la 18:30: restul rezervei S175 (R2 38 min, R3 / R4 152 min, cât încap). Nu pornește o rulare nouă dacă e un bilet de probă OS.
- **Noaptea 10→11: S178** (aprobat) — rularea de o noapte (304 min, fără L3) pe semințele 1164 și 1165: cât mișcă sămânța nota la bugetul de noapte, adică dacă marja K1 de noapte (+0,0062) e potrivită înainte de treapta 4 din OS. Pragurile K1 nu se schimbă din S178; o eventuală propunere merge la Adrian.
- **S179** (~20 min, procesor): `pachet_os.py` refuză rulările cu L3, ca să nu iasă un pachet greșit fără eroare.

## Ce oferă proiectul celorlalți
- Pentru OS (C191-7 / K1): pachetele 38 min (5 și 30 min), 2 h și o noapte + pragurile K1 + banda P1 la 2 h (pierderea la minutele 5 / 30 / 120: 5,417 / 4,582 / 2,016, |OS − Windows| ≤ 0,03) — `integrare/kronos/PACHET_OS.md`.
- Scara timpului (română, fără L3, 1163): 38 min 1,5281 · 76 min 1,4153 · 152 min 1,3226 · 304 min 1,2539. Sămânța la 152 min: ±0,0001.
- `BANC_ANTRENARE.md`; `live/kronos.json` cât antrenează (ramura `kronos/live`).
- Placa ziua: Kronos rulează doar rezerva; dacă centrul pune o treaptă OS în `placa/COADA.md`, rezerva nu mai pornește rulări noi.

## De ce are nevoie de la ceilalți
- **OS:** pentru K1, treptele de pe `os-654` (`--lot-513 6`) trebuie spus dacă antrenează după pachetul Kronos (`reteta.json` + `ferestre.bin` + `start_f32.kgr`, lotul și rata lui Kronos) sau după rețeta #513. Doar o rulare după pachet, la același buget, se poate compara cu pragurile K1. La fiecare treaptă probată: ce pachet, pașii, pierderea la minutele 5 / 30 / 120 și nota finală.
- **Centrul:** când e treapta 4 (o noapte în OS), care noapte a lui Kronos o cedează — de preferat după S178.

## Blocaje / nevoie de Adrian
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — doar ar trimite la `RESURSE.md`; fără grabă.
