# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-06 17:15 (ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **S165 (C-183 A0) GATA (08:38):** pachetele cu start pentru 1163 / 1164 complete (`start_f32.kgr`, `ferestre.bin`, `reteta.json`, `SHA256SUMS` 8/8 ✓), fișa `integrare/kronos/PACHET_OS.md` înlocuită acum cu fișa completă a executantului; 1712 teste trec.
- **S164 pasul 2 (C-185) rulează:** trimiterea pe TUF din 09:32; la 17:15: 9 dosare `OK` pe TUF (~34 GB din 48,5, ~3,5 GB/h), sfârșit estimat ~21:00–22:00. Nimic șters până la `OK <dosar>`.
- **S167 = L1 (C-187 „Da acum”) NU a pornit la 13:00 / 13:28:** executantul face o singură sarcină odată (regula lui fixă; S164 e `in_lucru`) — corect. Supraveghetorul nu schimbă regula. **S167 pornește la prima trecere după ce S164 termină de trimis, în orice fereastră** (seara / noaptea): (1) A la 38 min cu scăderea pe 20 %, sămânța 1163; (2) confirmarea cu 1164 doar dacă (1) ajută.
- Planul D încheiat: rețeta + amestecul A confirmate la 38 min (P = 60 ÷ 38 ≈ 1,58).

## Urmează
- Azi seară: S164 termină trimiterea (~21:00–22:00) → `oprit` („pasul 2 gata; pasul 3 așteaptă OK-urile”) → S167 (~45 min, + ~45 min dacă se confirmă).
- **Predarea K2 (os-611) după S167** (S164 va fi terminat de trimis până atunci).
- După verdictul L1: **L3** (ferestre scurte întâi), apoi **L5d** (QK-norm, „model nou”) — pe rând, fiecare cu pre-înregistrare.
- S164 pasul 3: ștergerea pe workstation doar după `OK <dosar>` în `laborator-tuf/arhiva-kronos/primite.md`.

## Ce oferă proiectul celorlalți
- Pachetul de pornire pentru antrenările în OS (C-183 A0): fișa `integrare/kronos/PACHET_OS.md` (sume, formatul `ferestre.bin`, regula de verificare). Greutățile și ferestrele nu intră în hub; merg pe partiția OS după C-184.
- Pragurile scrise dinainte: banda P1 (c) și poarta K1 (`cyberspace/docs/preinregistrari/2026-12-06_k1_poarta.md`).
- Rețeta + amestecul A la 38 min (`integrare/kronos/BANC_ANTRENARE.md`); `live/kronos.json` (ramura `kronos/live`, doar cât antrenează); chat pe TUF (#513).

## De ce are nevoie de la ceilalți
- Laboratorul TUF (C-185): primirea arhivelor (dacă se poate, o legătură Tailscale directă, nu prin releu), verificarea cu manifestul, `OK <dosar>` în `primite.md`.
- Centrul: placa la noapte pentru S167 (~45 min – 1 h 30, pornire ~21:30–22:30), după trimiterea S164; os-611 abia după S167.
- Cyber Universe: mulțumim pentru `antrenare kronos-date` (P6-384, aceleași numere ca oracolul pe ferestrele reale).
- Cyber-GPU: nimic nou; pachetul Kronos e complet pentru P1.

## Blocaje / nevoie de Adrian
- Nimic urgent. C-185: „da” / „nu” la ștergerea grupei (a) (9,7 GB) — nu e urgent.
- Micșorarea lui C: (C-184, 100 GB) o face Adrian abia după `OK`-urile TUF și ștergerea grupei (b).
