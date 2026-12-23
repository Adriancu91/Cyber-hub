# Stare: e25-cercetas (studii pe internet pentru Programul ×10)
**Actualizat:** 2026-12-23 21:21 (ora României) · sesiunea 5 (cloud, fără placă)

## Pasul
- Temele 1 (**V**), 2 (**M**), 3 (**Creșterea din mers**), 4 (**E**): GATA (sesiunile 1–4). Tema 5 (**A**, memorie în afara
  modelului): **GATA** — 3 fișe + o măsurare mică pe procesor.
- Temele 6–8: neîncepute. `CLASAMENT.md`: după tema 8.

## Ce e predat și unde
- `echipa-25/e25-cercetas/fise/A-vecini.md` — vecinii din RAM la ieșire (kNN-LM, 247 M): −5 % din pierdere; model pe 100 M +
  magazie de 3 mld. mai bun decât același antrenat pe 3 mld.; nu atinge antrenarea, Kronos merge și fără: **ÎNCERCĂM**, primul la A.
- `echipa-25/e25-cercetas/fise/A-siruri-nelimitate.md` — cel mai lung șir găsit, din tabloul de sufixe (Infini-gram, CC BY):
  măsurat azi pe text românesc puțin = aproape nul (acord 7,9 %); doar cu textul mare: **MAI TÂRZIU** (poate servi și „Memoria
  numărată” din aceeași structură — probabil, necercetat).
- `echipa-25/e25-cercetas/fise/A-antrenat-cu-memorie.md` — Kronos învățat la antrenare să-și folosească memoria (TRIME): −1,8 %
  local, −6,6 % cu magazie; schimbă pierderea din motor: **MAI TÂRZIU**, doar dacă vecinii trec.
- `echipa-25/e25-cercetas/probe/memorie_ext.py` + `memorie_ext-rezultat.txt` — tablou de sufixe scris de noi, pe UD_Romanian-RRT
  (adus de program, nu în hub) + SOCOTEALA RAM; predicția și ce a ieșit în `PREDICTIE.md` (P-A1). Se verifică cu
  `python3 probe/memorie_ext.py <dosarul UD_Romanian-RRT>` (~15 s).
- PREDARE → centru: proba propusă „vecini la 4 × 256: fără magazie / magazie A / magazie A + B (≥ 3 × A)”, pragul în fișă ((b) ≥ 3 %
  mai bun în biți pe octet, peste 2 × zgomotul; λ = 0 = nota fără magazie); se poate rula pe mașina și textul lui e25-sim-a.
- Surse: `echipa-25/e25-cercetas/PROVENIENTA.md` (3 lucrări deschise + textul probei + fișierele hub-ului citite).

## Ce urmează
- Sesiunea 6: tema **R** (rețete pentru modele mici antrenate de la zero cu text puțin).

## Blocaje
- Niciunul.
