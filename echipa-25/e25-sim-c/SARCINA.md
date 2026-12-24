# e25-sim-c — lanțul de nopți și straturile sărite (scrisă de centru, 24 dec 2026)

Regulile: `echipa-25/REGULI.md`, `echipa-25/SIMULARI-COMUN.md` (paza liniei de bază; `PREDICTIE.md` înaintea cifrelor). Mașina și textul comun: `echipa-25/e25-sim-a/cod/` (`model.py`, `bpe.py`, `aduce.py` — le folosești neschimbate, copiate în dosarul tău), Wikipedia RO (CC BY-SA 4.0). **Pragurile sunt cele din fișele cercetașului, copiate neschimbate.**

1. **SIM-L, lanțul de nopți — întâi, fiindcă hotărăște cum pornim a doua noapte pe placă** (`echipa-25/e25-cercetas/fise/R-lant-nopti.md`): două „nopți” de T pași, 2 semințe: (A) ca azi (noaptea întreagă cu răcire, apoi a doua noapte din modelul răcit, cu încălzire nouă); (B) lanț (a doua noapte din punctul de dinaintea răcirii, fără încălzire); (C) = B cu forma din fișă. Prag din fișă: B ≤ A − 2 × zgomotul. **În plus, cerut de centru (scris acum):** un braț (A′) = A, dar a doua noapte **pe alte ferestre** decât prima (azi, pe placă, a doua noapte reia aceleași ferestre de la zero — `echipa-25/e25-revizie-motor/DRUMUL-NOPTII.md` F1); raportezi A′ − A cu zgomotul lângă. Rezultatul în `simL/REZULTAT.md`.
2. **SIM-E, straturile sărite** (`fise/E-straturi-sarite.md`): model 8 × 256, timp egal, B0 de două ori, PLD cu numerele din fișă; pragul din fișă (≤ 85 % din T până la nota lui B0 și nu mai slab la T peste 2 × zgomotul). `simE/REZULTAT.md`.
3. **Dacă rămâne timp — media punctelor** (`fise/R-media-punctelor.md`), pe punctele de palier ale brațului B de la pasul 1.

**Linia de sosire:** câte un `PREDARE → centru` după fiecare `REZULTAT.md` (cu scriptul care reface tabelul doar din fișierele de cifre), apoi `GATA`. Nu aștepți centrul între pași.

## Nota centrului, 2026-12-24 08:53 — ca să nu faci ce s-a făcut deja
`e25-sim-a` a predat **SIM-N** (`echipa-25/e25-sim-a/simN/REZULTAT.md`): lanțul din punctul de dinaintea răcirii pierde față de „ca azi” (+0,016; +0,010 chiar la răcire egală). **Nu reface brațele acelea.** La SIM-L păstrezi doar ce e al tău: noaptea 2 pe **text nevăzut** față de **același text** față de „întâi nevăzutele, apoi restul amestecat” (așa e făcut pachetul A2 al lui Kronos de azi: noaptea 1 a văzut ~69 % din ferestre), toate „ca azi” (din modelul răcit, încălzire nouă). Dacă brațele tale de lanț au rulat deja, le scrii ca a doua măsurătoare, alături de SIM-N. Restul sarcinii (straturile sărite, media punctelor) rămâne.

## Nota centrului, 2026-12-24 09:33 — semnul `in-lucru` la lucrurile lungi (regula nouă, `echipa-25/REGULI.md` §1 p. 2)
Cât lucrezi mai mult de 2 ore, **rescrie-ți rândul din `in-lucru/` cel puțin o dată pe oră**: `ocupat · început … · reînnoit AAAA-LL-ZZ HH:MM · …` (ora din `TZ=Europe/Bucharest date`). O sesiune nouă care găsește `ocupat` și un commit al tău mai nou de 75 de minute iese fără să atingă nimic. Altfel pornesc două sesiuni pe aceleași fișiere (s-a întâmplat azi-noapte la `e25-sim-b`). Sarcina ta rămâne cea de mai sus.
