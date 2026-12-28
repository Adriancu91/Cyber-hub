# PF-4 pe placă — trecerea bucăți → simboluri la 16 × 768 (28 dec 2026)

**Citirea centrului: TOATE cifrele prezise s-au ținut.** Verdictul după regula scrisă înainte (PT-1…PT-4, `integrare/cyber-gpu/C-210/predictie_C-210_PF4_trecerea.md`) îl dă Cyber-GPU.

- **Ce a rulat:** `cand-857q` = OS `73e5bd8` (P6-657, comutatorul doar de probă `--trecere-proba 600`), lista `echipa-25/e25-revizie-motor/gata/LISTA-PF4-73e5bd8.txt` (670 o., sha256 `0d1ba7a8…8798`): `ceas 30`, `ore-max 2`, `antrenare punct-513`, rândul de 8.000 de pași de două ori, `antrenare punct-513`. Pornit de centru la 18:21 (`DECIZII.md` 18:20; Adrian 14:57 „Da 1”); OS-ul a pornit la 18:23, a terminat la 19:10. Ambele revizii scriseseră „sigur” înainte.
- **Rapoartele:** brut `D:\auto\raport-20261228-1823.txt` (670.169 o., pe stație); în hub `rezultate/os-automat/2026-12-28/ciclu-auto-20261228-1845.txt` (rândul 1) și `…-1909.txt` (rândul 2).

| Ce s-a prezis (Cyber-GPU 535) | Ce a ieșit pe placă |
|---|---|
| PT-1: poarta pe bucăți `3586 MiB → INCAPE`; P-A pe simboluri `INCAPE (marja 1.035 ± 40)`; `lot 6 x 128 … arena 2713`; capătul după pasul 5.169 ± 150 | `3586 MiB … INCAPE (marja 3631)`; P-A: `6182 MiB -> INCAPE (marja 1035 MiB)`; `arena 2713 MiB`; **ultimul pas pe bucăți 5.175** (ceasul 600,4 s) |
| PT-2: a doua rulare „acum: faza pe SIMBOLURI”; poarta `6182 MiB → INCAPE (marja 1.035 ± 40)`; `lot 6 x 512 … arena 5986`; liber după arenă 1.280 ± 20 | „acum: faza pe SIMBOLURI, din punctul fazei pe bucati”; `6182 MiB … INCAPE (marja 1035)`; `arena 5986 MiB`; **liber după arenă 1280 MiB**; `REIAU … dupa pasul 5175 din 8000` |
| PT-3: pașii până la 8.000 toți numere; fără `NU A RULAT` / `NU A TERMINAT` | `8000 pasi rulati din 8000`; 0 rânduri `NU A RULAT` / `NU A TERMINAT`; „toti pasii au trecut” la ambele rânduri; paza: `garda_buni 8000, garda_refaceri 0`, pași săriți 0 |
| PT-4: scrie doar `punct-proba.ck` | 8 puncte de control (1.000 … 5.000, 5.175, 6.000, 7.000, 8.000), toate în `punct-proba.ck`, recitite; la sfârșit proba = pasul 8000 |

- **`punct.ck` neatins:** la ambele capete `pasul 117064`, sha256 `20a677559ad9707d…1c8c` (rândurile 12 și 2607 ale raportului brut).
- **Viteza:** pe bucăți 114,7 ms pe pas (ca la A3 / A4); **pe simboluri 349,1 ms pe pas** (I16: 349,5).
- **Pierderea** (informativ; cele două faze se măsoară diferit, nu se compară între ele): ultimul sfert pe bucăți 5,0115; ultimul sfert pe simboluri (pașii 6.001–8.000) 2,3642.
- **Placa:** 36–67 °C, cel mult ~280 W.
- **Rămâne:** verdictul Cyber-GPU; citirea raportului de către revizia motorului (`PF4-73e5bd8.md` §6).
