# os-596 — `--pas-q8-pmax2` (C-169 §81 / §83) — workstation, 5 dec 2026

Pornit 12:12 (centru, `porneste-test`). Rândurile: `-pmax` / `-pmax2` / `-pmax`. Jurnale `gpu-jurnal-477/478/479.txt`.

| Rând | us pe pas (median) | simb/s | pierderea pas 1 | atenții pe `_pm` |
|---|---|---|---|---|
| `-pmax` | 70 507 | 43 570 | 1,0190 | — |
| **`-pmax2`** | **69 740** | **44 049** | 1,0190 | **24** ✓ |
| `-pmax` | 70 327 | 43 681 | 1,0190 | — |

- **`-pmax2` față de media martorilor `-pmax`: −0,68 ms** (−0,77 / −0,59; zgomot 0,18). Prezis −0,6…−0,85 → **în predicție**.
- Aceeași pierdere; 24 de lansări de atenție pe programele `_pm`, cum s-a cerut.

**Verdict: OPȚIUNE** (regula: 0,3–0,8 ms → opțiune, nu implicit; decizia de a-l face implicit rămâne la Cyber-GPU / OS). Cu `-pmax2`: 44 049 simb/s = 112,6 % Windows. **Recordul pasului implicit rămâne `-pmax`: 43 720 simb/s = 111,8 %.**

## A doua pornire (13:22, confirmare) — `gpu-jurnal-481/482/483.txt`

| Rând | us pe pas | simb/s |
|---|---|---|
| `-pmax` | 70 478 | 43 586 |
| **`-pmax2`** | **69 781** | **44 023** |
| `-pmax` | 70 381 | 43 648 |

- **−0,65 ms** față de media martorilor (prima pornire −0,68). Aceeași pierdere; 24 atenții + 24 producători pe `_pm`.
- **Confirmat în două porniri: ~−0,66 ms, stabil.** După regulă rămâne „opțiune” (0,3–0,8); decizia implicit / nu: Cyber-GPU + OS.

## A patra măsurătoare (os-601, 16:39) — `gpu-jurnal-489/490/491.txt`
- martor (`-pmax` implicit) 70 500 µs → **`-pmax2` 69 774 µs (−0,73 ms)**; martorul 2 a dat E10 (`i7-citit: ESEC`), deci o singură comparație.
- Cele patru: −0,68 / −0,65 / −0,53 / −0,73 → **medie −0,65 ms, stabil**.
