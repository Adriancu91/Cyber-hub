# Predicția probei „Z-5 cu zonele comune” (sesiunea 22, 2026-12-25 ~02:45, scrisă înaintea oricărei rulări)

**Ce probez (SIMULARE pe procesor, doar gazda, nimic pe placă):** golul lăsat „probabil” în `ADUNARE4.md` §2 punctul 1. Pe Cyber-GPU
`d52979c`, lanțul de împachetare al lui T517, pe listele adunării, dar **cu zonele comune** cum le face OS-ul (`gpu_i14.rs` r. 19438-19475,
`49ad128`): toate lanțurile pe zonele și tabelele planului, fiecare A pe zona lui de lot, iar **A0 scrie în `g`, nu în `acc`** (`if j == 0 &&
!shared_on`); `acc = g` e o copie a motorului de copiere și `adunare:acc` / `adunare:final` sunt împachetate separat, deci niciuna nu intră în
`check` (citire de cod, de verificat încă o dată). Două forme: noaptea (12 × 768, lot 6, adunarea pe 4) și brațul B (16 × 768, lot 3, adunarea pe 8).

| # | Ce cred că iese | Încredere |
|---|---|---|
| C1 | 12 × 768, fereastra la începutul lui `acc`: primită de `with_dead_zones_out`; toate 4 lanțurile se împachetează și `check` TRECE | 80 % |
| C2 | 12 × 768, fereastra la `acc` + 1 MiB (cu totul în `acc`): la fel, totul trece | 85 % |
| C3 | 12 × 768, cazul B (capătul arenei vechi, = `acc` + 228 MiB): fereastra iese din `acc` în zonele de lot A, deci A0 e refuzat la împachetare | 70 % |
| C4 | 16 × 768 lot 3, adunarea pe 8: fereastra la începutul lui `acc` trece de tot (8 lanțuri) | 75 % |
| C5 | locurile „tăcute” (fereastră primită, toate lanțurile trec) acoperă cel puțin 140 MiB de adrese la 12 × 768 și cel puțin 280 MiB la 16 × 768 | 60 % |
| C6 | o verificare pe intervale (fereastra față de arenă, `acc`, zonele de lot A și zonele de după) refuză C1–C4 și primește fereastra departe (`GUARD` al lor) | 95 % |
| C7 | numerele: pe toate cazurile primite, listele cu fereastra în `acc` sunt cuvânt cu cuvânt cele cu fereastra departe, afară de adresa ferestrei (paza dispare, numerele rămân) | 80 % |

Pragul de „trece”: răspunsul lui `with_dead_zones_out`, al împachetării și al lui `check`, cuvânt cu cuvânt; nu-l schimb după rulare.
Ce nu acoperă: copiile lotului prin RAM, ce face OS-ul cu paginile ferestrei (nelegat încă), `--pas-atentie-fa` (Z-7).
