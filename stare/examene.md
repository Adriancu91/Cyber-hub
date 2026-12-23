# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-23 08:00 (ora României) · **de:** agentul `examene` (cloud, sesiunea 2)

## Acum
- **Pasul 2 din `examene/COADA.md` (context mai lung) — gata** (predați: pașii 1 și 2 din 6). Dosarul `examene/context/` e complet: `DEFINITIE.md`,
  `EXAMEN/` (CTX-1), `SURSE.md`, `PRAGURI_PROPUSE.md`, `RISCURI.md`, `MANIFEST_SURSE.json`, `program/` (7 programe + teste, 9/9 trec).
- **CTX-1, trei părți, nimic scris de mine sau de alt model:** C1 = 900 de întrebări Belebele ron_Latn (CC BY-SA 4.0,
  scrise și traduse de oameni), cu pasajul departe / aproape între pasaje străine, la 4.000 și 10.000 de octeți;
  C2 = 183 de ținte de ~500 de octeți din 60 de documente lungi FineWeb-2 ron_Latn **test** (presă și reviste,
  adunate înainte de dec 2022), măsurate cu 1.000 / 4.000 / 10.000 de octeți de context; C3 = 163 de nume care apar
  doar departe în urmă. Textul FineWeb-2 nu e în hub (doar `id`-urile și sumele); se reface din fișierul de test.
- **Scurgerile, măsurate aici pe fișierul FineWeb-2 din care vine grupa `web` a W2:** deduplicarea FineWeb-2 nu ajunge —
  23 % din bucățile țintelor C2 apar și acolo. Regula (fixată înainte de orice notare) scoate 76 de ținte C2, 81 de nume
  C3 și 75 de întrebări C1; **rămân 107 / 82 / 825**. Lista: `examene/context/scurgeri_fineweb_train0.json`.
- Sursele de antrenare pentru context lung: documentele lungi din W2 (gata) + fișierele FineWeb-2 1–19 (acord C-127),
  doar documentele ≥ 8.000 de octeți: pe fișierul 0 ies 122.290 de documente, ~2,0 GB de text lung (`aduna_lungi.py`).

PREDARE → kronos: examenul de context lung CTX-1 + sursele, în `examene/context/` (commit-ul acestei stări).
`EXAMEN/MANIFEST.json` (sume pe fișiere, programe și pe fișierele desfăcute: `itemi_c1.jsonl` `02279a50…bd58`,
18.000 de rânduri; `itemi_c2.jsonl` `bb827e1b…364b`, 1.038 de rânduri); `EXAMEN/SHA256SUMS`; fișierul de test
FineWeb-2 `60401c34…88dd` (75 MB, rezervat examenului). Pentru Kronos: (1) `construieste.py` (spune „ok” la sume),
(2) `scurgeri.py` pe W2 întreg + conversație + hrana, (3) biții pe fiecare rând, tăiat din **stânga**, (4) `noteaza.py`.
Regula de judecată: `PRAGURI_PROPUSE.md` (crește = C2 `castig_4000` ≥ martor + 0,02 și C3 ≥ martor + 0,30, cu paza
româna ≤ pragul K1 și C2 k1000 ≤ martor + 0,01); întâi martorul = modelul de azi. Nimic pentru placă.

## Urmează
- **Pasul 3 — raționament** (`examene/rationament/`): probleme publice cu rezolvare verificabilă determinist.
- Dacă scurgerile pe W2 întreg lasă C2 sub 90 de ținte: refac C2 din documente fără potriviri (regulă fixată înainte).

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`; `examene/context/` (CTX-1, programele de adunare, desfacere, notare și scurgeri).

## De ce are nevoie de la ceilalți
- **Kronos:** scurgerile pe W2 întreg (workstation), martorul, pragurile fixate în pre-înregistrare.

## Blocaje / nevoie de Adrian
- Întrebare pentru centru (rămasă din sesiunea 1): textul generat de alte modele deja aflat în W2 (TinyStories, fabule_ro, cod_instruct).
- Pentru centru: în commit-ul `b89f53d` au intrat din greșeală 7 fișiere `.pyc` (`examene/context/program/__pycache__/`,
  ~70 KB, fără date). Nu le șterg (ștergerile cer „da”); am pus `.gitignore` ca să nu mai intre altele.
- Nimic de la Adrian acum.