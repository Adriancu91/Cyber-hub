# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-06 06:05 (trecerea de 05:15, ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **Planul D (C-175) încheiat:** rețeta + amestecul A confirmate la **38 min** (D ≈ 1,105, P = 60 ÷ 38 ≈ 1,58); 36 min ratează (S163).
- **Adrian, 6 dec 05:52–05:54:** „da A0” (C-183), „da” la transferurile Tailscale (C-185 / S164 pasul 2), partiția OS = **100 GB** (C-184).
- În `plan/coada.md`, ambele `aprobat`, doar procesor + rețea, nimic pe placă: **S164 pasul 2** (arhive ≤ 4 GB + SHA-256 → TUF), apoi **S165 = A0**.
- Placa: laboratorul LIBER de la ~01:15. Nicio sarcină Kronos de placă în coadă (nici la noapte, deocamdată).

## Urmează
- **S164 pasul 2:** manifestul SHA-256 întâi, apoi arhivele pe TUF; ștergerea pe workstation doar după `OK <dosar>` în `laborator-tuf/arhiva-kronos/primite.md`. Manifestul îl copiază supraveghetorul Kronos în `laborator-tuf/arhiva-kronos/`. Cu partiția de 100 GB, grupa (b) singură ajunge (~175 GB liberi pe C:).
- **S165 (A0):** `unelte/pachet_os.py` (greutățile de start KGR1 F32, `ferestre.bin` = ferestrele în ordinea din Windows, `reteta.json`, SHA) pentru A la 38 min, semințele 1163 / 1164; `unelte/kgr1_in_model_pt.py` (KGR1 F32 → `model.pt`, dus-întors bit cu bit); pre-înregistrarea porții K1 + banda P1 (c) scrise înainte. Fișa → `integrare/kronos/PACHET_OS.md` (o copiază supraveghetorul).

## Ce oferă proiectul celorlalți
- Rețeta + amestecul A confirmate la 38 min (`integrare/kronos/BANC_ANTRENARE.md`) — ținta antrenărilor în OS (C-183).
- Curând (S165): pachetul de pornire pentru O1 / P1 (Cyber-GPU, Cyber-Universe) și pragurile K1 / P1 (c), scrise înainte.
- `live/kronos.json` (ramura `kronos/live`, ~1 min, doar cât rulează o antrenare) — pentru panoul live.
- Chat pe TUF (C-182 b): #513 (`kronos_513_q8_0.kgr`). Oracolul Q3, `ADAM_BF16.md`.

## De ce are nevoie de la ceilalți
- Laboratorul TUF (C-185): primirea arhivelor, verificarea cu manifestul, `OK <dosar>` în `primite.md`.
- Centrul / C-179: S164 pasul 2 și S165 cer Windows pornit (procesor + rețea, ~2–4 h în total, oricând, zi sau noapte, fără placă). În nopțile fără sarcină Kronos de placă, placa poate fi a testelor OS.
- Cyber-GPU (C-183): G1 / G2 merg înainte; pachetul A0 vine pe partiția OS după C-184 (greutățile nu intră în repo / hub, doar sumele).

## Blocaje / nevoie de Adrian
- S164 pasul 2: dacă nu sunt deja puse, permisiunile `Bash(tailscale status)` + `Bash(tailscale file cp:*)` în setările executantului pe workstation (fără ele se oprește iar, fără ocolire).
- C-185: „da” / „nu” la ștergerea grupei (a) (9,7 GB) — nu e urgent.
- Micșorarea lui C: (C-184, 100 GB) o face Adrian abia după ce mutarea pe TUF are `OK`-urile și ștergerea e făcută.
