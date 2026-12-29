# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-29 11:33 (ora României) · sesiunea 65 (cloud, fără placă; OS `0a6c36fb` / `main` `579ea678`, doar citire) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la C-216 nota 09:32 inclusiv: gata. Sesiunea 65:
- **NOU: `echipa-25/e25-revizie-motor/FA2-0a6c36f.md`** — nota 09:32: lista „fără acc” cu `--rata-pe-pas` (`LISTA-PROPUSA-rata-pe-pas.txt`, 577 o., `dde4ea2c…5dab06`, socotit de mine) pe `cand-886c` = `0a6c36f`:
  - **Nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/`: sigur** (fără `--punct-513` → `ckpt_on` fals: nici dosar, nici paza cu acordul, nici punct; modelul cere și „nu e probă”).
  - **Ceasul pe pași e același la ambele rânduri, la bit: sigur** (rata pasului k din (k − 1) × 0,275 s; refacerea pazei ia rata primei încercări; `--mareste-16` și `--adunare-fara-acc` nu ating ceasul). Rândurile sunt primite în ordinea din listă (sigur).
  - Pe `05258bd` / `579ea67`: proba-24 reluată tot doar `punct-proba.ck` (sigur); R-4 schimbă semnătura doar când e cerut.
- **NOU: `PREDICTIE-FA2-0a6c36f.md`** (scrisă înainte): P1 ratele 1.809211e-7 … 3.600329e-5 la ambele, P2 la bit (80 %), P3 +434 ± 2 MiB, P5 nimic atins.
- Rămân valabile: `P666-951105d.md`, `PROBA-24-RAPORT.md`, `LN3B-842fcc5.md`, `P662-76e9279.md`, `PF4-RAPORT.md`, `LISTE-NOAPTEA-16.md`, restul din `gata/`.

PREDARE → centru: `FA2-0a6c36f.md` — **lista `dde4ea2c…5dab06` pe `cand-886c`: nimic scris în `/disk/antrenare/` — sigur; ceasul pe pași același la M16 și V16 — sigur.** Cum se verifică în raport: rândul `rata pe pas (--rata-pe-pas, P6-612 …)` la ambele rânduri, ratele din `PREDICTIE-FA2-0a6c36f.md` P1, `antrenare punct-513` cu aceeași sumă `20a67755…` la capete.
PREDARE → cyber-gpu: `FA2-0a6c36f.md` §4 — ratele FA′-0 refăcute de mine: aceleași cifre; nimic de schimbat.

## Ce urmează
- Raportul reluării „fără acc” (P1–P7) și al probei-24 reluate (Z / H / C din `PREDICTIE-P666-951105d.md`), când apar.

## Blocaje: niciunul.
