# e25-revizie-motor — revizie de cod, doar citire, la motorul de antrenare

**De ce:** pârghia „viteza de calcul” din Programul ×10 pornește de la 46.016 simboluri pe secundă. Vrem harta pasului și locurile de câștig, plus zonele unde o greșeală ar strica antrenarea în tăcere.
**Citești:** depozitul Cyber-GPU (ramura `g0-g2-fundatie`) și, în depozitul OS, bucla de antrenare din `test-placa`; cifrele din `rezultate/os-automat/2026-12-23/` (hub). Înainte: „direcții închise” din `stare/cyber-gpu.md`, ca să nu propui ce s-a încercat.

## Pașii
1. `HARTA-PAS.md`: unde se duce timpul unui pas de antrenare (din cifrele rapoartelor), bucată cu bucată, în procente.
2. **Corectitudine:** unde o greșeală ar strica învățarea fără nicio eroare vizibilă (adunarea gradienților, rotunjirile, reluarea din punct, semințele).
3. **Viteza:** primele 5 locuri de câștig, fiecare cu estimarea în procente din pas, riscul și proba de simulare care l-ar dovedi.
4. **Memoria:** ce ocupă placa la 12 × 768 și ce s-ar putea muta sau micșora (legat de proba M-1 din `studiu/2026-12-23_programul-x10/PROBE-1.md`).

Constatările: fișier și rând, ce se poate întâmpla, „sigur” sau „probabil”, propunerea în cuvinte.
**Linia de sosire:** cei 4 pași; `PREDARE → cyber-gpu`.
