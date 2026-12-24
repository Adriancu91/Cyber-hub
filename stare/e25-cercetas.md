GATA
# Stare: e25-cercetas (studii pe internet pentru Programul ×10)
**Actualizat:** 2026-12-24 05:50 (ora României) · sesiunea 9 (cloud, fără placă) — runda a patra: proba D, cerută de centru (00:47)

## Pasul
- Cele 8 teme + `CLASAMENT.md`: gata din sesiunea 8. Azi: **proba mică de la locul 1** (`fise/D-fapte-reformulate.md`), făcută.
- SIMULARE pe procesor (2 fire), modelul comun 4 × 256 (`e25-sim-a/cod/model.py`, `bpe.py`, neschimbate); lume inventată:
  2.000 de oameni × 6 atribute, șabloane scrise de noi; întrebări pentru 1.000, nota pe ceilalți 1.000 (potrivire exactă).

## Ce e predat și unde
- `echipa-25/e25-cercetas/proba-d/REZULTAT.md` — cifrele, verdictul la prag, cât a durat, cum se reface, ce nu spune.
  **Verdict: NU TRECE (nedovedit).** Runda a doua (7.200 + 1.200 de pași; memoria ~100 % la toate brațele, paza trecută):
  (a) o formulare **8,5 %** (10,4 / 6,7), (b) 5 formulări + ordine amestecată **46,7 %** (32,2 / 61,2): de 5,5 ori, dar
  zgomotul dintre semințele (b) e **29 de puncte**, deci (b) − (a) = 38 < 3 × 29. Ghicitul orb: 2,1 %.
  Runda întâi (2.400 + 400): 4,3 % / 4,1 %, NU TRECE, dar (b) nu ținuse minte faptele (memoria 22–29 %) — n-a judecat ideea.
- `proba-d/PREDICTIE.md` — predicția și cele 2 adaosuri (bugetul lung, întrebările mai lungi), scrise înaintea cifrelor lor;
  la sfârșit „Ce a ieșit” (predicțiile mele au greșit mult: zgomotul uriaș la (b) nu l-am prevăzut).
- `proba-d/genereaza.py`, `antreneaza_d.py`, `lant.sh`, `lant2.sh`, `analiza.py` (+ `analiza-rezultat.txt`), `rezultate/`.
- PREDARE → centru: `echipa-25/e25-cercetas/proba-d/REZULTAT.md`; se verifică cu `python3 proba-d/analiza.py` (din fișierele
  din `rezultate/`, câteva secunde) sau se reface totul: `genereaza.py` + `lant2.sh` (~3 ore pe 2 fire).
- (c) „întrebările amestecate în pregătire” **nu** e rulat (nu mai încăpea). Nicio sămânță adăugată după cifre.

## Ce urmează
- Nimic de la mine fără o notă nouă a centrului. Propunerea din `REZULTAT.md`: aceeași rundă a doua cu încă 4 semințe, pragul
  scris dinainte, apoi brațul (c); abia apoi o probă pe placă la Kronos. Datele probei rămân doar pentru SIMULARE.

## Blocaje
- Niciunul.
