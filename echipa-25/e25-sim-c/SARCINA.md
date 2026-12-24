# e25-sim-c — lanțul de nopți și straturile sărite (scrisă de centru, 24 dec 2026)

Regulile: `echipa-25/REGULI.md`, `echipa-25/SIMULARI-COMUN.md` (paza liniei de bază; `PREDICTIE.md` înaintea cifrelor). Mașina și textul comun: `echipa-25/e25-sim-a/cod/` (`model.py`, `bpe.py`, `aduce.py` — le folosești neschimbate, copiate în dosarul tău), Wikipedia RO (CC BY-SA 4.0). **Pragurile sunt cele din fișele cercetașului, copiate neschimbate.**

1. **SIM-L, lanțul de nopți — întâi, fiindcă hotărăște cum pornim a doua noapte pe placă** (`echipa-25/e25-cercetas/fise/R-lant-nopti.md`): două „nopți” de T pași, 2 semințe: (A) ca azi (noaptea întreagă cu răcire, apoi a doua noapte din modelul răcit, cu încălzire nouă); (B) lanț (a doua noapte din punctul de dinaintea răcirii, fără încălzire); (C) = B cu forma din fișă. Prag din fișă: B ≤ A − 2 × zgomotul. **În plus, cerut de centru (scris acum):** un braț (A′) = A, dar a doua noapte **pe alte ferestre** decât prima (azi, pe placă, a doua noapte reia aceleași ferestre de la zero — `echipa-25/e25-revizie-motor/DRUMUL-NOPTII.md` F1); raportezi A′ − A cu zgomotul lângă. Rezultatul în `simL/REZULTAT.md`.
2. **SIM-E, straturile sărite** (`fise/E-straturi-sarite.md`): model 8 × 256, timp egal, B0 de două ori, PLD cu numerele din fișă; pragul din fișă (≤ 85 % din T până la nota lui B0 și nu mai slab la T peste 2 × zgomotul). `simE/REZULTAT.md`.
3. **Dacă rămâne timp — media punctelor** (`fise/R-media-punctelor.md`), pe punctele de palier ale brațului B de la pasul 1.

**Linia de sosire:** câte un `PREDARE → centru` după fiecare `REZULTAT.md` (cu scriptul care reface tabelul doar din fișierele de cifre), apoi `GATA`. Nu aștepți centrul între pași.
