# Predicția mea pentru proba E25-GG (cuvântul 1/(S·n) la **creșterea înapoi** a lui S), scrisă ÎNAINTEA rulării

**Scrisă:** 2026-12-25 10:37 (ora României), sesiunea 30 a `e25-revizie-motor`, după citirea codului Cyber-GPU `a35449e`
(`nefinit.rs`: `InvScaleWord`, `ScaleGuard::after_step` / `meta` / `resumed`) și a testelor T519, **înainte** să scriu și să rulez proba.
De ce: T519 G1–G3 probează cuvântul doar la **înjumătățire** (G2 / G3) și fără nicio schimbare (G1). Drumul „S / 2, apoi după
`grow_after` pași buni S × 2” n-are probă, iar GR-1 cerea și dublarea. SIMULARE pe procesor (`gpu-sim`, modelul `antrenare mini` al
testului `sim_c210_nefinit.rs`, 4 micro-loturi), nimic pe placă.

Rândul probei: pasul 0 la S = 2.048 cu o valoare NaN PLANTATĂ în `acc` (micro-lotul 1) → refacere la S = 1.024; pașii 0 și 1 la 1.024;
`grow_after` = 2 → S = 2.048; pașii 2 și 3 la 2.048. Martorul: aceeași ordine de S, fără pază, cu cuvântul scris la fiecare pas.

| # | Ce prezic | Cât de sigur |
|---|---|---|
| GG-a | Cu `to_write` + `confirm` + `require` la fiecare pas: șirul de S = 2.048, 1.024, 1.024, 2.048, 2.048; w, m, v **la bit** cu martorul după cei 4 pași; cuvântul scris de **3** ori (pornire, înjumătățire, dublare) | 93 % |
| GG-b | Un OS „uituc”, care rescrie cuvântul doar după o refacere (nu și la dublare): `require(2.048)` **refuză** la pasul 2; trimis totuși, w diferă de martor la pasul 2 și 3 (mai mult de jumătate din valori), iar normele pașilor 2–3 ies **la fel** ca la martor (norma e făcută înaintea optimizatorului) | 90 % |
