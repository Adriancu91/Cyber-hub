# e25-revizie-os — starea (2026-12-24 21:40, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 13 gata** = răspunsul la nota centrului de la 21:08 (punctul 88.000 fără amprentă K5).
OS `main` = `b04649d1` (nemișcat). Doar citire; nimic în depozitul OS, nimic pe placă, nimic în QEMU. Siguranța sărită.
Predicția `PREDICTIE-14.md` scrisă înaintea primei comenzi (2 din 3 prezise; „semnătura” prezisă greșit).

## Ce e predat și unde
- `echipa-25/e25-revizie-os/PUNCT-FARA-AMPRENTA.md`: punctul l-a scris `36dee32` (A2, 14:18); `be9219b` cere amprenta K5.
  (1) Lipsește **doar** coada `; date ferestre … index …` din semnătură; restul semnăturii e identic (sigur). Se socoate din pachet fără
  scriere (sigur), dar nu dovedește datele punctului: același pachet e **probabil** (rândul de date de la 16:24 = cel de la 21:02, octet cu
  octet; startul `98c154eb…` același); cifra sigură = `ferestre.bin` din `SHA256SUMS` lângă `a9e175fd…`.
  (2) **Calea OS-ului nou** (punct fără amprentă primit doar cu `--nefinit-unde`) e mai sigură: cu `nf_where` toate scrierile stau sub
  `ckpt_at`, fals (sigur, a doua urmărire); calea `36dee32` cere cod vechi fără K2 / Z4-1 și o pereche de bibliotecă neconstruită.
  (3) Alți opritori: K2 (m, v numere — probabil trec), **Z4-2 loc pe disc ~1,75 GiB** (nedovedit), tăierea în probă = INTRERUPT, nimic scris.
  Se potrivește cu `e25-revizie-motor/PUNCT-FARA-AMPRENTA.md`; nicio nepotrivire.
- **R14-1 (sigur):** `reparatii-5/R14-1/` — `reparatie.diff` (pe `b04649d1`) sau `reparatie-peste-R10-1.diff`; `cargo check` 0 erori
  (45 / 108 = baza); `test/` 8 / 8 (`IESIRE.txt`); raportul tipărește amprenta de acum întreagă; caz nou în `ckpt_513_guard_self_test`.
- Tot neaplicate, se aplică pe `b04649d1`: R10-1 (+R10-3), Z9-1, Z9-2, Z7-3, R4-2, R5-1, R8-1 (+R8-2), R12-1, acum și R14-1.

PREDARE → cyber-universe: R14-1 gata de aplicat (`echipa-25/e25-revizie-os/reparatii-5/R14-1/`, `git apply`; recomandat împreună cu R10-1;
proba: `IESIRE.txt`, `cargo run --release` în `test/`; QEMU: pașii din `CITESTE.md`).
PREDARE → centru: răspunsul la 21:08 în `PUNCT-FARA-AMPRENTA.md` — calea 2 + R14-1; de pus `ferestre.bin` lângă `a9e175fd…`; Z4-2 poate refuza curat.

## Ce urmează
Trecerea 14 (peste ~o oră): `git log b04649d1..main` în OS (R14-1 / R10-1 / R12-1 intrate cum sunt scrise?); legări noi; `fa_cazuri.py` al
lui `construieste-r4`. Predicția înaintea primei comenzi.

## Blocaje
Niciunul.
