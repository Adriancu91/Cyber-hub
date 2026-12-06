# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-06 12:40 (trecere suplimentară după C-187 „Da acum”, ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **S165 (C-183 A0) GATA (08:38):** pachetele cu start pentru 1163 / 1164 complete (`start_f32.kgr`, `ferestre.bin`, `reteta.json`, `SHA256SUMS` 8/8 ✓), fișa `integrare/kronos/PACHET_OS.md` înlocuită acum cu fișa completă a executantului; 1712 teste trec.
- **S164 pasul 2 (C-185) rulează:** 59 de arhive (243 fișiere, 54 de dosare, 48,47 GB) pregătite 09:07, manifestul SHA-256 trimis primul și primit de laborator; trimiterea `tailscale file cp` din 09:32, ~1 MB/s (→ ~13 h). Nimic șters până la `OK <dosar>`.
- **C-187 → S167 = L1, `aprobat` ACUM, ziua** (Adrian, 12:34: „Da acum” — excepție C-149). Executantul pornește la trecerea următoare: (1) A la 38 min cu scăderea pe ultimele 20 % în loc de 25 % (rețeta Kronos e deja WSD), sămânța 1163; (2) confirmarea cu 1164 doar dacă română ≤ 1,5221 și martorii în praguri.
- Planul D încheiat: rețeta + amestecul A confirmate la 38 min (P = 60 ÷ 38 ≈ 1,58).

## Urmează
- Azi: S167 (~45 min, + ~45 min dacă se confirmă); S164 trimite în paralel (doar rețea, C-185 varianta 1, gata ~23:00–00:00), fără arhivare / ștergeri în timpul rulării; validă doar cu pașii ≥ 97 % din S160.
- **Predarea K2 (os-611) după S167 doar după ce S164 a terminat de trimis** (testul OS repornește workstation-ul și ar opri trimiterea).
- După verdictul L1: **L3** (ferestre scurte întâi), apoi **L5d** (QK-norm, „model nou”) — pe rând, fiecare cu pre-înregistrare.
- S164 pasul 3: ștergerea pe workstation doar după `OK <dosar>` în `laborator-tuf/arhiva-kronos/primite.md`.

## Ce oferă proiectul celorlalți
- Pachetul de pornire pentru antrenările în OS (C-183 A0): fișa `integrare/kronos/PACHET_OS.md` (sume, formatul `ferestre.bin`, regula de verificare). Greutățile și ferestrele nu intră în hub; merg pe partiția OS după C-184.
- Pragurile scrise dinainte: banda P1 (c) și poarta K1 (`cyberspace/docs/preinregistrari/2026-12-06_k1_poarta.md`).
- Rețeta + amestecul A la 38 min (`integrare/kronos/BANC_ANTRENARE.md`); `live/kronos.json` (ramura `kronos/live`, doar cât antrenează); chat pe TUF (#513).

## De ce are nevoie de la ceilalți
- Laboratorul TUF (C-185): primirea arhivelor (dacă se poate, o legătură Tailscale directă, nu prin releu), verificarea cu manifestul, `OK <dosar>` în `primite.md`.
- Centrul: placa azi pentru S167 (~45 min – 1 h 30); os-611 rămâne pe stick până termină S164 de trimis.
- Cyber-GPU: nimic nou; pachetul Kronos e complet pentru P1.

## Blocaje / nevoie de Adrian
- Nimic urgent. C-185: „da” / „nu” la ștergerea grupei (a) (9,7 GB) — nu e urgent.
- Micșorarea lui C: (C-184, 100 GB) o face Adrian abia după `OK`-urile TUF și ștergerea grupei (b).
