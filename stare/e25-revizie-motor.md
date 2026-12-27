# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-27 05:36 (ora României) · sesiunea 45 (cloud, fără placă; citire de cod: zerourile lui `acc` la pornire, din raportul I16) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 26 dec 20:33 inclusiv gata. Pas nou, fără întrebare: unde se duce primul pas al fiecărei rulări.
- **NOU: `echipa-25/e25-revizie-motor/ZERO-ACC.md`.**
  - **Primul pas al fiecărei rulări #513 cu adunare pierde ~66 s (12 × 768) / ~85 s (16 × 768)** scriind zerouri în zona `acc`, cuvânt cu cuvânt prin fereastra VRAM, fiecare citit înapoi (sigur: `gpu_i14.rs` r. 18780–18790 → `gpu_golden.rs` r. 164–180; 0,68 µs pe cuvânt la ambele forme, `-1307` și `-0025`).
  - **Zerourile sunt deja acolo** (sigur): urcarea arenei (513 ms) acoperă și `acc`, umplută cu zero (r. 16271–16277, 18709); cu `--zone-comune`, `acc = g` rescrie tot `acc` la fiecare pas (`grad_accum.rs` r. 320–338).
  - Câștig: ~1/6 din timpul plăcii la o probă scurtă; ~1 min pe noapte. **Ar face inutilă reparația ceasului P6-631** (ar rămâne ~22 de cuvinte de golit; probabil).
  - Riscul probabil mic; proba în SIMULARE / QEMU, cu rezultatul așteptat scris dinainte (§4).
- Rămân valabile: `GC-fab92af.md` (proba GC refuzată pe `fab92af` / `18126e15`, R40-1), `GARDA-CRESTE-71eb14a.md`, `PROBA-I16-2e57096.md`, `CITIRE-NOAPTE2-bffcfc2.md`, `NOAPTE2-bffcfc2.md`, `PROBA-P626-9cc7bec.md`, `PROBA-P624-8e6c77a.md`, `PROBA-R8P-bc5d60d.md`, `PROBA-GARDA-*.md`, `CITIRE-L3-ca7f5cf.md`, `PROBA-B-c579448.md`, `PROBA-c579448.md`, `DP-DISEARA.md`, `PUNCT-88000.md`, `PUNCT-FARA-AMPRENTA.md`, `PAZA-NAN.md`, `NOAPTEA-A2.md`, `NOAPTEA-B.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru (→ cyber-universe, → cyber-gpu): `echipa-25/e25-revizie-motor/ZERO-ACC.md` — scrierea zerourilor în `acc` la pornire e dublă și costă ~66 / ~85 s pe rulare; ea e și cauza diferenței de ceas P6-631. Nu schimbă nicio cifră a pasului.
  - Cum se verifică: `sed -n 18780,18790p;18705,18726p;16271,16277p kernel/src/drivers/gpu_i14.rs` și `sed -n 164,180p kernel/src/drivers/gpu_golden.rs` pe `18126e15`; cifrele din `-0025-randuri-513.txt` r. 284 și 505, `-1307.txt` r. 431.
PREDARE → centru (rămâne): nu porniți proba GC pe `fab92af` / `18126e15` (refuzată, sigur, fără pagube); așteptați candidatul cu R40-1 (`GC-fab92af.md`).

## Ce urmează
- Candidatul cu R40-1, când intră în `main`: a doua citire (drumul reparat, fără scrieri).
- Raportul probei GC, când apare, față de `PREDICTIE-GC-fab92af.md`.

## Blocaje: niciunul.
