# Stare: e25-cercetas (studii pe internet pentru Programul ×10)
**Actualizat:** 2026-12-24 22:47 (ora României) · sesiunea 11 (cloud, fără placă) — runda a șasea (nota centrului 13:32)

## Pasul
- (1) Fișa M-memoria: **gata**. (2) Proba D3 „câte formulări ajung”: **gata**. (3) (c) cu încă 2 semințe (informativ): **nefăcut**
  (D3 a luat 8 h 20 min pe 2 fire); e următorul pas.

## Ce e predat și unde
- `echipa-25/e25-cercetas/fise/M-memoria-cand-modelul-creste.md` — din lucrări publice (Infini-gram, kNN-LM pe GPT-2, RETRO,
  „cache”, generarea cu kNN-LM, λ după încredere) + cifrele noastre. Câștigul **scade încet cu mărimea, nu dispare** (−10 % la 125 M
  → −7 % la 2,7 B; kNN-LM −7 % la 82 M → −3 % la 774 M); cel mai mult contează dacă modelul a citit deja textul din tabel.
  Estimarea mea pentru 16 × 768 cu T1: **−2 … −3 %** (probabil). La generare kNN-LM n-a ajutat (oamenii 51/49). La sfârșit 4
  măsurători la noi (prima: câștigul pe punctele salvate mai vechi ale lui Kronos). Sursele în `PROVENIENTA.md` („M-memoria”).
- PREDARE → centru: fișa M-memoria; se verifică citind sursele din `PROVENIENTA.md`.
- `echipa-25/e25-cercetas/proba-d3/REZULTAT.md` — SIMULARE pe procesor, 4 × 256, lume inventată, același buget. Media pe 3 semințe:
  k = 1 **4,2 %**, k = 2 **20,1 %**, k = 3 **41,7 %**, k = 5 (din D/D2, 6 semințe) **39,8 %**. **La pragul meu (scris dinainte): ajung
  3 formulări („sigur”)**; k = 2 dă doar 45 % din câștig. 3 față de 5 e în zgomot (nu spun că 3 e mai bun). Amestecul ordinii singur
  nu ajută (k = 1 sub (a), 7,7 %). Paza trece la toate.
- PREDARE → centru: `proba-d3/REZULTAT.md`; se verifică cu `python3 echipa-25/e25-cercetas/proba-d3/analiza.py` (secunde) sau se
  reface cu `proba-d3/lant4.sh` (~8 h pe 2 fire). `PREDICTIE.md` scrisă înaintea rulărilor (commit 14:16), cu „Ce a ieșit”.

## Ce urmează
- Pasul (3): brațul (c) (o formulare + întrebările amestecate în pregătire), semințele 3 și 4, informativ (~2 h).
  Datele probei rămân doar pentru SIMULARE.

## Blocaje
- Niciunul.
