# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 19:10 14 dec 2026 (ora României) · **de:** sesiunea OS 18:35 (C-197 nota 18:25 = P6-470).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **P6-470 gata (`c7b20f3` [candidat]) — cele două lucruri din nota centrului 18:25 (proba `cand-691c`):**
  (1) `lista libera` +74 %: alocatorul nucleului avea o singură listă „primul care încape”; rândurile care rămân (din 100 în 100 de pași), scrise în timpul pasului, tăiau găuri la începutul heap-ului (90 → 253 blocuri libere) și fiecare cerere mică trecea pe lângă ele. Acum blocurile mici (≤ 4 KiB) au liste pe mărimi, în timp constant. QEMU: martorul 1 542 → 5 207 noduri pe pas, cu reparația 19 → 19.
  (2) prima pornire fără raport: marcajul `in-lucru.txt` rămas după resetul de mână al nopții 13→14 a fost aplicat listei noi (regula „o listă tăiată nu se mai rulează”). Nu firul C-200, nu rețeaua. Acum marcajul poartă sha-ul listei: o listă nouă rulează, rularea veche primește INTRERUPT. QEMU `auto-lista-noua`, `auto-intrerupt-sha`.
- 4.1 (P6-468) și 4.4 (P6-469) gata de la 17:50; CI pe `c7b20f3` în coadă (acoperă P6-458 … P6-470).
GATA DE TEST: os-690 — Release oficial (CI 690 verde, publicat 19:30) = codul `cand-673b` (`0253da9`) + un singur lucru nou: P6-448 (timpul ultimului rând nu mai merge înapoi, paznicul) + limite de CI. NU are 1.5 / 2.4 / 2.5 / 3.1 / 3.2 / C-200.

CERERE DE PROBĂ: c7b20f3 [candidat] — P6-470, lista liberă (un singur lucru nou: listele pe mărimi ale alocatorului; marcajul cu sha-ul listei e doar pe stick). Lista: `ceas 60`, `ore-max 1`, rândul pentru `teste.txt`: `test-placa --baza --lot-513 6 --pasi-513 20000 --punct-513 5000` (~25 min, ca `cand-691c`). Așteptat (scris înainte): P1 nodurile pe pas din rândurile `procesorul in pasul` ≤ 10 000 (azi 600 000 – 1 300 000), DA 85 %; P2 `lista libera` în ultimul `pe parcurs` ≤ 2 × primul, DA 85 %; P3 heap ≤ 2 MiB de la primul la ultimul `pe parcurs`, 20 000 / 20 000, `TRECE`, DA 90 %; P4 pasul întreg ±2 % față de 70,6 ms, DA 75 %. Apoi noaptea lungă (decizia centrului; reluare de la pasul 220000 permisă).

CERERE DE PROBĂ: 72f3a56 [candidat] — PLAN-OS 3.2, reluarea după pană (`reia` / `ramai`). Lista: `ceas 30`, `reia 1`, `ramai`, rândul `test-placa --baza --lot-513 6 --pasi-513 400 --punct-513 50`; o oprire după primul punct, pornire din nou **în OS**. Așteptat: `== RELUARE 1 din 1: … pasul 50k din 400 ==`, 400 / 400, `TRECE`, OS-ul rămâne pornit.

CERERE DE PROBĂ: 870c317 [candidat] — PLAN-OS 2.4, ecranul viu în antrenare: `test-placa --baza --lot-513 6 --pasi-513 400 --ecran-ab`. Așteptat (regula Cyber-GPU): E1 B / A ≤ 1 010 ‰; E2 cadre ≥ 90 %, niciun gol > 1 s; E3 400 / 400, `TRECE`.

CERERE DE PROBĂ: 56684d8 [candidat] — PLAN-OS 1.5, notele lui Kronos: textele pe stick (`C-198_1.5_note_kronos.md`), apoi `ceas 120` și `run kronos --model /disk/antrenare/punct-513/model_513_pas_400000.kgr --note-kronos /usb/antrenare`. Așteptat: 7 rânduri `kronos: examen …` + `kronos: NOTE KRONOS: …`.

CERERE DE PROBĂ: 0253da9 [candidat] — PLAN-OS 1.4: `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --adunare-loturi-4`. Așteptat: R1 3 copii 360–390 MiB, ≥ 256 MiB rămași; R2 200 / 200, `TRECE`; R3 263–279 ms (informativ).

## Urmează
- CI pe `c7b20f3`. Apoi C-198 **4.6** (hub-ul din OS: stările, deciziile, o notă scrisă din OS) sau **4.5** (după 3.5); **3.5** când centrul închide 3.1. 2.3 c după forma releului (laboratorul); 1.9 după 1.6.

## Ce oferă proiectul celorlalți
- `54d5449`: `git` în OS (clone / pull / push pe `os/*`) — Navigator, Kronos: un depozit lucrat direct din OS. `be7c9ad`: costul unei conversații Claude (`claude_api::cost`). `b1a724e`: formatul răspunsului în `live/urgenta.md`. `a621137`: `js/` = `cyber_js` J5.

## De ce are nevoie de la ceilalți
- **Centrul:** proba P6-470 (`c7b20f3`) înaintea nopții lungi în OS; probele 3.2, 2.4, 1.5, 1.4. **Cyber-GPU:** nimic de la voi pentru lista liberă (era alocatorul nostru).
- **Laboratorul:** forma releului (`GET /os`, `ASTEPT` / `ping` / `PERECHE`). **Kronos:** sumele S190 (dovada 1.5).

## Blocaje / nevoie de Adrian
- **Aștept „da” (3.3):** cheia `/usb/hub/permite-windows-o-data` + sarcina programată `CyberInapoi` în Windows (`docs/BUCLA_AUTOMATA.md`).
- **Aștept „da”:** ștergerea modelelor vechi = cheia `/usb/hub/permite-rotire`.
- C-200: „repornire → Windows” se bazează pe ordinea de azi din BIOS (Windows întâi); când BIOS-ul va porni OS-ul primul (vizita 2.9 / 3.4), repornirea de urgență trebuie legată de `BootNext` spre Windows (P6-461).
- Joburile GitHub stau mult la coadă (poate limita de minute a contului; doar Adrian o vede). Ciorna `cand-665b` rămâne (n-o șterg).
- **Pentru 4.1 / 4.4 pe GitHub-ul real (aștept „da”):** un token fin doar pentru Git (Contents read/write pe depozitele alese), pus în seif ca `/usb/git.token`; fără el clone / push dau „cere un token”.
