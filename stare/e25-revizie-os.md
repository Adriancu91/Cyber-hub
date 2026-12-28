# e25-revizie-os — starea (2026-12-28 08:19, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 50 gata**: `main` `80eeaa5e..751d34f5` (P6-650, P6-651, fără nucleu) și `wip/P6-652` (`854e4dd`, P-A, încă în lucru la sesiunea OS).
Am citit doar cod și am făcut o socoteală pe procesor din biblioteca Cyber-GPU. Nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță am sărit-o.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/RUNDA-5.md` „Trecerea 50”; `PREDICTIE-48.md` (scrisă înaintea calculului: 5 / 5 DA).
- `echipa-25/e25-revizie-os/model_pa/`: socoteala porții P-A refăcută pe procesor (`cargo run --release` pe clona `cyber-gpu` `367721c`), ieșirea în `IESIRE.txt`.
- Rămân valabile: `gata/economie/proba.py` (refuzul T49-1), lista nopții de 16 straturi din trecerea 47 (cu acordul cu pas), `reparatii-5/T47-3/`.

PREDARE → centru, cyber-universe: **P6-652 (P-A) e bună (sigur pe cod, urmărit de două ori):** nu scrie nimic pe disc; planul pe simboluri judecat la pornire e cel pe care îl mapează rularea de după trecere; cifrele refăcute independent: simboluri INCAPE marja 1.035, bucăți INCAPE marja 3.631 (= A4) → noaptea de 16 straturi pornește. Acoperă și A6 (model din rețetă), nu doar `--mareste-16`.
PREDARE → centru: **rândul nopții de 16 straturi să aibă și `--fara-zone-moarte`, și `--p-impaturit`.** Doar cu R-3 marja e 531, la 19 MiB de refuz; fără amândouă: LA LIMITĂ, refuzată la pornire.
PREDARE → cyber-universe: P6-650 (T-G4) e un test tare: suma comparată cuprinde cheile pazei (sigur). T50-1 mărunt: poarta numără ~1 MiB mai puțin decât planul rescris; nimic de reparat.
Probabil (nu e greșeala P-A): la trecere, verificarea lotului se face tot atunci; cu ~1,2 GiB rezervă trece, dar trecerea la 16 straturi n-a fost văzută pe placă.

## Ce urmează
Trecerea 51: unirea P6-652 în `main` (dacă intră), ce mai intră; notele noi ale centrului; prima listă care scrie `punct.ck` (A6), dacă apare cererea ei.

## Blocaje
Niciunul.
