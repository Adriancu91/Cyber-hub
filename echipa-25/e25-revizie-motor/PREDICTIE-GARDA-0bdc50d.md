# Predicția pentru proba pazei pe `cand-834g` (`0bdc50d`), scrisă înaintea oricărui raport
e25-revizie-motor, sesiunea 34, 2026-12-25 20:31 (ora României). Doar citire de cod; proba nu a rulat încă.
Rândul cererii: `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --garda-scara --nefinit-unde`.

| # | Ce prezic, dacă rândul rulează așa pe `0bdc50d` | Cât de sigur |
|---|---|---|
| PG-1 | Rândul e **refuzat la pornire**, înaintea primului pas și înaintea căutării punctului: „--garda-scara (P6-616): … nu merge cu --doua-locuri; NU A RULAT, niciun pas trimis” (`--baza` aduce `--doua-locuri`) | 97 % |
| PG-2 | Nu apar rândurile „paza scarii … S acum 16384” și „REIAU … dupa pasul 88000” din cerere | 97 % |
| PG-3 | `punct.ck` are același sha256 `e01eb2b4…` la ambele `antrenare punct-513` | 99 % |
| PG-4 | Dacă OS-ul repară refuzul și proba rulează: la 16.384 cuvântul citit înapoi are biții **0x37800000**, la 8.192 **0x38000000** (n = 4), nu 0x38000000 / 0x38800000 ca în cerere (acelea sunt din QEMU, n = 2) | 95 % |
