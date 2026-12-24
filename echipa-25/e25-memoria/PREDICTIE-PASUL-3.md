# Pasul 3 (memoria la generare) — ce cred că iese, scris înaintea rulării

`e25-memoria`, 24 dec 2026, ~08:45. Fără prag (SARCINA: „doar cifre”). SIMULARE pe procesor (2 nuclee).

**Cum se măsoară** (`cod/gen3.py`): modelul B0 4 × 256 (sămânța 1, de la SIM-M1), T1 (numărat pe A), α și λ aleși pe reglaj în SIM-M1. 20 de răspunsuri, fiecare pornit de la 32 de simboluri din probă, 96 de simboluri generate cu argmax. Modelul n-are memorie a pașilor (fără cache): la fiecare simbol citește din nou fereastra (≤ 128). Brațele: doar model, cu memoria, iar doar model (pentru zgomot). Tabelul e chemat din Python prin legătura C (`numarari/legatura`, ctypes), fără copierea octeților.

| | Cred că iese |
|---|---|
| ms pe simbol, doar modelul (V = 16.384) | 4 … 10 ms |
| µs pe simbol pentru tabel (distribuția întreagă) la 16.384 | ~90 µs (ca la pasul 1) + ~20 µs chemarea din Python |
| pierderea de viteză cu memoria | 1 … 4 % |
| RAM în plus | cât fișierul tabelului (~93 MB la 16.384, T1 pe tot A), nimic la deschidere |
| cu λ = 0 | aceleași simboluri ca modelul singur (prin construcție) |
