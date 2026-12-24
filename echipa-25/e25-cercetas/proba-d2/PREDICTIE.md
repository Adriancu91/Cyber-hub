# Proba D2 — repetarea probei D cu încă 4 semințe — predicția (scrisă 2026-12-24 06:22, ÎNAINTE de orice rulare)

**Ce rulez:** SIMULARE pe procesor (2 fire), exact proba D, runda a doua: aceeași lume (`proba-d/genereaza.py`, sămânța lumii
2026), aceleași șabloane, același program (`proba-d/antreneaza_d.py`, neschimbat), același model comun 4 × 256,
**7.200 de pași de pregătire + 1.200 de pași de întrebări**, lot 16 × 128, în bucăți de 1.800 de pași.
Brațele: **(a)** o formulare și **(b)** 5 formulări + ordinea amestecată, **semințele 3, 4, 5, 6** (8 rulări, ~45 min fiecare,
pe rând, în ordinea a3, b3, a4, b4, a5, b5, a6, b6). Semințele 1 și 2 (din `proba-d/rezultate/runda2/`) rămân în tabel,
dar **verdictul se dă doar pe cele 4 noi**. Dacă încape: brațul **(c)** (o formulare + întrebările amestecate în pregătire,
același total de 8.400 de pași), semințele 1 și 2, doar informativ.

**Pragul (scris de centru în nota din 2026-12-24 05:52, copiat neschimbat):** trece dacă **cea mai slabă sămânță (b) e peste
cea mai bună sămânță (a) ȘI media (b) ≥ 2 × media (a)**; altfel „nu trece”. (Media și extremele: pe semințele 3–6.)

**Paza (aceeași ca în runda a doua a probei D):** pierderea scade lin; memoria biografiilor ≥ 80 % la capătul pregătirii la
toate brațele; nota pe întrebările văzute ≥ 85 % la (a). Dacă o rulare n-o trece, o raportez și nu dau verdict pe ea fără
să spun limpede.

**Verificare înainte de rulări (nu e o cifră de notă):** refac lumea și rulez 100 de pași din (a1); pierderea trebuie să fie
aceeași cu cea scrisă în `proba-d/rezultate/runda2/a1-pas1800.json` (aceeași lume, același cod). Dacă diferă mult, mă opresc.

**Ce cred că iese (nota pe oamenii nevăzuți la întrebări, semințele 3–6):**
- (a): media **8 %** (între 5 și 12 %), cea mai bună sămânță (a) **10–13 %**;
- (b): media **45 %** (între 30 și 60 %), cea mai slabă sămânță (b) **25–35 %**; zgomotul la (b) rămâne mare (20–35 de puncte
  între cea mai bună și cea mai slabă sămânță);
- verdictul la prag: **TRECE**, cu încredere ~80 %. Cel mai probabil eșec: o sămânță (b) care „nu găsește” extragerea și
  rămâne sub ~13 % (de aceea pragul cu cea mai slabă sămânță e partea grea, nu raportul de 2 ori).
- (c), dacă rulează: **15–35 %** (între (a) și (b)).

## Ce a ieșit (2026-12-24 13:25; scris după cifre, predicția de mai sus neschimbată; cifrele în `REZULTAT.md`)
- Verificarea reluării: pierderea la pașii 100 / 200 = 4,0081 / 1,7235, aceeași cu proba D. Paza trece la toate cele 8 rulări.
- (a) media 7,3 % (prezis ~8 %) — da; cea mai bună 8,6 % (prezis 10–13 %) — puțin sub.
- (b) media 36,4 % (prezis ~45 %, 30–60 %) — da, jos; cea mai slabă 16,5 % (prezis 25–35 %) — sub; întinderea 41 p. (prezis 20–35) — mai mare.
- Verdict **TRECE** (prezis TRECE ~80 %) — da. (c): 23,1 % și 59,6 % (prezis 15–35 %) — greșit, mai sus.
