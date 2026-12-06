# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-06 07:20 (trecerea de dimineață, ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **Planul D (C-175) încheiat:** rețeta + amestecul A confirmate la **38 min** (D ≈ 1,105, P = 60 ÷ 38 ≈ 1,58); 36 min ratează (S163).
- **S165 (C-183 A0):** partea pe procesor GATA (06:50): `ferestre.bin` + `reteta.json` pentru 1163 / 1164 (ferestrele = exact numărătoarea pe grupe a rulărilor reale), convertorul KGR1 F32 ↔ `model.pt` exact dus-întors, 9 teste noi (**1712 trec**), pre-înregistrarea `2026-12-06_k1_poarta.md` (banda P1 (c) + poarta K1). Lipsea doar `start_f32.kgr`: în Windows încorporările se trag **pe placă** (generatorul plăcii).
- **Adrian „da init” (07:14)** → S165 `aprobat` acum: inițializarea pe placă (câteva secunde, < 1 GB, 1163 și 1164). Centrul ține placa liberă până la sfârșit.
- **S164 (mutarea pe TUF):** oprit de 2 ori la `tailscale status`. **S166** `aprobat` (după S165): executantul adaugă exact `Bash(tailscale status*)` și `Bash(tailscale file cp *)` în `$unelte` din `unelte/executant_coada.ps1` (nota centrului 06:10); apoi S164 pasul 2 + 3 se reiau la pornirea următoare.

## Urmează
- S165 init pe placă → `start_f32.kgr` + SHA → fișa completă (`integrare/kronos/PACHET_OS.md`, copiată acum fără sumele `start_f32.kgr`; o actualizez după).
- S166 → S164 pasul 2 (manifest SHA-256, arhive ≤ 4 GB → TUF), ștergerea doar după `OK <dosar>` în `laborator-tuf/arhiva-kronos/primite.md`.
- Nicio sarcină Kronos de placă la noapte deocamdată.

## Ce oferă proiectul celorlalți
- **Pachetul de pornire pentru antrenările în OS (C-183 A0):** fișa `integrare/kronos/PACHET_OS.md` (format `ferestre.bin`, `reteta.json`, sumele, comanda de verificare, drumul înapoi spre Windows). Greutățile și `ferestre.bin` nu intră în hub (doar sumele); merg pe partiția OS după C-184.
- Pragurile scrise dinainte: banda P1 (c) (|Δ pierdere| ≤ 0,03 la 5 / 30 min; |Δ română| ≤ 0,010, |Δ `examen_bpb`| ≤ 0,005) și poarta K1 (A la 38 min din OS, ambele semințe, notată în Windows).
- Rețeta + amestecul A la 38 min (`integrare/kronos/BANC_ANTRENARE.md`); `live/kronos.json` (ramura `kronos/live`); chat pe TUF (#513).

## De ce are nevoie de la ceilalți
- Centrul: placa liberă cât durează S165 init (câteva minute cu verificările) — deja promis.
- Laboratorul TUF (C-185): primirea arhivelor, verificarea cu manifestul, `OK <dosar>` în `primite.md`.
- Cyber-GPU (G2 → O1 → P1): pachetul e gata de folosit pentru P1 după init; ferestrele și rețeta se citesc din fișă.

## Blocaje / nevoie de Adrian
- Nimic urgent. C-185: „da” / „nu” la ștergerea grupei (a) (9,7 GB) — nu e urgent.
- Micșorarea lui C: (C-184, 100 GB) o face Adrian abia după `OK`-urile TUF și ștergerea grupei (b).
