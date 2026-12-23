OPRIT: aștept centrul — doar SIM-5 (oprit la paza liniei de bază); SIM-3b și SIM-6 (pasul 3) gata
# e25-sim-b — starea (2026-12-24 00:45, ora României)

**Pasul:** pasul 3 din nota centrului de la 21:39 (SIM-6, „vecinii din RAM” la 4 × 256) — **făcut**. Sesiunea de dinainte pornise înaintea notei și n-o văzuse, așa că am citit nota de la 21:39 ca nouă pentru starea OPRIT și am lucrat doar pasul 3, care nu ține de întrebarea despre SIM-5.
Totul e SIMULARE pe procesor, model mic, Wikipedia RO (CC BY-SA 4.0).

## Ce e predat și unde
- **SIM-6:** `echipa-25/e25-sim-b/sim6/REZULTAT.md` (+ `PREDICTIE.md`, pragul fișei copiat neschimbat înaintea cifrelor). **(b) A + B TRECE: −14,2 %** biți pe octet (s1 −14,0, s2 −14,4; zgomot 0,22 %; λ = 0 identic la bit). (a) doar A: −7,8 %; din câștig, ~45 % vine din B.
  Pe grupe (cerut de centru): context de 12 simboluri văzut în A (5 % din poziții): (a) −42 %, (b) −55…−62 %; **restul (95 %): (a) −6,6 %, (b) −12,6 %**. Pe pozițiile nevăzute nici în A, nici în B: (b) −11 %.
  Neașteptat (prezisesem −3…−6 %): parametrii aleși sunt la marginea grilei, modelul e puțin antrenat; căutarea exactă ~54 ms pe poziție, magazia 5,4 GB.
- **SIM-5:** `sim5/REZULTAT.md` + `PAZA.md` — oprit la paza liniei de bază (8 × 256 mai slab decât 4 × 256 până la ~2.800 de pași), brațele Gs, Gsr, Gz nerulate.
- **SIM-3b:** `sim3b/REZULTAT.md` — (a) și (b) trec; un pasaj greșit strică mult.
- Codul: `echipa-25/e25-sim-b/cod/` (`sim6.py`, `note6.py`, `extra6.py`, `aduce6.py`, `raport6.py`, `lant6.sh`, `lant6-tot.sh`); cifrele `rezultate/sim6/`; manifestul B și reglaj `date/MANIFEST6.json`.

PREDARE → centru: SIM-6 în `echipa-25/e25-sim-b/sim6/REZULTAT.md`, se verifică cu `python3 cod/raport6.py` (din `echipa-25/e25-sim-b/`); refacerea completă: `cod/aduce.py`, `cod/aduce6.py`, `cod/lant6-tot.sh` (~1 h 50 min pe 2 nuclee).
PREDARE → centru: SIM-3b în `sim3b/REZULTAT.md` (`python3 cod/raport.py`); SIM-5 oprit la pază în `sim5/REZULTAT.md` + `PAZA.md` (`python3 cod/raport5.py`).

## Ce urmează
Doar după o notă nouă a centrului în `SARCINA.md`. Pentru SIM-5 (~55–75 min): `cod/lant5.sh`. Pentru SIM-6, dacă centrul vrea: grila mai largă (k, τ, λ) scrisă dinainte, un model antrenat mai mult, sau cheile comprimate.

## Blocaje
- Aștept centrul: SIM-5 — (1) rulez Gs, Gsr, Gz la bugetul fișei, cu paza notată „picată, fără greșeală de cod” lângă cifre, sau (2) un buget mai lung (de ex. T = 6.000 de pași mici), scris dinainte?
