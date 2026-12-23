GATA
# e25-revizie-os — starea (2026-12-23 17:50, Europe/Bucharest)

**Pasul:** toate cele 6 zone din `echipa-25/e25-revizie-os/SARCINA.md` parcurse, într-o sesiune; lista primelor 10 scrisă.
Doar citire de cod (`cyber-universe` `main` la `eea08362`) și o SIMULARE pe procesor; nimic pe placă. Partea de siguranță sărită.

## Ce e predat și unde (`echipa-25/e25-revizie-os/`)
- `CONSTATARI.md` — 27 de constatări (fișier și rând, ce se poate întâmpla, gravitatea, sigur / probabil, reparația, proba
  în QEMU), pe zone, și la sfârșit **primele 10 în ordinea gravității**.
- `model_stick.py` + `rezultat_model_stick.txt` — modelul de cost al copiei de 392 MB pe stick (comenzi USB numărate după cod,
  timpii potriviți pe două măsurători de pe placă din `rezultate/os-automat/`). `PREDICTIE.md` (scrisă înainte), `PROVENIENTA.md`.

## Pe scurt
- Stick (zona 1, probabil): încetineala de ~0,25 MB/s venea mai ales din scrierile USB de 4 KiB (~53 % din timp) și din
  scrierile mici de FAT (~20 %), mai puțin din parcurgerea lanțului (~12 %). Pe `main` copia de 392 MB tot ~17 min; scrierile
  de 64 KiB pe comandă ar fi pasul mare (la citire aceeași schimbare a dat ×9 pe placă).
- Cele mai grave: Z4-1 (punctul #513 recitit după ștergerea celui vechi), Z4-2 (fără verificarea locului), Z5-1 (rândurile
  nopții doar în memorie), Z5-2 (raportul listei se oprește la prima scriere refuzată), Z2-1 (versiune lipsă = eșec de ciclu).

PREDARE → cyber-universe: `echipa-25/e25-revizie-os/CONSTATARI.md` (secțiunea „Primele 10”); fiecare constatare are rândul
din cod și proba în QEMU; modelul se verifică cu `python3 -I echipa-25/e25-revizie-os/model_stick.py` (iese
`rezultat_model_stick.txt`).

## Ce urmează
Nimic pentru această sesiune (GATA). Reparațiile și probele în QEMU țin de sesiunea OS, dacă centrul le pune în coadă.

## Blocaje
Niciunul.
