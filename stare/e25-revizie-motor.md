# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-26 20:33 (ora României) · sesiunea 42 (cloud, fără placă; citire de cod: proba I16 pe `2e57096`) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 26 dec 13:38 inclusiv gata. Pas nou, fără întrebare: citirea dinaintea probei I16.
- **NOU: `echipa-25/e25-revizie-motor/PROBA-I16-2e57096.md`** (predicția, scrisă înainte: `PREDICTIE-I16-2e57096.md`).
  - **Rândul I16 din cerere NU va rula pe discul de acum (sigur din cod; că pe disc e tot S230: probabil).** Are `--ferestre-pachet` fără `--faza-bucati`, iar S230 are faza pe bucăți. Refuzul vine înaintea măririi (`gpu_i14.rs:15715` → `antrenare_mini.rs:1462`), ca la DP pe 24 dec. Nu strică nimic, dar pierde ~10 min de placă. QEMU nu l-a prins: în SIMULARE ferestrele nu trec prin verificarea rețetei.
  - `--faza-bucati` nu e o ieșire: `--mareste-16` refuză faza pe bucăți (`15774`). **Calea bună: același rând fără `--ferestre-pachet`**, primit de formă (testul de sine P6-632), cum au rulat R8P și proba din 25 dec 11:35.
  - **Nimic în `punct-513/` sau în `deoparte/`** nu e atins, cu sau fără cuvânt: fără `--punct-513` punctele sunt oprite, iar `recover`-ul nou (P6-630) stă sub ele. Sigur.
  - `antrenare model-pe-stick 117064` scrie doar în `/usb/kgr-din-os/` (sigur). Poate merge în aceeași pornire, la capăt.
  - Bonus DP-1: toate rândurile de 12 straturi cu `--start-pachet` fără ferestre au dat la pasul 1 aceeași pierdere, 11.437006 (`0x4136fdfa`). Dacă rândul mărit dă aceiași biți, „aceeași funcție” e dovedită pe placă (probabil).
- Rămân valabile: `CITIRE-NOAPTE2-bffcfc2.md`, `NOAPTE2-bffcfc2.md`, `PROBA-P626-9cc7bec.md`, `PROBA-P624-8e6c77a.md`, `PROBA-R8P-bc5d60d.md`, `PROBA-GARDA-*.md`, `CITIRE-L3-ca7f5cf.md`, `PROBA-B-c579448.md`, `PROBA-c579448.md`, `DP-DISEARA.md`, `PUNCT-88000.md`, `PUNCT-FARA-AMPRENTA.md`, `PAZA-NAN.md`, `NOAPTEA-A2.md`, `NOAPTEA-B.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru (→ cyber-universe): `echipa-25/e25-revizie-motor/PROBA-I16-2e57096.md`. Rândul I16 îndreptat (fără `--ferestre-pachet`) și lista: `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul · `antrenare punct-513` [· `antrenare model-pe-stick 117064`], pe un candidat cu `2e57096`.
  - Cum se verifică: `grep -n "are faza pe bucati" kernel/src/shell/antrenare_mini.rs` și `sed -n 15710,15735p kernel/src/drivers/gpu_i14.rs` pe `2e57096`, apoi rândul `--ferestre-pachet` din `rezultate/2026-12-24-workstation-dp/REZULTAT.md`.

## Ce urmează
- Raportul I16, când apare, față de `PREDICTIE-I16-2e57096.md`.
- Raportul listei cu modelul pe stick, dacă centrul îl vrea citit.

## Blocaje: niciunul.
