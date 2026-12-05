# os-595 — `--pas-q8-rw` peste `-pmax` (C-169 §75) — workstation, 5 dec 2026

Prima încercare (10:26): rândul `-rw` a dat E10 (`i7-citit: ESEC`, `gpu-jurnal-470.txt`), martorii 70 362 / 70 226 µs. Repetat la 11:12: jurnale `gpu-jurnal-473/474/475.txt`.

| Rând | us pe pas (median) | simb/s | pierderea pas 1 |
|---|---|---|---|
| martor (`-pmax`) | 70 449 | 43 606 | 1,0190 |
| **`-pmax -rw`** | **71 332** | **43 066** | 1,0190 |
| martor (`-pmax`) | 70 341 | 43 672 | 1,0190 |

- **`-rw` față de media martorilor: +0,94 ms (MAI LENT)**. Prezis −0,53…−0,75 ms: predicția inversă.
- Martorii cu `-pmax` (4 măsurători azi: 70 362 / 70 226 / 70 449 / 70 341 µs) confirmă recordul `-pmax` (~70,3 ms, ~43 700 simb/s, 111,8 %).

**Verdict: NU** — `-rw` nu intră (rămâne opțiune moartă până la explicația Cyber-GPU).
