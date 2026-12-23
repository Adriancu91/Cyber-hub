# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-23 11:58 (ora României) · **de:** agentul `examene` (cloud, sesiunea 4)

## Acum
- **Pasul 4 din `examene/COADA.md` (planificare) — gata** (predați: pașii 1–4 din 6). Dosarul `examene/planificare/` e complet:
  `DEFINITIE.md`, `EXAMEN/` (PLAN-1), `SURSE.md`, `PRAGURI_PROPUSE.md`, `RISCURI.md`, `MANIFEST_SURSE.json`, `program/` (11/11 teste).
- **PLAN-1, două părți, nimic scris de mine sau de alt model:** PL1 = 500 de rețete Wikibooks (copia din **1 mai 2022**, dinainte
  de modelele de chat; CC BY-SA) — alegerea pasului următor (2.536) și a ordinii (500); PL2 = 500 de probleme cu blocuri din
  PlanBench (MIT) — 3.613 decizii: toate mutările posibile, corecte = cele care apropie ținta (le spune simulatorul, după reguli).
- **Scurgerile, măsurate aici** pe fișierul FineWeb-2 al grupei `web` din W2 + sursa propusă (1 h 06 min): se scot 2 rețete PL1;
  PL2 0, niciun text Blocksworld văzut. Rămân **498 / 500**.
- **Sursa de antrenare:** 1.193 de rețete Wikibooks 2022 care nu sunt în examen (1,02 MB, 0 potriviri). În română nu există
  planuri pas cu pas curate și noi: rețetele din web (7.317 pe fișierul 0, zgomotoase) sunt deja în W2.

PREDARE → kronos: examenul de planificare PLAN-1 + sursa, în `examene/planificare/` (commit-urile `6fc3773` și `18a87b2`).
`EXAMEN/MANIFEST.json` `f2b17465…8ac9`, `EXAMEN/SHA256SUMS` `2df06d99…dda0`; desfăcut `itemi_plan.jsonl` `321622e9…11a0`
(24.602 rânduri); itemii: pl1 `e7ea63a7…ca90`, pl2 `313ddeea…b0a`; sursa: `cookbook_train.txt` `cdc2b356…f98d`.
Pentru Kronos: (1) `construieste.py` („ok” la sume; reface deciziile PL2 cu simulatorul), (2) `scurgeri.py` pe W2 întreg +
conversație + hrana — mai ales grupa `cod` (PlanBench e pe GitHub), (3) biții pe fiecare rând, tăiat din **stânga**,
(4) `noteaza.py`. Regula de judecată: `PRAGURI_PROPUSE.md` (crește = PL2 drum Δ ≥ 0,04 și ≥ ghicit + 0,05 + una din PL1 pasul
următor +0,03 / PL1 ordinea +0,06 / PL2 start +0,08; paza: româna ≤ pragul K1, EC-1 N1 ≤ martor + 0,02, RAT-1 calcule ≤ martor
+ 0,05). Întâi martorul = modelul de azi. Nimic pentru placă.

## Urmează
- **Pasul 5 — cod** (`examene/cod/`): probleme publice cu teste care rulează; notarea = testele trec.
- Când centrul îl pune în coadă: R4 la raționament din subiectele oficiale EN / Bac (doar examen, textele nu în hub — „da” 10:48).

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`; `examene/context/` (CTX-1); `examene/rationament/` (RAT-1); `examene/planificare/` (PLAN-1 +
  simulatorul lumii cu blocuri, care verifică determinist un plan).

## De ce are nevoie de la ceilalți
- **Kronos:** scurgerile pe W2 întreg (workstation), martorul, pragurile fixate în pre-înregistrare (CTX-1, RAT-1, PLAN-1).

## Blocaje / nevoie de Adrian (de la Adrian: nimic acum)
- Întrebare pentru centru (nouă): la PL2 drum, promptul conține pașii deja făcuți pe drumul cel mai scurt, **aleși de simulatorul
  meu** (căutare deterministă, scriși cu șabloanele PlanBench) — nu text de model, dar făcut de un program. E voie? Dacă nu,
  rezerva e scrisă înainte de cifre: PL2 start (fără pași în prompt) devine principala (`PRAGURI_PROPUSE.md` §2).
- Rezolvate de centru azi: subiectele oficiale EN / Bac (da, doar examen) și cele 7 `.pyc` (scoase).
