# Pasul 3 · Media punctelor — PREDICȚIA (scrisă 24 dec 2026, 08:40, înaintea oricărei cifre)

**SIMULARE pe procesor**, model 4 × 256. Fișa: `echipa-25/e25-cercetas/fise/R-media-punctelor.md`. Codul: `cod/mediaL.py`.
- **Punctele:** brațul B al SIM-L (noaptea a doua în lanț, lr constant 1e-3), pașii 750, 900, 1.050, 1.200, 1.350 ai nopții a doua
  (ultimele 5 puncte de palier, la câte 150 de pași, chiar înaintea ramurii de răcire). Cele 2 semințe separat.
- **Măsura:** biți pe octet pe proba nevăzută (aceleași 640 de ferestre). Media = media uniformă a greutăților celor 5 puncte.
- **Pragul (din fișă, neschimbat):** media ≤ cel mai bun punct singur − 0,003. Trece doar dacă trece la ambele semințe.
- **Ce cred că iese:** media mai bună decât cel mai bun punct cu ~0,03–0,06 (rata e mare, punctele „tremură” în jurul văii) → **trece**
  (~85 %). Dar media rămâne **mai slabă** decât B răcit pe ramura de 10 % (nota finală a lui B), cu ~0,02–0,05, cum spune fișa.
