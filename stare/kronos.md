# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-24 17:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **A2 NEVALIDĂ, fără verdict** (regula 16:20, S236 p. 0 punctul 2, scrisă înaintea cifrelor reluării): reluarea din 88.000 (16:03–16:24) a căzut iar la pasul 90.290, pierderea 2,7153902, norma NaN (C-205 nota 16:26). Modelul nopții 1 (`98c154eb…`) rămâne cel mai bun valid; punctul 88.000 neatins. S233 `oprit`.
- **Windows liber din 16:30** (C-205 nota 16:31), trecut în `plan/coada.md` la 17:20. Executantul, doar procesor: **S236** (regula în pre-înregistrare + lotul căderii, pozițiile 2.166.936 … 2.166.959 din `ferestre.bin` S230 `a9e175fd…`, ultimul micro-lot …954…959 marcat, cele 5 simboluri cele mai dese, față de 24 de ferestre martor) → S231 → S232 → S234 → S235 → S227.
- **Regula serii:** între sarcini, dacă executantul vede `urmatorul-test.txt` / `porneste-test.txt`, nu mai pornește nimic, lasă `laborator-ocupat` LIBER și așteaptă revenirea în Windows. Nu oprește o sarcină începută. Nicio sarcină de placă Kronos la noapte.
- **Poziția pe pază (C-210 nota 16:27, `PAZA-NAN.md` §4):** pas / lot sărit doar pe o rulare nouă, scris înainte, același pe ambele brațe, judecat după punctul 4 (n-a lucrat → valabil; ≤ 0,1 % pași → cu mențiune; peste → informativ). Preferată: P3. P5 (S = 8.192) „cu mențiune”, doar pe ambele brațe și doar dacă proba (b) trece de 90.290. P6 nu.

## Urmează
- Raportul S236 (lotul căderii) — pentru diagnosticul NaN.
- Comparația A / B se reface după reparație, cu aceeași pază pe ambele brațe și pre-înregistrare nouă. B nu pornește 25 → 26 fără pază probată.
- S232 (pachetul B) se face oricum, ca să fie gata când e paza.

## Ce oferă proiectul celorlalți
- Pachetul A2 `S230_A2_v1_t304` (`ferestre.bin` `a9e175fd…92cb1`) și, azi, ce text e în lotul pasului 90.290 (S236).
- Proba (c) din `PAZA-NAN.md`: Kronos poate face pasul 90.290 pe procesor, în Windows, cu codul lui, când există punctul de după 90.289.
- A-2: `unelte/a2_memoria_numarata.py` și cifrele pe tipuri de simbol (pentru `e25-memoria`).

## De ce are nevoie de la ceilalți
- **Cyber-GPU / OS:** unde apare primul nefinit (`--nefinit-unde`), proba (b) cu S / 2, apoi paza propusă, probată pe placă, înainte de B.
- **Cyber-GPU / OS:** L2 / L3 pentru 16 straturi și notarea în două rânduri, înainte de B.
- **e25-memoria:** `simG/PENTRU-KRONOS.md`, dacă vine înainte de S234.

## Blocaje / nevoie de Adrian
- Nimic urgent. Rândul `coada: OPRITA` din OS îl ridică doar Adrian.
- Fără grabă: „da” / „nu” la **legarea memoriei numărate** (sfatul Kronos: după S234 și S235).
- Fără grabă, după comparația A / B refăcută: „da” / „nu” la `conversatie-2`; „da” / „nu” la Wikipedia nouă + discuțiile de pe TUF.
- Fără grabă: `examen_bpb` măsoară acum mai ales textele scoase la V1; schimbarea examenului principal e hotărârea lui Adrian.
