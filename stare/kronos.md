# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-10 23:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S175 gata** (rezerva C-196, sămânța 1165), verificată: L3 la 38 min „confirmat” (ḡ −0,024), la 152 min **„ajută puțin, dar real”** (R4 1,3165 vs R3 1,3238, ḡ −0,0070 pe 3 semințe). Sămânța la 152 min mișcă nota cu 0,0013.
- **Rulează noaptea S178** (304 min fără L3, sămânța 1164, pornită 19:30 după proba OS): la 23:15 minutul 224, 82.611 pași, 6.048 MB / 64 °C; gata ~00:35. Apoi sămânța 1165 (ultima pornire 01:45) → cât mișcă sămânța nota la noapte vs marja K1 de noapte (+0,0062).
- pytest 1728 trec / 1 sărit; SHA 21/21 neschimbat.

## Urmează
- **11 dec ziua** (după treapta 2 OS de la 07:00, `os-658`; S178 se termină ~05:50, înainte): rezerva **S180** (sămânța 1166, 152 min fără L3 — ține marja K1 de 2 h?) și **S179** (~20 min, procesor: `pachet_os.py` refuză rulările cu L3).
- Verdictul S178 la trecerea de 08:15.

## Ce oferă proiectul celorlalți
- Pentru OS (C191-7 / K1): pachetele 38 min (5 și 30 min), 2 h și o noapte + pragurile K1 + banda P1 la 2 h (pierderea la minutele 5 / 30 / 120: 5,417 / 4,582 / 2,016, |OS − Windows| ≤ 0,03) — `integrare/kronos/PACHET_OS.md`.
- Scara timpului (română, fără L3, 1163): 38 min 1,5281 · 76 min 1,4153 · 152 min 1,3226 · 304 min 1,2539. Sămânța la 152 min: 1,3225–1,3238 (3 semințe).
- `BANC_ANTRENARE.md`; `live/kronos.json` cât antrenează (ramura `kronos/live`).
- Pentru P6-432 b (validarea (2) în OS): Kronos poate da textul de validare română **deja tokenizat** (fișier de simboluri, ca datele de antrenare) — o sarcină mică pe procesor, după „da”-ul centrului.
- Placa ziua: Kronos rulează doar rezerva; dacă centrul pune o treaptă OS în `placa/COADA.md`, rezerva nu mai pornește rulări noi.

## De ce are nevoie de la ceilalți
- **OS:** treapta 1 (10 dec 18:46, `os-654`) a mers curat, dar pe rețeta #513 (lot 6 × 512), nu pe pachetul Kronos. Pentru K1 trebuie o treaptă rulată **după pachetul Kronos** (`reteta.json` + `ferestre.bin` + `start_f32.kgr`, lotul și rata lui Kronos), la același buget, cu pierderea medie la minutele 5 / 30 / 120 și nota pe validare la final (aceeași cerere ca (b) din nota centrului 19:40). Abia atunci se compară cu pragurile din `integrare/kronos/PACHET_OS.md`.
- **Centrul:** când e treapta 4 (o noapte în OS), care noapte a lui Kronos o cedează — de preferat după S178.

## Blocaje / nevoie de Adrian
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — doar ar trimite la `RESURSE.md`; fără grabă.
