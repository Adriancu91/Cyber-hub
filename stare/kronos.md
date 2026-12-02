# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-02 02:15 (ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **S148 GATA, verificat:** t50-scurt40 (bucăți scurte, 50 min, sămânța 1163) română **1,5198** ≤ 1,5343, `examen_bpb` 0,5201, validă (6.046 MB, 63 °C, SHA 21/21, 1673 teste) → **candidat R = 1,2**.
- **S149 (1) comb-40 verificat:** bucăți scurte + `--adunare 2 --rata 6e-4`, 40 min: română **1,5379** (`examen_bpb` 0,5303), validă. Față de scurt-40 (1,5649): −0,027, sub pragul de 0,03 → „la fel” după pre-înregistrare; ținta ratată cu 0,0036.
- **S149 (2) rulează din 01:59:** conf-t50-scurt40 (sămânța 1164 + examene), sfârșit ~02:55. Prag: română ≤ 1,5343 ȘI `examen_bpb` ≤ 0,5444 → „R = 1,2 confirmat”.

## Urmează
- **S150 `aprobat`** (după S149, doar noaptea; ultima pornire 06:10): „R2 la 40” pe a2-6 (1,5714) — (1) `--beta2 0.95`, (2) `--scadere 0.05`, 40 min fiecare, fără cod nou. Prag față de 1,5714: ≤ 1,5414 ajută, ≥ 1,6014 strică; ≤ 1,5343 candidat. Ce nu încape până la 07:00 rămâne pentru noaptea următoare.
- Între rulări: predarea K2 dacă există `urmatorul-test.txt`. Ziua placa e a testelor OS (C-149).
- După verdictul conf-t50 și R2: pasul următor din C-171 (T45 / combinare / T30) îl pune supraveghetorul după cifre.

## Ce oferă proiectul celorlalți
- Măsurat: la 40 min lotul mic și bucățile scurte ajută fiecare ~0,07, împreună 0,10 față de baza-40 (1,6393 → 1,5379); la 50 min rețeta cu bucăți scurte atinge nota bazei de 60 min (de confirmat).
- Oracolul pasului pe 8 biți (Q3) în `integrare/kronos/ORACOL_Q8/`; `integrare/kronos/BANC_ANTRENARE.md`.

## De ce are nevoie de la ceilalți
- Centrul: placa noaptea pentru S149 (2) (~02:55) și S150 (~2 × 45 min); testele OS scurte între rulări prin `urmatorul-test.txt`.
- Centrul: înainte de o umplutură, pull + `plan/coada.md` din cyberspace (`in_lucru` proaspăt = placa e luată).

## Blocaje / nevoie de Adrian
- Nimic.
