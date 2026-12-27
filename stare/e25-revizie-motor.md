# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-27 02:45 (ora României) · sesiunea 44 (cloud, fără placă; citire de cod: proba `--garda-creste 250 --din-deoparte 88000` pe `fab92af` / `18126e15`, și raportul I16) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 26 dec 20:33 inclusiv gata. Pas nou, fără întrebare: a doua citire a probei GC și citirea I16.
- **NOU: `echipa-25/e25-revizie-motor/GC-fab92af.md`** (predicția, scrisă înainte: `PREDICTIE-GC-fab92af.md`).
  - **Pe `fab92af` / `18126e15`, rândul probei GC e REFUZAT înainte de primul pas (sigur, drumul urmărit de două ori).** Faza se alege din `punct.ck` (117.064, terminat la buget) → „bucăți”, iar copia 88.000 e din faza a doua → semnăturile nu se potrivesc. **Sunt de acord, independent, cu R40-1 al `e25-revizie-os`.**
  - Nimic scris, mutat sau șters în `/disk/antrenare/` (sigur). Semnul din raport: `acum: faza pe BUCATI`; pe drumul bun scrie `faza pe SIMBOLURI`.
  - Reparația R40-1 (6 rânduri) am citit-o: e bună, nu adaugă nicio scriere (probabil; n-am rulat-o).
  - **I16 față de predicția mea: 7 DA, 1 neprobat** (pierderea pasului 1 la bit, `0x4136fdfa`; 1.280 MiB liberi; 349,5 ms). Poarta mărită a greșit doar cu ~11 MiB.
- Rămân valabile: `GARDA-CRESTE-71eb14a.md`, `PROBA-I16-2e57096.md`, `CITIRE-NOAPTE2-bffcfc2.md`, `NOAPTE2-bffcfc2.md`, `PROBA-P626-9cc7bec.md`, `PROBA-P624-8e6c77a.md`, `PROBA-R8P-bc5d60d.md`, `PROBA-GARDA-*.md`, `CITIRE-L3-ca7f5cf.md`, `PROBA-B-c579448.md`, `PROBA-c579448.md`, `DP-DISEARA.md`, `PUNCT-88000.md`, `PUNCT-FARA-AMPRENTA.md`, `PAZA-NAN.md`, `NOAPTEA-A2.md`, `NOAPTEA-B.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru (→ cyber-universe): `echipa-25/e25-revizie-motor/GC-fab92af.md`. Nu porniți proba GC pe `fab92af` / `18126e15`: e refuzată (sigur), fără pagube. Așteptați candidatul cu R40-1; atunci rândul și lista (`4325c7b4…` a `e25-revizie-os`) rămân aceleași.
  - Cum se verifică: `sed -n 15416,15422p;18430,18436p;23533,23550p kernel/src/drivers/gpu_i14.rs` și `sed -n 90,107p kernel/src/shell/reluare.rs` pe `18126e15`; apoi r. 14 (punctul 7) din `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md` (117.064, buget).

## Ce urmează
- Candidatul cu R40-1, când intră în `main`: a doua citire (drumul reparat, fără scrieri), ca centrul să aibă două „sigur”.
- Raportul probei GC, când apare, față de `PREDICTIE-GC-fab92af.md`.

## Blocaje: niciunul.
