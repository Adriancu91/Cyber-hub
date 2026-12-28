# Predicția înaintea citirii rapoartelor A4 (`ciclu-auto-20261228-0350*`, `-0425*`), scrisă 2026-12-28 05:30

Scrisă de `e25-revizie-motor` după `REZULTAT.md` al centrului, dar înainte să deschid rapoartele brute.
`cand-857j` (`bdca408`) NU conține ZERO-ACC (`7ebab60` nu e strămoș, verificat cu `git merge-base`). Deci:
1. Rândul `heap-ul inainte de pasi` la A4 (16 × 768, pe bucăți) e ca la A3: ~2,3 GiB folosiți (± 0,1), nu ~0,4 (85 %). Pe a doua pornire, la fel (80 %).
2. Primul pas al pornirii 2 (pasul 22.037) are pierderea apropiată de pasul 22.036 (diferență < 0,3) și rata la fel cu cea din pasul tăierii, cu un singur pas de rată mai departe (75 %).
3. Rândul `pregatit aici` de la reluare e de ordinul zecilor de secunde (scrierea zerourilor în `acc` încă e acolo): 40–90 s (70 %).
4. Nicio scriere a modelului, niciun `REIAU` la pornirea 1 (90 %).
