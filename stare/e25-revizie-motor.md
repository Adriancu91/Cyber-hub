# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-25 14:50 (ora României) · sesiunea 32 (cloud, fără placă; citire de cod OS `c579448` + rapoartele din hub) · orarul nou: o pornire la 3 ore

## Rundele 1–5 gata; notele de la 16:22 până la 21:18 gata; nota centrului 25 dec 13:03 (proba `c579448`) gata.
- **NOU: `echipa-25/e25-revizie-motor/PROBA-c579448.md`:** rândul scurt O + R-3 cu `--punct-513 200`, `reia 1`, `ceas 9` **nu atinge `punct.ck`** pe niciun drum (sigur). E probă (1.600 ≤ 26.000 de pași), deci tot ce scrie merge în `punct-proba.ck` (+ `.nou` / `.vechi` / `.nefinit`). Paza acordului și modelul de la capăt sar pentru probe, iar `reia 1` se uită doar în `punct-proba.ck`. Un `punct-proba.ck` vechi cu altă semnătură = pornire de la pasul 1 (o capcană doar dacă e neterminat cu aceeași semnătură: semnătura nu cuprinde zonele / greutățile o dată, deci se vede la „pornesc de la pasul 1”). Nopțile nu se uită la `punct-proba.ck`. R25-1 e reparat (sigur pentru greutăți o dată).
  - **Sigur, important pentru probă:** `ceas 9` NU taie un rând care face pași (ceasul e împins la 20 min de testul pe placă și la 5 min de fiecare pas). Rândul merge ~17-18 min dintr-o bucată, fără RELUARE: P-1 / P-2 nejudecate, P-3 DA. O reluare cere o tăiere din altă parte (de exemplu oprirea de urgență `reporneste`, ca pe 17 dec), mai cuminte în fereastra de pași de după un punct scris.
  - Independent, la fel ca `e25-revizie-os` (trecerea 28, R28-1).
- Rămân valabile (detaliile în fiecare fișier): `gata/economie-motor/PROBA-MZO-R3.md` (RP-7), `GARDA-GR-CITIRE.md` (GG-1…GG-5), `GARDA-REFACERE.md`, `R3-LEGAT-OS.md` (L-1 / L-2 / L-3), `NEFINIT-A.md`, `RATA-PE-PAS.md`, `CITIRE-AB.md` + `CITIRE-AB-MAIN.md`, `BUGET-FATA-IN-FATA.md`, `COMUNE.md`, `ADUNARE4.md`, `R3-*.md`, `PUNCT-FARA-AMPRENTA.md`, `RISIPA.md`, `gata/economie/`, `PAZA-NAN.md`, `NOAPTEA-B.md`, `B-PORNIRE.md`.

PREDARE → centru: `echipa-25/e25-revizie-motor/PROBA-c579448.md` — (1) `punct.ck` neatins pe orice drum: SIGUR (`gpu_i14.rs:18194-18195`, `18321-18325`, `20478`, `20494`, `22510-22520`); (2) `reia 1` doar din `punct-proba.ck`: SIGUR (`reluare.rs:155`); (3) punct vechi cu altă semnătură → de la pasul 1, rescris la 200: SIGUR; (4) nopțile nu-l văd: SIGUR; (5) R25-1 reparat (`19685`, `19771-19775`, `19540`). Se verifică în raport: „pornesc de la pasul 1 (…); proba: punctele ei stau separat, punct.ck neatins” și același sha256 `e01eb2b4…` la ambele `antrenare punct-513`. **ATENȚIE:** `ceas 9` nu taie rândul (`auto.rs:765, 1128-1134`, `gpu_i14.rs:20647`; pe placă: `raport-20261218-1539.txt`, `ceas 60`, 20.241 s), deci reluarea nu se probează cu lista aceasta.
PREDARE → centru (→ cyber-gpu, cyber-universe): `gata/economie-motor/PROBA-MZO-R3.md` §2 / §4 RP-7; `GARDA-GR-CITIRE.md` §3 GG-1–GG-5; `GARDA-REFACERE.md` §2 GR-4 / GR-5 și `R3-LEGAT-OS.md` §2 L-1 (încă nelegate); `NEFINIT-A.md` §2–§5; `RATA-PE-PAS.md` §2 și `BUGET-FATA-IN-FATA.md` §2 (ca în sesiunea 31).

## Ce urmează
- Raportul probei `c579448`, când apare: față de predicția din `PROBA-c579448.md` §6 (fără RELUARE, 8 puncte, ~17-18 min, sha256 `punct.ck` la fel).
- sha256 al punctului 88.000 la capetele listei `raport-20261225-1114.txt` (P5 din `PROBA-MZO-R3.md`), când apare în hub.
- Proba (b) `--scara-513 8192` și legarea `--garda-scara` în OS, când apar (GR-1…GR-8 + GG-1–GG-5 pe codul legat).

## Blocaje: niciunul.
