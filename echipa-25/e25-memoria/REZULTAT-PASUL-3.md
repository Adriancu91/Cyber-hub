# Pasul 3 — memoria la generare (argmax, simbol cu simbol): rezultatul

`e25-memoria`, 24 dec 2026, ~10:50. **SIMULARE pe procesorul containerului** (2 nuclee). Fără prag (SARCINA: doar cifre). Predicția: `PREDICTIE-PASUL-3.md`. Cifrele brute: `rezultate/pasul3/gen-v16384.json`, `gen-v4096.json`. Codul: `cod/gen3.py` + legătura C `numarari/legatura/` (ctypes, fără copierea tabelului).

**Cum:** B0 sămânța 1 de la SIM-M1, T1 (numărat pe A), α = 4 și λ = 0,4 (aleși pe reglaj în SIM-M1). 20 de răspunsuri × 96 de simboluri generate cu argmax, pornind de la 32 de simboluri din probă. Brațele (doar model / cu memoria / iar doar model) **pe rând la fiecare răspuns**. Modelul mic n-are cache: la fiecare simbol citește din nou fereastra (≤ 128).

**Notă cinstită:** prima rulare a făcut brațele unul după altul și viteza mașinii din cloud s-a schimbat pe drum (zgomot 22–25 % între cele două brațe „doar model”). Am schimbat programul (brațele pe rând, la fiecare răspuns) și am rulat din nou; cifrele de mai jos sunt din a doua rulare (zgomot 0,3–0,5 %).

| | V = 4.096 | V = 16.384 |
|---|---|---|
| Doar modelul: simboluri pe secundă (2 rulări) | 136,3 / 135,9 | 101,7 / 101,2 |
| Cu memoria: simboluri pe secundă | 136,1 | 97,6 |
| **Pierderea de viteză** (cap la cap) | **~0 %** (sub zgomotul de 0,3 %) | **3,9 %** (zgomot 0,5 %) |
| Timpul memoriei pe simbol: tabelul (distribuția întreagă) + amestec și argmax | 101 + 30 µs | 192 + 57 µs |
| Partea memoriei din timpul pe simbol | 1,8 % | 2,4 % |
| Modelul pe simbol | ~7,3 ms | ~9,9 ms |
| **RAM în plus** | **92 MB** = fișierul T1 (94,2 MB pe disc) + 0,15 MB la deschidere | **91 MB** (93,4 MB pe disc) + 0,15 MB |
| Deschiderea cu verificarea SHA-256 | 0,36–0,65 s | 0,35–0,44 s |
| Simboluri generate diferite față de modelul singur | 1.878 din 1.920 | 1.859 din 1.920 |

- Tabelul chemat din Python costă ~2 × cât în Rust curat (pasul 1: 33 µs la 4.096, 84 µs la 16.384): restul e chemarea prin ctypes și pregătirea contextului în NumPy.
- Cu memoria, răspunsurile se despart de ale modelului singur aproape imediat (primul simbol diferit: între 0 și 7, de obicei 0 sau 1): cu λ = 0,4 memoria schimbă des alegerea argmax. **Nu am măsurat dacă răspunsurile sunt mai bune** — doar viteza și RAM-ul.
- Doar modelul, rulat de două ori: aceleași simboluri (generarea e deterministă). Cu λ = 0 brațul nu atinge deloc tabelul (prin construcție).

## Predicția față de ce a ieșit
| | Credeam | A ieșit |
|---|---|---|
| ms pe simbol, doar modelul (16.384) | 4 … 10 | ~9,9 |
| µs tabel la 16.384 | ~90 + ~20 | ~192 (chemarea din Python costă mai mult) |
| pierderea de viteză | 1 … 4 % | 0 % (4.096) și 3,9 % (16.384) |
| RAM | cât fișierul, nimic la deschidere | da: ~92 MB, 0,15 MB la deschidere |

## Ce nu spune pasul acesta
- La Kronos (98 M parametri, fereastră 512, pe placă) un simbol costă altfel; **proporția de aici nu se mută acolo** fără măsurătoare. Partea memoriei e fixă (~0,1–0,25 ms pe procesor), deci cu un model mai lent proporția scade, cu unul mai rapid (pe placă) crește.
- RAM-ul crește cu textul numărat (~36–46 octeți pe simbol, `REZULTAT-PASUL-1.md`): pentru textul mare trebuie un format mai strâns.
- Nimic despre calitatea răspunsurilor.
