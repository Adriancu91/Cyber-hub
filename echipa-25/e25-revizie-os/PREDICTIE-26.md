# Predicția trecerii 26 — scrisă 2026-12-25 10:31, înaintea citirii codului
OS `main` s-a mișcat: `017a301b` → `738dd068` (P6-614: reparațiile R5-1, R8-1, R8-2, R16-1 în `a13e5d7a`; cele 12 legări + proba QEMU R16-1 în `722c0343`).
- P1. `a13e5d7a` = cele patru diffuri ale mele, la octet (arborele lui `017a301b` + `git apply` în ordine = arborele lui `a13e5d7a`). **85 %.**
- P2. `722c0343` = `aplica-toate.sh` pe `a13e5d7a` + proba QEMU R16-1, plus doar schimbarea din testul `-513-start` și docs; nicio altă linie de nucleu. **70 %.**
- P3. R25-1 (`reparatii-5/R25-1/reparatie.diff`) se aplică pe `738dd068` fără conflict și `cargo check` dă 0 erori, avertismentele = baza. **80 %.**
- P4. R22-3 și R24-2 (opționale) încă se aplică pe `738dd068`. **75 %.**
- P5. Testul `-513-start` schimbat de sesiunea OS e corect față de R8-1 (rândul formei din rețetă scris înaintea ratei, cum face codul reparat). **80 %.**
- P6. Raportul probei Z / Z-R3 (`cand-834e`) nu e încă în hub. **60 %.**
