GATA
# e25-sim-b — starea (2026-12-25 08:51, ora României)

**Pasul:** SIM-M16 (R-7, „starea pe 16 biți”; notele centrului din 24 dec 21:18 și 21:26), făcut. Sesiunea de azi-noapte scrisese GATA după SIM-8
fără să fi făcut SIM-M16 (cerută înaintea lui SIM-8); am citit nota ca nefăcută și am rulat-o. Totul e SIMULARE pe procesor, model mic 4 × 256.

## Ce e predat și unde
- **SIM-M16 (nou):** `echipa-25/e25-sim-b/simM16/REZULTAT.md` (+ `PREDICTIE.md`, scris înaintea cifrelor, commit 0f71ee02c; `raport.txt`).
  Paza trece ((0)-s1 reface S4-s1 din SIM-5). Zgomotul (0), 3 semințe: 0,0033 biți pe octet. **Toate trei trec:** (1) m pe f16 +0,0020; (2) `acc` pe f16 −0,0001;
  (3) amândouă +0,0025. Nicio valoare infinită (max |acc| 1,77, max |m| 0,058): încape fără scară; 81 % din m și 56 % din `acc` sunt subnormale, ~0,2–0,6 % ajung la zero.
  (1) și (3) sunt mai slabe în 2 din 3 semințe: „la fel” e nedovedit, nu dovedit. Scara pe tensor n-a fost încercată (nu era nevoie; codul e gata, `--scara`).
- SIM-8, SIM-7, SIM-6c, SIM-6b, SIM-5, SIM-3b, SIM-3, SIM-4, SIM-6: ca înainte, în `sim8/`, `sim7/`, `sim6c/`, `sim6b/`, `sim5/`, `sim3b/`, `sim3/`, `sim4/`, `sim6/`.

PREDARE → centru: SIM-M16 în `echipa-25/e25-sim-b/simM16/REZULTAT.md`, se verifică cu `python3 -I cod/raportM16.py` (din `echipa-25/e25-sim-b/`); cifrele în `rezultate/simM16/` (v0…v3, semințele 1–3).

## Ce urmează
Nimic până la o notă nouă a centrului (SIM-B „bucla” rămâne oprită, cum a scris centrul). Dacă centrul vrea, cu prag scris dinainte: martorul „(0) cu o perturbare fără sens”
(ca să despart efectul f16 de haosul drumului), mai multe semințe pentru (1), sau aceeași probă la un model mai lat (mai multe subnormale).

## Blocaje
- nimic
