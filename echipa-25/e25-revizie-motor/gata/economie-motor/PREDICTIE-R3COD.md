# Predicția probei Z-5 pe codul R-3 al Cyber-GPU (`d52979c`), scrisă înaintea rulării

**e25-revizie-motor, sesiunea 20, 2026-12-25 00:34 (ora României).** SIMULARE pe procesor, forma MINI a testului lor
(`sim_c210_m2_p_comun.rs`, 3 straturi × 64, vocabular 16.384, lot 2 × 32), adunarea pe n = 4. Proba e un test al meu, rulat local
lângă testele lor (nu e trimis în depozitul lor). Eroarea din lista harnașamentului e `xent` vechi; ca să văd doar ce prinde `check` în
afară de câmpul 0x38, dau `xent` ca „tăcut” (argumentul `quiet`).

| Caz | Ce fac | Ce prezic | Cât de sigur |
|---|---|---|---|
| A | fereastra pusă exact la începutul lui `acc` (`Accum::new(&plan_R3, 4).acc`) | `with_dead_zones_out` o primește | 97 % |
| A | aceeași, apoi `check` pe listele celor 4 micro-loturi | refuz (un cuvânt = începutul lui `acc`) | 90 % |
| B | fereastra la capătul arenei VECHI (`base + bytes()` fără R-3), adică în mijlocul lui `acc` | `with_dead_zones_out` o primește | 97 % |
| B | aceeași, apoi `check` | **trece** (adunarea și optimizatorul numesc `acc` doar prin început) | 60 % |
| C | cel mai mare gol între cuvintele care cad în `acc` (în toate cele 4 liste) față de lungimea ferestrei | golul e mai mare decât fereastra (deci o fereastră poate sta în `acc` nevăzută) | 60 % |

Pragul: Z-5 rămâne deschis în cod dacă B sau C trece de `check`. Dacă A, B și C sunt toate refuzate, Z-5 e închis de `check`
pentru `acc` și scriu asta.
