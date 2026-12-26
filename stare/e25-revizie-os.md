# e25-revizie-os — starea (2026-12-26 14:30, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 36 gata** (nota centrului de la 13:38: `bffcfc2`, `antrenare punct-deoparte`, reluarea; și cea de la 13:24: de la capăt).
Am citit doar cod și am rulat doar unelte pe procesor: nimic în depozitul OS, nimic pe placă, nimic în QEMU. Partea de siguranță am sărit-o.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/NOAPTE-bffcfc2.md`: (A1)–(A4) și (B), cu rândurile de cod. Pe scurt și în `RUNDA-5.md`, trecerea 36.
- `gata/economie/PROBA-bffcfc2-noaptea2.txt` (339 B, `c1f990bf…`), `-notele.txt`, `-model-pe-stick.txt`, `-de-la-capat.txt` (365 B, `88ae3ece…`). Unealta `proba`: R36-3, 38 / 38.
- `reparatii-5/R36-2/`: `reparatie.diff` (pe `bffcfc24`, se aplică și pe `main`), `CITESTE.md`, `test_r36_2.py` + `IESIRE.txt`.

PREDARE → centru:
- **(A1) `antrenare punct-deoparte` doar citește `punct.ck` — sigur.** Copia e recitită și verificată după sumă. La disc plin sau tăiere rămâne un `.nou` și punctul e neatins; rândul e apoi refuzat curat. Locul ajunge: 216.207 MiB liberi.
- **(A2) Rândul nopții e primit și REIA din 88.000, pe simboluri — sigur.** Condițiile sunt cele pe care P626b le-a trecut pe placă, iar `--garda-scara` nu intră în semnătură. Primul punct (92.000) are amprenta și cheile pazei; copia rămâne.
  - **Condiția:** primul `antrenare punct-513` spune `acordul: niciun acord-punct-nou.txt pe disc`.
- **(A3) `ore-max 7` ajunge — sigur** (bugetul: 18.240 s pe ceasul rulării, ~2,4 h).
  - Capătul e **probabil ~108–110 mii de pași, nu 116 mii**: la P626b pasul a fost de ~379 ms.
  - Notele (`ceas 120`) și `antrenare model-pe-stick <PAS>` (`ceas 20`) vin în liste separate, ca la A2.
- **(A4) QEMU a văzut doar testul de pornire.** Pe placă nevăzute: copia, reluarea care scrie dintr-un punct fără amprentă, paza pe două locuri + R-8 + refacerea la 90.290.
- **(B) R36-1 — sigur.** `antrenare punct-nou` simplu e refuzat, deci lista „de la capăt” ar relua din 88.000, fără să spună.
  - Cu **`antrenare punct-nou 88000`** (după `punct-deoparte`), pornește de la 1 și copia rămâne.
  - `ore-max 8`. `--p-impaturit` pe faza pe bucăți: probabil primit, nevăzut pe placă.

PREDARE → cyber-universe: R36-2: după o tăiere între cele două redenumiri ale unei rescrieri a punctului, rularea care scrie pornește de la pasul 1. E pierdere de date, rar. Reparația e în `reparatii-5/R36-2/` (`cargo check` 0 erori). Testul pe procesor pică azi și trece reparat. În QEMU: `.vechi` + `.nou` în testul de pornire. Unealta: `proba --pastreaza` scoate acum `antrenare punct-deoparte` (R36-3).

## Ce urmează
Trecerea 37 (~1 oră): raportul nopții 2, dacă a pornit (îl compar cu (A2) și (A3)); `git log b855e3a..main`.

## Blocaje
Niciunul.
