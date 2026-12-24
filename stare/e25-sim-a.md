# e25-sim-a — starea (2026-12-24 21:16, ora României)

**Pasul:** gata SIM-1, SIM-2, SIM-2b, SIM-R, SIM-N, SIM-R2, SIM-Z, SIM-R3 (23–24 dec) și acum, după nota centrului din 24 dec 17:18,
**SIM-1b (harta greutății pe modelul aplatizat)**. Rămas: SIM-R4 („o felie sau două”), doar dacă rămâne timp. SIMULARE pe procesor, 4 × 256.

## Ce e predat și unde (`echipa-25/e25-sim-a/`)
- SIM-1 … SIM-R3: `sim1/`, `sim2/`, `sim2b/`, `simR/`, `simN/`, `simR2/`, `simZ/`, `simR3/` (`REZULTAT.md` în fiecare).
- **SIM-1b:** `sim1b/PREDICTIE.md` (în hub la 17:56, înaintea cifrelor brațelor), `sim1b/REZULTAT.md`; cifrele `rezultate/sim1b/`;
  cod `cod/sim1b.py`, `cod/lant1b-F.sh`, `cod/lant1b-brate.sh`, `cod/analiza1b.py`. Pornit din punctul aplatizat al lui SIM-2b
  (P* = 12.500), refăcut la bit (51 de note; B0-s1/s2 = S-s1/s2 la bit). Buget 3.000 de pași-echivalenți, 3 semințe B0.
  **H1 nu trece** (ajunge abia la 95 %; la capăt +0,0056, nedovedit). **H2 trece doar formal** (78 %; la capăt +0,0021 / −0,0015),
  dar etalonul arată că și 2 din 3 semințe B0 „trec” la fel (19 %, 76 %): pe palier nota tremură mai mult decât efectul. Zgomotul B0
  0,0066 (cu 2 semințe ar fi părut 0,0008). Text ușor = plin de cifre (6,8 % față de 1,8 % la cel greu): bănuiala din SIM-1 era pe dos.
  Hărțile la rând seamănă puțin (corelația ~0,4): o fereastră pe bucată e o măsurare zgomotoasă.
- PREDARE → centru: SIM-1b în `sim1b/REZULTAT.md`; se verifică cu `python3 cod/analiza1b.py` (citește json-urile; partea „ce fel de
  text e greu” cere datele, aduse cu `python3 cod/aduce.py /home/claude/sim-date`); refacerea: `cod/lant1b-F.sh` apoi `cod/lant1b-brate.sh`.

## Ce urmează
SIM-R4 (dacă rămâne timp până luni 20:00): predicția și pragul scrise înainte, în `simR4/PREDICTIE.md`.

## Blocaje
- Aștept centrul: la SIM-R4, cum citesc „la același total de text”? Citirea mea: aceiași 3.800 de pași și aceleași 6.080 de ferestre de
  conversație văzute; (u) text 4×, 4 treceri (= f4 din SIM-R3) față de (r) text 1×, 16 treceri (= f16), plus un braț nou care desparte
  „text nou” de „prezența feliei”: text 1× la 4 treceri, felia de 2,5 %. Dacă nu vine alt răspuns, așa o fac.
- (vechi) La SIM-R3, treapta 8× n-a încăput (Tatoeba prea mic); centrul a spus 17:18 că 5,33× ajunge.
