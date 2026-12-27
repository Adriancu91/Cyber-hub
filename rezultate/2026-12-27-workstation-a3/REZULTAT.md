# Proba A3 — rândul nopții la 16 × 768, ca probă (faza pe bucăți) — TRECE

Scris de centru, 27 dec 19:25. Pe placă: 27 dec 18:53–19:11 (1.057 s), `cand-857h` (`2ea6c31`, P6-641).
Lista (e25-revizie-os, 344 B, sha256 `c575006d…66e5`): `ceas 30` · `ore-max 1` · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 4000 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --mareste-16 --fara-zone-moarte --p-impaturit --garda-scara --garda-creste 250` · `antrenare punct-513`.
Pornirea în DECIZII.md 27 dec 18:46. Predicția și regula, scrise înainte: `integrare/cyber-gpu/C-210/predictie_C-210_A3.md` (trece doar cu A3-1 … A3-6 DA). Reviziile: `echipa-25/e25-revizie-motor/A3-2ea6c31.md`, e25-revizie-os trecerea 45.
Rapoartele: `rezultate/os-automat/2026-12-27/ciclu-auto-20261227-1910.txt` (+ `-1909-*`); raportul listei `D:\auto\raport-20261227-1853.txt` (citit de centru).

## Ce s-a văzut (MĂSURAT)
- **Lista:** 3 rulate, 0 refuzate.
- **Forma:** `acum: faza pe BUCATI`; `marit … 12 -> 16 straturi x E 768, 98032128 -> 126383616 greutati` (straturile noi = copia celui de dedesubt cu ieșirile la zero, aceeași funcție).
- **A3-1 — DA.** Poarta: 6.857 MiB ceruți (arena 5.928, acc 482, zonele 447), liber măsurat 7.474, rezerva 256 → **LA LIMITA, marja 360 MiB** (prezis 250–470); proba pornește.
- **A3-2 — DA.** **Liber după arenă pe faza pe bucăți: 4.020 MiB** (prezis 3.900–4.350).
- **A3-3 — DA.** `R-3 (faza pe bucati): -57,0 MiB (dlogits + dwide)`, `dead_zones::check: DA`.
- **A3-4 — DA.** **4.000 / 4.000 pași, toate pierderile și normele numere**; paza: S 16.384 tot drumul, 0 pași săriți, 0 refaceri, `4000 pasi buni … (creste la 250)`.
- **A3-5 — DA.** Două puncte în `punct-proba.ck` (2.000 și 4.000), 1.446 MiB fiecare, recitite (~60 s scrierea); cheile pazei: scara 16.384, garda_buni 2.000 / 4.000, garda_refaceri 0, **garda_creste 250**.
- **A3-6 — DA.** `punct.ck` la AMBELE capete: pasul 117.064, `oprita: buget`, sha256 `20a677559ad9707d…1c8c` (asta închide și R40-3 de la proba GC: și după GC era neatins). `punct-proba.ck` înainte: cel al P626 (`19de17e7…`); după: al acestei probe (`22378ce5…`). Niciun model scris.
- **A3-7 (informativ) — DA.** **114,7 ms pe pas** (median; prezis ~114; la 12 straturi pe bucăți: 88,5).
- **A3-8 (informativ) — DA.** 0 refaceri ale pazei.
- **A3-9 (informativ) — DA.** Pierderea medie pe ferestre de 500: prima 6,1455, ultima **5,0305** (prezis 4,80–5,20; P626 la 12 straturi: 5,0356 — nu e comparație la bit, rata merge după ceas).

## Verdict (regula scrisă înainte)
**TRECE: A3-1 … A3-6 DA** (+ cele trei informative DA). Rândul nopții merge pe placă la 16 × 768 pe faza pe bucăți, cu toate economiile și paza, cu puncte de control.

## Ce NU spune proba
- **Trecerea bucăți → simboluri la 16 straturi** (L-2): vine după ceas (7.296 s ≈ 60.000 de pași), nicio probă n-o prinde; probată doar în QEMU. Pe simboluri la 16 straturi avem separat I16 (27 dec 00:19: 349,5 ms pe pas, 1.280 MiB liberi). Prima dată pe placă o vede noaptea însăși.
- **Poarta LA LIMITĂ:** e socotită pe arena de simboluri (mai strictă); proba pornește fiindcă e probă. De lămurit înainte de noapte: un rând care NU e probă pornește cu „LA LIMITA”? (întrebare la C-210).
- Semnătura punctului (`marit 12 -> 16 printre`) nu apare ca text în raport; o confirmă reviziile din cod / A4 la reluare.

## Starea plăcii după
Windows; stick `cand-857h`; `D:\auto\teste.txt` consumat; `laborator-ocupat` LIBER. **Între A3 și A4 nimic care scrie `punct-proba.ck`.**
