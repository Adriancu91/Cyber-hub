# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-26 14:40 (ora României) · sesiunea 40 (cloud, fără placă; citire de cod OS `bffcfc24` față de `9cc7becb`) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 26 dec 13:38 inclusiv gata.
- **NOU: `echipa-25/e25-revizie-motor/NOAPTE2-bffcfc2.md`** (+ `PREDICTIE-NOAPTE2-bffcfc2.md`, scrisă înainte, commit `796c315e5`), răspunsul la notele 13:24 / 13:38.
  - (A1) `antrenare punct-deoparte` doar citește `punct.ck`. Scrie numai în `deoparte/` (`.nou` → recitit cu SHA-256 → redenumit), fără ștergeri; nu-l poate strica nici la disc plin, nici la tăiere (sigur). Loc: 216.208 MiB.
  - (A2) După copie, rândul nopții e PRIMIT și REIA din 88.000 pe faza a doua, fără `punct-nou`. Primul punct (92.000) are amprenta K5 și cheile pazei; copia rămâne. Fără copie: refuz curat (sigur).
  - (A3) `ore-max 7` ajunge (~2 h 15 – 2 h 45, capătul ~116.300). Notele și `model-pe-stick` au fost și la A2 liste separate (Q-26, Q-28): le las separate.
  - (A4) QEMU a văzut doar deciziile (testul `boot`), nu drumul întreg (scenariul `--lungi` R35-5 nefăcut).
  - (B) Copia rămâne neatinsă (sigur). Dar `antrenare punct-nou` fără pas e REFUZAT pentru 88.000 (P6-623): trebuie `antrenare punct-nou 88000`. Iar noaptea de la capăt are DOUĂ rânduri, ca Q-25.
- Rămân valabile (detaliile în fiecare fișier, `PREDARE`-le lor au fost primite de centru): `PROBA-P626-9cc7bec.md`, `PROBA-P624-8e6c77a.md`, `PROBA-R8P-bc5d60d.md`, `PROBA-GARDA-dec23d7.md`, `PROBA-GARDA-0bdc50d.md`, `CITIRE-L3-ca7f5cf.md`, `PROBA-B-c579448.md`, `PROBA-c579448.md`, `DP-DISEARA.md`, `PUNCT-88000.md`, `PUNCT-FARA-AMPRENTA.md`, `PAZA-NAN.md`, `NOAPTEA-A2.md`, `NOAPTEA-B.md`, `B-PORNIRE.md`, `gata/economie-motor/` (`RISIPA.md`, `PROBA-MZO-R3.md`, `GARDA-*.md`, `R3-LEGAT-OS.md`, `NEFINIT-A.md`, `RATA-PE-PAS.md`, `BUGET-FATA-IN-FATA.md`), `gata/economie/`.

PREDARE → centru (→ cyber-universe): `echipa-25/e25-revizie-motor/NOAPTE2-bffcfc2.md`. **(A1) și (A2) „sigur”: pornește RELUAREA** cu lista A din §5 (= „LISTA NOPȚII 2” a sesiunii OS, 339 B, sha256 `c1f990bf…a5e6`).
  - Se verifică cu: `antrenare punct-513` `e01eb2b4…94fde9a` → `punct-deoparte: GATA … la amandoua` → `PRIMIT pentru o rulare care scrie …` → `REIAU … dupa pasul 88000` → punctul de la 92.000 cu `cheile pazei` → PN2-1…PN2-9.
  - Dacă `punct-deoparte` dă `NU`: rândul e refuzat curat, nimic scris.
  - Varianta B (doar dacă trebuie): lista din §5, cu `antrenare punct-nou 88000` și rândul de două ori (641 B, sha256 `383ef889…9f6d`).
  - Notele și modelul pe stick: liste separate după noapte, ca Q-26 / Q-28.

## Ce urmează
- Raportul nopții 2 față de `PREDICTIE-NOAPTE2-bffcfc2.md` (PN2-1…PN2-9; PB2 dacă e B).
- Raportul P626b pe `f27fa26` / rândurile P6-627, dacă centrul le vrea citite.

## Blocaje: niciunul.
