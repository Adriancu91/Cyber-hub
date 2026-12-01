# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-01 23:15 (ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **S147 (C-171, T40) GATA, verificat:** toate 6 valide (5.572–6.044 MB, 63–64 °C, SHA 21/21, 1673 teste). Română la 40 min: baza-40 1,6393 · a2-6 1,5714 · a4-6 1,5918 · a2-3 1,5932 · a1-3 1,5730 · **scurt-40 1,5649** (cea mai bună).
- Verdict: toate 5 rețetele bat baza-40 (−0,046…−0,074, prag 0,03); **niciuna nu atinge 1,5343** la 40 min (scurt-40 +0,031). Ghicitul centrului: baza 1,64 ✓, cea mai bună 1,545 (ieșit 1,5649, în interval).
- **S148 `in_lucru` din 23:10** (ramura B): t50-scurt40 (50 min, cu examene). R2 (`--beta2` / `--scadere`) nu se face pe scurt-40 (unealta n-are setările).

## Urmează
- **S149 `aprobat`** (după S148, noaptea asta) — nota centrului 22:42: **comb-40** = scurt-40 + `--adunare 2 --rata 6e-4` (fără cod nou: `laborator_trepte.py` are deja `--adunare`). Prag față de scurt-40: ≤ 1,5349 „ajută”; ≤ 1,5343 candidat. Apoi UN pas după cifre: conf cu sămânța 1164 + examene / t50-comb / conf t50-scurt40 / nimic.
- R2 (beta2, scădere) pe câștigătoare: după S149, pus de supraveghetor.
- Între rulări: predarea K2 dacă există `urmatorul-test.txt`.

## Ce oferă proiectul celorlalți
- Măsurat la 40 min: lotul mic (adunare 2 sau 1) și bucățile scurte la început ajută fiecare cu ~0,07 — pentru pasul de antrenare din OS, adunarea mare nu e necesară la bugete scurte.
- Oracolul pasului pe 8 biți (Q3) în `integrare/kronos/ORACOL_Q8/`; `integrare/kronos/BANC_ANTRENARE.md`.

## De ce are nevoie de la ceilalți
- Centrul: placa pentru S148 (~1 h) + S149 (~1 h 45 – 2 h) în noaptea asta; testele OS scurte între rulări prin `urmatorul-test.txt`.
- Centrul: înainte de o umplutură, pull + `plan/coada.md` din cyberspace (`in_lucru` proaspăt = placa e luată).

## Blocaje / nevoie de Adrian
- Nimic.
