# Predicția rundei a cincea, trecerea 4 (24 dec 2026, 12:32, înainte de orice citire a diff-urilor)

OS `main` s-a mișcat: `d6a92c82..4022d32b` = P6-602 (`ca2d9466`, `--adunare-loturi-8`: L3 + L4 la 8), P6-603 (`dbf5ae46`, reparația R4-1),
documente (`4022d32b`). Legările integratorului: neschimbate de la trecerea 3.

Ce cred că iese:
1. R4-1 a intrat neschimbat (commitul spune „pusă neschimbată”): `git diff` față de `reparatii-4/R4-1/reparatie.diff` = doar teste în plus. 80 %.
2. P6-602: cel puțin un loc unde `acc_n` e încă tratat ca „2 sau 4” (o împărțire, o etichetă, un `match` cu `_`) și dă la 8 o cifră sau un text greșit. 60 %.
   O greșeală cu pierdere de date sau cu oprirea nopții: 20 %.
3. R5-1 (eticheta „(a)” la adunarea 2) rămâne neatinsă de P6-602 sau se rezolvă pe jumătate. 50 %.
4. Z9-1, Z9-2, Z7-3, R4-2 tot neaplicate. 90 %.
5. L2 (forma din rețetă) și L5 (poarta de memorie) tot lipsă. 90 %.

Adăugat 12:32, înainte de rularea verificărilor pe procesor (`reparatii-5/verificari-602/`):
6. Ferestrele lui 3 × 8 (formula `window_starts_513` + `Loturi513::micro`) = cele ale lui Kronos 12 × 2, aceleași 24 pe pas, în aceeași ordine. 95 %.
7. Paginile de înregistrări ale unui pas (`n_parts_rec`) ajung la 8 micro-loturi cu zonele comune (nevoia ≤ ce se rezervă). 80 %.
8. Limita rândurilor în așteptare a jurnalului (`step_routine_513`) nu se taie la 8. 90 %.
