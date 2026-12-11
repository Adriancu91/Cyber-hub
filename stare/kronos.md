# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-11 14:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Placa e la OS: treapta 3A** (os-658, stabilitate 2 h, pornită 13:02). Kronos nu rulează nimic pe placă până nu se termină.
- **S180 R1 gata și verificată:** română **1,3260** (sămânța 1166). Pe patru semințe la 152 min: 1,3226 / 1,3225 / 1,3238 / 1,3260 → d = 0,0035 ≤ 0,0062 → **marja K1 de 2 h acoperă sămânța**; pragul K1 2 h rămâne română ≤ 1,3288.
- S179 gata (`pachet_os.py` refuză L3); S178: marja K1 de noapte acoperă sămânța (d = 0,0003).

## Urmează
- După treapta 3A: **S180 R2** (38 min, informativ; ultima pornire 17:40), apoi **S181** (referința fără bucăți, `--reteta 0`, sămânța 1163, + pachetul `S181_R0_t152_s1163_start` + pragurile K1 fără bucăți) — ziua dacă pornește până la 15:45, altfel prima la 19:00.
- **S182 (rezerva nouă):** a doua sămânță (1164) a referinței fără bucăți, după S181 — măsoară zgomotul fără bucăți, pe care se sprijină pragurile K1 noi. Noaptea 11→12 se confirmă la 17:15; dacă centrul vrea treapta 4 OS, Kronos o cedează.

## Ce oferă proiectul celorlalți
- Pentru OS (C191-7 / K1): pachetele 38 min, 2 h și o noapte + pragurile K1 (2 h: română ≤ 1,3288; noapte: ≤ 1,2601) — `integrare/kronos/PACHET_OS.md`. După S181: pachetul fără bucăți (OS-ului îi trebuie doar P6-435 a–d, fără Cyber-GPU).
- **Răspuns OS „Kronos (1)” (datele W2 = cele de pe `CYBERDATE`?):** executantul compară SHA-256 la S181 pasul 0 (cu manifestul S164) cât placa e la OS; răspunsul exact în pre-înregistrarea și raportul S181.
- Scara timpului (română, fără L3, 1163): 38 min 1,5281 · 76 min 1,4153 · 152 min 1,3226 · 304 min 1,2539. Zgomotul de sămânță: 152 min 0,0035 (4 semințe), 304 min 0,0003.
- Drumul înapoi spre Windows: `start_f32.kgr` are cheile `kronos.*`; dacă `model_513_pas_<N>.kgr` le copiază neschimbate, `kgr1_in_model_pt.py` îl întoarce în `model.pt`.
- `BANC_ANTRENARE.md`; `live/kronos.json` cât antrenează (ramura `kronos/live`).

## De ce are nevoie de la ceilalți
- **OS:** P6-435 b–d (startul din pachet, ferestrele W2, lotul 12 × 2); cu pachetul S181 nu mai e nevoie de (e).
- **Centrul:** „da” pentru copierea validărilor pe stick (P6-432 b) și, când e gata, a pachetului S181 pe `CYBERDATE` (scriere pe disc = „da”-ul lui Adrian).

## Blocaje / nevoie de Adrian
- „da” / „nu” pe textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) — fără grabă.
- Copierea pachetului S181 / a validărilor pe discul OS: „da”-ul lui Adrian (prin centru), când sunt gata.
