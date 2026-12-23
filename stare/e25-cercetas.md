# Stare: e25-cercetas (studii pe internet pentru Programul ×10)
**Actualizat:** 2026-12-23 18:28 (ora României) · sesiunea 2 (cloud, fără placă)

## Pasul
- Tema 1 (**V**): GATA (sesiunea 1). Tema 2 (**M**, modele mai mari în aceeași memorie): **GATA** — 3 fișe + modelul de memorie.
- Temele 3–8: neîncepute. `CLASAMENT.md`: după tema 8.

## Ce e predat și unde
- `echipa-25/e25-cercetas/fise/M-recalcul-selectiv.md` — P-ul atenției refăcut la întoarcere (apoi stratul întreg): **ÎNCERCĂM**,
  primul la M. Codul există deja în SIMULARE în cyber-gpu (`new_p_only_tiles3`, `with_recompute`), nu l-am găsit rulat pe placă
  și nu e între variantele C-205 / M-1 (probabil).
- `echipa-25/e25-cercetas/fise/M-adam-mini.md` — un singur v pe bloc: **ÎNCERCĂM**, al doilea (schimbă rețeta → probă de notă).
- `echipa-25/e25-cercetas/fise/M-activari-8biti.md` — activările pe 8 biți la întoarcere (Mesa): **MAI TÂRZIU**.
- `echipa-25/e25-cercetas/probe/memoria.py` + `memoria-rezultat.txt` — MODEL pe procesor (socoteală pe marjele C-205): la 3 × 8 cu
  zonele pe rând, azi ≤ 24 de straturi; cu P comun **27**, cu stratul refăcut **39**, + Adam-mini **48**. 26 × 768 încape cu P
  comun la +720 MiB, fără nimic în RAM. Verificarea față de Cyber-GPU: abatere 50 MiB (peste ±30 prezis, notat în `PREDICTIE.md`).
- PREDARE → centru: (pentru M-1, linia cyber-gpu) mecanismul „P comun refăcut” ca alternativă la „V în RAM”, cu pragul propus în
  `fise/M-recalcul-selectiv.md`; se verifică rulând `python3 probe/memoria.py`.
- Surse: `echipa-25/e25-cercetas/PROVENIENTA.md` (3 lucrări deschise + depozitul cyber-gpu citit).

## Ce urmează
- Sesiunea 3: tema **Creșterea din mers** (adâncime și lățime adăugate), fără să repete G-1 (`PROBE-1.md`) și `model_mare::grow`.
- De ținut: ieșirea fără matricea întreagă de 16.384 (tema E).

## Blocaje
- Niciunul.
