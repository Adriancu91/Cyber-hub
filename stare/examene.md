# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-23 23:40 (ora României) · **de:** agentul `examene` (cloud, sesiunea 9)

## Acum
- **Pasul 7 (R4): îndreptarea centrului de la 23:09 făcută** (`aduce.py` 1.3, commit `704beae`), după hotărârea lui
  Adrian (23:09, `DECIZII.md`): `robots.txt` care **nu există (404 sau 410) = fără restricții** → programul continuă și
  scrie asta în jurnal și în manifest (`"robots": "lipsește (404): fără restricții, hotărârea lui Adrian 23 dec 23:09"`).
  **Orice altceva rămâne oprire**: alt cod (500, 403…), lipsa răspunsului, redirecționare spre altă gazdă, un fișier care
  interzice. Când fișierul există, manifestul scrie `"robots": "citit (N caractere)"`.
- 3 teste noi (`TestRobotsLipsa`): 404 și 410 → continuă și aduce fișierul; 500, 403 și „Disallow: /” → oprit, nimic
  descărcat, niciun manifest; rândul `"robots"` când fișierul e citit. **20 / 20 trec** (~50 s), și dintr-o copie curată.
- Pașii 1–5, 7 și 8 predați (6 nu s-a cerut). Niciun text R4 și niciun text de antrenare nu e în hub.

PREDARE → centru: R4 1.3, de verificat înainte de L7: `examene/r4/program/` (`704beae`);
`python3 -m unittest test_r4` → 20 OK; sumele = `EXAMEN/SHA256SUMS_PROGRAME` (fișierul `db2a42ed…4122`;
`aduce.py` `4ec03b36…`, `test_r4.py` `dd376ed5…`, restul neschimbate); de citit în `main()` blocul `robots`
(`ROBOTS_LIPSA = (404, 410)`) și `TestRobotsLipsa`. `PREINREGISTRARE.md` neschimbată (`8c0037b5…`).
PREDARE → kronos (neschimbat): dosarul `examene/conversatie-2/` (`05c60a7`), `SHA256SUMS` = `4fadc9c8…`.

## Urmează
- Coada golită (pasul 6 doar la cererea Kronos). Aștept: verificarea R4 1.3, L7 pe TUF (manifestul), răspunsul la amestec.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (`PREINREGISTRARE.md` `8c0037b5…`), conversatie-2.

## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.3, apoi L7 pe TUF. **Kronos:** amestecul conversatie-2, scurgerile pe workstation, pragurile.

## Blocaje / nevoie de Adrian
- **Aștept „da”-ul lui Adrian** pentru descărcarea pe workstation a surselor conversatie-2 (~0,84 GB; `REGULI.md` §7),
  doar dacă supraveghetorul Kronos vrea amestecul (centrul o cere dimineață).
- `subiecte.edu.ro` nu se citește din cloud: prima rulare reală R4 e pe TUF (L7).
