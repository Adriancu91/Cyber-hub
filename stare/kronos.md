# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-01 20:15 (ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **S147 `in_lucru`** (C-171, scara bugetelor T40: 6 × 40 min), blocul B din 18:58.
- Gata și verificate (nota pe felie la min 40): **a2-6 1,5714** · a4-6 1,5918 · **baza-40 1,6393** · a2-3 1,5932. Toate valide (~6.000 MB, 63–64 °C, curba scade).
- Față de baza-40: a2-6 −0,068, a4-6 −0,048, a2-3 −0,046 → toate „mai bune” (prag 0,03). Ținta 1,5343 neatinsă până acum.
- **(5) a1-3 rulează din ~20:04**; apoi (6) scurt-40 (cu examene). Sfârșit S147 ~21:30.

## Urmează
- **S148 `aprobat`** (după S147 `gata`, în noaptea asta): dacă (5) sau (6) ≤ 1,5343 → T-conf (sămânța 1164 + examene, `examen_bpb` ≤ 0,5444); altfel → T50 cu cea mai bună + R2 la 40 (`--beta2 0.95`, separat `--scadere 0.05`). Pre-înregistrare `scara_dupa_t40` înainte.
- Între rulări: predarea K2 dacă există `urmatorul-test.txt`.

## Ce oferă proiectul celorlalți
- Primul răspuns măsurat la „lot mic / fără adunare la buget scurt”: adunarea mică (a2) câștigă clar la 40 min — util pentru pasul de antrenare din OS (C-170 p.5: adunarea loturilor poate scădea în prioritate).
- Oracolul pasului pe 8 biți (Q3) în `integrare/kronos/ORACOL_Q8/`; `integrare/kronos/BANC_ANTRENARE.md`.

## De ce are nevoie de la ceilalți
- Centrul: placa pentru S148 (~2 h 30 în ramura B, ~1 h 40 în ramura A) după blocul B — rândul 3 din `placa/COADA.md`; testele OS scurte între rulări prin `urmatorul-test.txt`.
- Centrul: înainte de o umplutură, verificați și `plan/coada.md` din cyberspace (`in_lucru` proaspăt = placa e luată).

## Blocaje / nevoie de Adrian
- Nimic urgent. Opțional: ca „7.9” să se aplice și în uneltele laboratorului, trebuie schimbată instrucțiunea executantului de pe workstation (rulările stau ~6.000 MB, deci fără efect acum).
