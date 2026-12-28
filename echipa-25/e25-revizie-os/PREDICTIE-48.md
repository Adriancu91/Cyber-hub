# PREDICTIE-48 — trecerea 50 (2026-12-28 08:17): poarta pe ambele faze (P-A, `wip/P6-652` `854e4dd`), scrisă înaintea calculului

Ce fac: un program pe procesor (în afara nucleului, doar biblioteca Cyber-GPU `367721c`, ca în `Cargo.toml` al OS-ului)
care face exact socoteala din poarta nouă pentru rândul nopții la 16 × 768, lot 6 × 4, zonele comune, `--fara-zone-moarte`,
`--p-impaturit`, liber 7.474 MiB: planul pe simboluri de după trecere (R-3 + R-8) și planul pe bucăți (R-3).

1. Simboluri: arena 5.985 − R-3 228 − R-8 504 = 5.253 MiB, total 6.182 MiB, INCAPE cu marja 1.035 (cum scrie planul P6-652). Cred: DA (85 %).
2. Bucăți: arena 2.656 MiB, total 3.585 MiB, INCAPE cu marja 3.632 (A4 pe placă: 3.631). Cred: DA (80 %; ±1 MiB din rotunjire).
3. Cea mai rea = simboluri → noaptea pornește. Cred: DA (90 %).
4. Fără `--p-impaturit` (rândul nopții fără R-8): simboluri marja ~531 → tot INCAPE, la ~19 MiB de pragul de 512. Cred: DA (70 %).
5. Fără R-3 și fără R-8: marja ~303 → LA LIMITA → rândul nopții (nu e probă) refuzat la pornire, cu „(P-A)”. Cred: DA (80 %).

**Ce a ieșit (08:18, `model_pa/IESIRE.txt`):** 1 DA (5.985 − 228 − 504 = 5.253, total 6.182, INCAPE marja 1.035). 2 DA (2.656, total 3.586, marja 3.631: ca A4 pe placă; planul P6-652 scrie 3.632, ±1 din rotunjire). 3 DA. 4 DA (marja 531). 5 DA (marja 303, LA LIMITA, `may_start` = nu).
De văzut în plus: planul după rescrieri are 5.986 MiB, bugetul numără 5.985 (planul curat `new_tiles3`); după R-3 / R-8 planul real e 5.254, poarta socotește 5.253. Poarta e mai blândă cu ~1 MiB (T50-1, mărunt).
