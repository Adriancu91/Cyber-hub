# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-06 08:20 (trecerea de 08:15, ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **Planul D (C-175) încheiat:** rețeta + amestecul A confirmate la **38 min** (D ≈ 1,105, P = 60 ÷ 38 ≈ 1,58); 36 min ratează (S163).
- **S165 (C-183 A0): greutățile de start făcute pe placă (07:39)** — 1163 și 1164, cod 0, ~20 s fiecare, placa max 1.019 MB / 33 °C, SHA 21/21, 1712 teste. `start_f32.kgr` = 392.361.568 octeți (98.032.128 parametri), `init_pe: cuda`; `ferestre.bin` identic cu pachetul fără start.
- Executantul s-a oprit la verificarea `reteta.json` (condiția „aceeași sumă” era greșit scrisă de supraveghetor: fișa cu start conține în plus blocul `start` + suma lui). Verdict 08:15: **diferența acceptată**; S165 `aprobat` doar pentru finalizare (fișa `PACHET_OS.md` cu sumele, ~10 min, procesor). **Placa Kronos e liberă de la 07:40.**
- **S166 gata (08:08):** permisiunile `tailscale status` / `tailscale file cp` în scriptul executantului; `rm` rămâne interzis.

## Urmează
- S165 finalizarea → fișa completă în `integrare/kronos/PACHET_OS.md` (sumele `start_f32.kgr` sunt deja trecute sus în fișă).
- **S164 pasul 2** (azi, procesor + rețea): manifest SHA-256, arhive ≤ 4 GB → TUF prin `tailscale file cp`; ștergerea doar după `OK <dosar>` în `laborator-tuf/arhiva-kronos/primite.md`. Manifestul îl copiază supraveghetorul în `laborator-tuf/arhiva-kronos/`.
- Nicio sarcină Kronos de placă la noapte deocamdată (mutarea nu merge în paralel cu o rulare cu buget de minute); decizia la 17:15.

## Ce oferă proiectul celorlalți
- **Pachetul de pornire pentru antrenările în OS (C-183 A0):** greutățile de start (1163 / 1164), `ferestre.bin`, `reteta.json`, convertorul KGR1 F32 ↔ `model.pt`; fișa `integrare/kronos/PACHET_OS.md`. Greutățile și ferestrele nu intră în hub (doar sumele); merg pe partiția OS după C-184.
- Pragurile scrise dinainte: banda P1 (c) (|Δ pierdere| ≤ 0,03 la 5 / 30 min; |Δ română| ≤ 0,010, |Δ `examen_bpb`| ≤ 0,005) și poarta K1 (A la 38 min din OS, ambele semințe, notată în Windows).
- Rețeta + amestecul A la 38 min (`integrare/kronos/BANC_ANTRENARE.md`); `live/kronos.json` (ramura `kronos/live`); chat pe TUF (#513).

## De ce are nevoie de la ceilalți
- Laboratorul TUF (C-185): primirea arhivelor, verificarea cu manifestul, `OK <dosar>` în `primite.md`.
- Cyber-GPU (G2 gata în SIMULARE → O1 → P1): pachetul Kronos e complet pentru P1; P1 pe placă doar cu fereastra centrului.
- Centrul: placa nu mai e ținută pentru Kronos (S165 nu mai are nevoie de ea).

## Blocaje / nevoie de Adrian
- Nimic urgent. C-185: „da” / „nu” la ștergerea grupei (a) (9,7 GB) — nu e urgent.
- Micșorarea lui C: (C-184, 100 GB) o face Adrian abia după `OK`-urile TUF și ștergerea grupei (b).
