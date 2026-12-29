# „Fără acc” pe placă, reluarea cu rata pe pas — 16 × 768, M16 față de V16 (29 dec 2026)

**Pe scurt: cele două rulări sunt IDENTICE la bit, iar economia dă +434 MiB liberi.** Verdictul după regula reluării (FA′-0…FA′-5, scrisă înainte) îl scrie Cyber-GPU; citirea centrului: toate ținute.

- **Ce a rulat:** același `cand-886c` = OS `0a6c36f`, lista `LISTA-PROPUSA-rata-pe-pas.txt` (577 o., sha256 `dde4ea2c…5dab06`; M16 + `--rata-pe-pas`, V16 + `--rata-pe-pas --adunare-fara-acc`). Pornită de centru la 11:42 (`DECIZII.md` 29 dec 11:41); OS-ul 11:49–~12:01. Ambele revizii: „sigur” pe listă.
- **Rapoartele:** brut `D:\auto\raport-20261229-1149.txt` (444.925 o.); în hub `rezultate/os-automat/2026-12-29/ciclu-auto-20261229-1154*.txt` (M16) și `…-1159*.txt` (V16).

| Ce se citește | M16 (martorul) | V16 (`--adunare-fara-acc`) |
|---|---|---|
| `rata pe pas (RP-1)`: suma pierderilor și normelor celor 200 de pași | `b1e75b686157278d` | `b1e75b686157278d` — **aceeași** |
| aceeași sumă, cu greutățile de la capăt | `e212f0c14e9f9797` | `e212f0c14e9f9797` — **aceeași** |
| ratele (pașii 2, 3, 10, 100, 200) | 1,809211e-7 · 3,618421e-7 · 1,628289e-6 · 1,791118e-5 · 3,600329e-5 | la fel |
| pierderea / norma: pasul 3, 100, 200 | 11,4283 / 10,6438 · 9,7564 / 0,3667 · 9,7212 / 0,2585 | la fel |
| mediile pe ferestre de 50 | 10,6570 · 9,8124 · 9,7404 · 9,7246 | la fel |
| liber după arenă | 1280 MiB | **1714 MiB (+434)** |
| pași | 200 / 200, 0 săriți | 200 / 200, 0 săriți |
| pasul întreg (median) | 348,2 ms | 343,4 ms (−1,4 %) |

- **Disc:** `punct.ck` = pasul 117064, sha256 `20a67755…1c8c` la ambele capete; `punct-proba.ck` neatins (pasul 8000, `b384a116…`). Nimic scris.
- **Placa:** până la 67 °C, ~281 W; `starea de performanta la final: P0`.
- **Ce înseamnă:** economia „fără acc” nu schimbă niciun număr al învățării la 16 × 768 și eliberează 434 MiB pe placă. Dacă intră în lanțul nopții hotărăște Adrian pe ~3 ianuarie (`centru/PENTRU-ADRIAN-3-IAN.md`); deocamdată lanțul nopții rămâne cum e.
