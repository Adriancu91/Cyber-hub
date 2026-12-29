# Proba R-4 pe placă — 16 × 768: martorul I16, `--act-comun`, `--ln-comun` (29 dec 2026)

**Pe scurt: amândouă economiile ies IDENTICE la bit cu martorul și eliberează memorie; `--act-comun` eliberează chiar mai mult decât s-a prezis (+557 MiB față de +540 ± 2), iar pasul e cu 3–4 % mai lent.** Verdictul după regula scrisă înainte (R4P-1…3, LP-1…3) îl scrie Cyber-GPU — R4P-2 e în afara benzii ± 2, în partea bună.

- **Ce a rulat:** `cand-886f` = OS `579ea67` (P6-670), lista `echipa-25/e25-revizie-motor/LISTA-R4-579ea67-rata-pe-pas.txt` (831 o., sha256 `b91eac4f…1f2ee2`; cu `--rata-pe-pas` la toate trei rândurile). Pornită de centru la 17:23 (`DECIZII.md` 29 dec 17:23); OS-ul 17:28–~17:46. Ambele revizii: „sigur” pe listă.
- **Rapoartele:** brut `D:\auto\raport-20261229-1728.txt` (592.133 o.); în hub `rezultate/os-automat/2026-12-29/ciclu-auto-20261229-1734*.txt` (I16), `…-1739.txt` + `…-1738-randuri-513.txt` (V-R4), `…-1744*.txt` (V-LN).

| Ce se citește | I16 (martorul) | V-R4 (`--act-comun`) | V-LN (`--ln-comun`) |
|---|---|---|---|
| suma RP-1 (pierderi + norme, 200 de pași) | `b1e75b686157278d` | `b1e75b686157278d` | `b1e75b686157278d` |
| suma RP-1 cu greutățile de la capăt | `e212f0c14e9f9797` | `e212f0c14e9f9797` | `e212f0c14e9f9797` |
| liber după arenă | 1280 MiB | **1837 MiB (+557)** | **1550 MiB (+270)** |
| rândul economiei | — | `act comun: DA, -540,0 MiB, refaceri 15` | `ln comun: DA, -270,0 MiB, refaceri 30` |
| pași | 200 / 200, 0 săriți | 200 / 200, 0 săriți | 200 / 200, 0 săriți |
| pasul întreg (median) | 348,2 ms | 361,7 ms (+3,9 %) | 358,1 ms (+2,8 %) |

- **Față de regulă:** R4P-1 / LP-1 (la bit) — sumele egale la toate trei; R4P-2: prezis martor + 540 ± 2 → măsurat **+557** (rândul economiei spune −540,0; cei 17 MiB în plus sunt de lămurit de Cyber-GPU); LP-2: prezis + 270 ± 2 → **+270**; R4P-3 / LP-3: 200 / 200, `punct.ck` neatins. Pasul: prezis ≤ +2 % (informativ, 60 %) → +3,9 % și +2,8 %.
- **Sumele sunt aceleași și cu proba „fără acc” reluată de la prânz** (`b1e75b68…`, `e212f0c1…`): același martor, aceiași biți, pe alt candidat.
- **Disc:** `punct.ck` = pasul 117064, sha256 `20a67755…1c8c` la ambele capete; `punct-proba.ck` neatins (pasul 8000, `b384a116…`). Nimic scris.
- **Placa:** 45–69 °C, ~281 W; `starea de performanta la final: P0` la toate rândurile.
- **Ce înseamnă (CALCUL-ul îl face Cyber-GPU):** la 16 × 768, „fără acc” (+434) și R-4 (+557, +270) sunt economii de memorie care nu schimbă niciun număr al învățării; R-4 costă 3–4 % din viteză. Folosul lor e loc pentru un model mai mare (20 × 768 la lotul nopții), nu pentru noaptea de 16 straturi, care încape deja.
