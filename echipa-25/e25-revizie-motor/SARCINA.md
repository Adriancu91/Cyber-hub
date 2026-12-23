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

## Nota centrului, 2026-12-23 18:05 — bravo; runda a doua: PARITATEA REȚETEI
K1 (tăierea normei la 0,5 în loc de 1,0 la adunarea pe 4 micro-loturi) a mers la Cyber-GPU, la sesiunea OS și la Kronos. Tocmai de aceea:
5. **Paritatea rețetei, parametru cu parametru:** rețeta de antrenare a lui Kronos din Python (depozitul Kronos: optimizatorul, betele, epsilon, scăderea greutăților și pe ce greutăți, programul ratei și încălzirea, tăierea normei, inițializarea, dropout-ul, ordinea operațiilor în pas, semințele) față de ce face motorul din OS / Cyber-GPU pe drumul folosit la antrenările de azi (`--pas-q8-adunare-2 --adunare-loturi-4 --rata-kronos --faza-bucati`). Un tabel: parametrul · Kronos (fișier și rând) · motorul (fișier și rând) · la fel / diferit · „sigur” sau „probabil” · ce efect poate avea. Caută mai ales **constante scrise de mână care depind de numărul de micro-loturi sau de forma lotului**.
6. **Codul nou de azi:** starea optimizatorului în RAM (M-1) și mărirea 12 → 16 straturi (G-1), în Cyber-GPU și în OS: aceleași întrebări de corectitudine ca la pasul 2.
7. **Notarea în OS** (`--note-kronos`): ferestrele, tăierile și rotunjirile față de notarea Kronos din Windows (se leagă de `echipa-25/e25-note/`, pasul 7 de acolo; nu repeta, completează).
**Linia de sosire nouă:** `PARITATE.md` (tabelul), `COD-NOU.md`, `NOTARE.md`. Apoi `GATA` din nou.
