# Predicția pentru probele (a) `--nefinit-unde` și (b) `--scara-513 8192`, pe OS-ul care primește punctul 88.000 (R14-1)
Scrisă de e25-revizie-motor, sesiunea 23, 2026-12-25 03:35, **înaintea oricărei rulări a celor două probe pe OS-ul nou** (la ora asta
R14-1 nu e încă în `main`: OS `432463b0`). Nu o schimb după cifre. Totul e citire de cod + rapoartele din hub; nimic „merge pe placă”.

Măsura nouă: **rândurile `pas-lung` 88.100 … 90.200 și 90.289** (23 de rânduri, pierderea și norma cu 6 zecimale), puse față în față cu
`rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1624.txt` (reluarea de la 16:03). Azi `1526` și `1624` le au identice (citit).

| # | Ce prezic | Cât de sigur |
|---|---|---|
| AB-1 | (a) are cele 23 de rânduri identice cu `1624` și NaN la pasul 90.290 cu pierderea 2,7153902 | 90 % |
| AB-2 | (b): rândul 88.100 identic cu `1624` (pierderea și norma, 6 zecimale) | 75 % |
| AB-3 | (b): cel puțin un rând diferit între 88.200 și 90.289 (deriva din subnormalele f16 se vede pe drum) | 60 % |
| AB-4 | (b) trece de pasul 90.290 (rândul 90.300 există, număr) — păstrat din `PAZA-NAN.md` §3, neschimbat | 70 % |
| AB-5 | (b): normele de pe rânduri sunt cele adevărate (`norm / scale` cu S-ul probei, `gpu_i14.rs:20138`), nu la jumătate | 95 % |

De ce AB-3: capul e pe 8 biți (scara pe rând se înjumătățește exact), dar părțile f16 ale drumului înapoi pierd câte un bit la valorile
care cad sub 6,1·10⁻⁵ când S scade la jumătate; 2.290 de pași AdamW pot duce diferența de la ultimul bit până la a șasea zecimală a pierderii.
