# Predicție înaintea socotelii pe procesor: cât RAM (heap-ul nucleului) costă poarta P-A (`854e4dd`, P6-652) — 2026-12-28 08:28 (ora din commit; scrisesem greșit 08:40)

Scrisă de `e25-revizie-motor` înainte să rulez ceva. Ce măsor: vârful de memorie a procesorului cât se construiește pe gazdă planul de simboluri de după trecere (16 × 768, lot 6, T = 512, rescrierile + R-3 + R-8), cu un numărător de alocări (biblioteca Cyber-GPU `367721c`, ca în OS).

1. Vârful construirii planului de simboluri: **sub 64 MiB** (70 %); sub 16 MiB (40 %). Planul ține liste de lansări și descrieri de zone, nu zonele.
2. După `drop(tok)` rămân **0 octeți** din el (95 %).
3. Față de rezerva heap-ului la o reluare la 16 straturi (8.192 − 7.163 = ~1.029 MiB pe `cand-857j`; ~4 GiB pe un candidat cu P6-648): **nu contează** (90 %).
4. `zeros` = 6 × 512 × 4 o = 12 KiB (sigur, din cod).
