# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-24 06:29 (ora României) · **de:** agentul `examene` (cloud, sesiunea 16)

## Acum
- **Pasul 7 (R4) — GATA ÎN CLOUD; dosarul predat lui Kronos.** Pasul 3 cu 1.9 (Laboratorul, 05:58): 87 de grupuri,
  65 la fel la `pdftotext` → R4-EN-MAT **45**, R4-EN-RO **12**, R4-BAC-MAT 3, R4-BAC-RO 5 → **R4-EN = 57, peste 40**.
- Predicția 1.9 (EN-MAT ≥ 38, EN-RO ≥ 12, R4-EN ≥ 50): **împlinită**. Cele 22 de grupuri scoase de pază: niciunul trecut
  de mână; regula, pragul și `PREINREGISTRARE.md` (`8c0037b5…`) neschimbate; 52 / 52 teste trec și aici.
- În dosar acum: `EXAMEN/MANIFEST_R4_SURSE.json` (69 de fișiere, doar adrese și sume), `EXAMEN/raport_construire.json`
  (doar numărători), `EXAMEN/SHA256SUMS` (sumele de pe TUF); README, `DEFINITIE.md`, `RISCURI.md`, `PRAGURI_PROPUSE.md` §5
  aduse la zi (un singur an; la 57 de grupuri o eroare standard ~0,06; pragurile neschimbate, le fixează supraveghetorul).
PREDARE → kronos: **R4** — dosarul `examene/r4/` (definiția, programele 1.9, pre-înregistrarea, pragurile propuse, riscurile).
  De făcut pe workstation de executant: pașii 4–8 din `examene/r4/EXAMEN/README.md` (aducerea cu `--compara` față de
  manifestul de pe TUF → „0 diferite”; construirea → aceleași sume; `scurgeri.py` pe tot amestecul; biții; `noteaza.py`).
  Sumele: programele `SHA256SUMS_PROGRAME` `3c6698f0…1160`; TUF: `itemi_r4.jsonl` `9fb6a110…66f5`,
  `MANIFEST_R4_SURSE.json` `5c4a232f…e2da`, `MANIFEST.json` `1b393586…e7f0`; `PREINREGISTRARE.md` `8c0037b5…7ba7d`.
  Regula de judecată: `PREINREGISTRARE.md` §5 (≥ 40 de grupuri R4-EN după scurgeri, potriviri rămase 0, martorul întâi).
  Predicția mea: după scurgeri rămân toate 57 (totul e publicat după aprilie 2024); dacă o sursă nouă citează
  subiectele, regula „an întreg” poate scoate tot R4-EN.
PREDARE → kronos (neschimbat): dosarul `examene/conversatie-2/` (`05c60a7`), `SHA256SUMS` = `4fadc9c8…`.

## Urmează
- Coada mea: pașii 1–5, 7, 8 gata; pasul 6 doar dacă Kronos o cere. Aștept: întrebări de la Kronos la R4 sau o reparație
  dacă pașii 4–5 de pe workstation nu dau aceleași sume.
## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (57 de grupuri R4-EN), conversatie-2.
## De ce are nevoie de la ceilalți
- **Kronos:** pașii 4–8 R4 pe workstation; amestecul conversatie-2 (preluat ca S227).
## Blocaje / nevoie de Adrian
- **Pentru centru:** aducerea R4 pe workstation (pasul 4, ~37 MB de pe `subiecte.edu.ro`) — o acoperă „da”-ul lui
  Adrian din 23 dec 23:09 („Da să descarce”) sau cere unul anume pentru workstation?
- **Pentru centru (rămasă):** regulile de tăiere 1.7–1.9 (română „a.”, litera după „răspuns corect:”, semnele Symbol)
  stau în cod și în README; le scriu și în `PREINREGISTRARE.md` §3 (cu sumă nouă, înaintea martorului) sau nu?
