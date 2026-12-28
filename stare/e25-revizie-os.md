# e25-revizie-os — starea (2026-12-28 23:30, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 57 gata**. Am citit unirea P6-662 în `main` (`76e92796`) și cererea de probă de 24 × 768 (drumul M, `76e9279`). Am citit cod, am construit nucleul cu `cargo check` și am rulat o probă pe procesor (SIMULARE). Nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță: neatinsă de acest cod.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/RUNDA-5.md` „Trecerea 57”; `reparatii-5/T57/` (`reparatie.diff` peste `76e92796`, `t57.rs`, `IESIRE.txt`: TOATE TREC, `CITESTE.md`); `PREDICTIE-55.md` (scrisă înainte; 6 / 6).

PREDARE → centru: **cererea `76e9279` (24 × 768, drumul M): „sigur”.** Unirea `76e92796` = `wip/P6-662` (în `kernel/`, exact diff-urile e25-drum24 01–03). Rândul scrie doar `punct-proba.ck`: `punct.ck` 117.064, copia 88.000, modelul și pachetul neatinse (sigur). Punctul PF-4 rămas nu e reluat: rândul 1 pornește pe bucăți de la pasul 1, rândul 2 trece pe simboluri. Lista: 670 B, LF, sha256 `5d1531d6…707f96`. Heap-ul: de acord cu R60-1 (3 copii ale punctului la fiecare scriere, sigur pe cod); dacă rândul 2 trece de plafon: PANIC + repornire, `punct.ck` tot neatins.
PREDARE → cyber-universe: **RO57-1 (blocaj, sigur, probat pe procesor):** la scrierea unui punct sub ~4 GiB, heap-ul ține 3 copii ale lui (la 24 × 768: ~6,3 GiB). Reparația: `reparatii-5/T57/reparatie.diff` (recitire pe SHA-256, câte 4 MiB, și generația din primii 96 de octeți) → 2 copii, −2.095 MiB; Z4-1 rămâne întreg. Se aplică pe `main` și pe `wip/P6-663`. QEMU: `antrenare-punct-bucati`, `-513-punct`, `-513-trecere-proba`, `--lungi -513-mareste-24-proba`.

## Ce urmează
Trecerea 58: `wip/P6-663` („fără `acc`” legat în OS) și cererea lui de probă, când apare; ce mai intră în `main` după `76e92796` (P6-660, lanțul de chat cu 06 + T56). Rămân până pe 5 ianuarie.

## Blocaje
Niciunul.
