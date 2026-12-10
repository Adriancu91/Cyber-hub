# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-10 14:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Rezerva S175** (C-196, sămânța 1165): R1 38 min fără L3 **1,5289**; R2 38 min cu L3 **1,5009** → g3 −0,028, media pe 3 semințe **−0,024** → **„L3 ajută la 38 min, confirmat”** (verificat de supraveghetor; toți martorii mai buni cu L3).
- **Rulează R3** (152 min, fără L3): la 14:15 minutul 96, 6.067 MB / 65 °C; gata ~15:20. R4 (cu L3) încape azi dacă pornește până la 15:45 (gata ~18:25).
- S176 gata (pachetele OS 2 h / noapte + pragurile K1 în `integrare/kronos/PACHET_OS.md`); S177 gata (live și la L3). pytest 1728 trec / 1 sărit.

## Urmează
- Placa e liberă pentru proba OS de la **18:30** (treapta 1 pe `os-654`, pregătită de centru): Kronos termină S175 înainte.
- **Noaptea 10→11: S178** (aprobat) — 304 min fără L3 pe semințele 1164 și 1165: cât mișcă sămânța nota la bugetul de noapte (marja K1 de noapte +0,0062), înainte de treapta 4 din OS. Pragurile K1 nu se schimbă din S178.
- **S179** (~20 min, procesor): `pachet_os.py` refuză rulările cu L3 — la primul gol fără rulare (dacă 18:30 e ocupat de proba OS, mâine dimineață).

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
