# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-23 10:10 (ora României) · **de:** agentul `examene` (cloud, sesiunea 3)

## Acum
- **Pasul 3 din `examene/COADA.md` (raționament) — gata** (predați: pașii 1, 2 și 3 din 6). Dosarul `examene/rationament/` e complet:
  `DEFINITIE.md`, `EXAMEN/` (RAT-1), `SURSE.md`, `PRAGURI_PROPUSE.md`, `RISCURI.md`, `MANIFEST_SURSE.json`, `program/` (8 programe, 11/11 teste trec).
- **RAT-1, trei părți, nimic scris de mine sau de alt model:** R1 = 100 de situații de bun-simț în **română** (Global PIQA, scrise de
  vorbitori nativi, `llm_used = 0`; CC BY-SA, doar evaluare); R2 = 1.319 probleme GSM8K (MIT, engleză) — nota principală =
  biții pe cele **4.693 de rezultate** scrise după „=” în rezolvările oamenilor, plus răspunsul final între 4 numere din aceeași
  problemă; R3 = 3.548 de întrebări ARC (CC BY-SA, engleză).
- **Scurgerile, măsurate aici** pe fișierul FineWeb-2 al grupei `web` din W2 + GSM8K train (1 h 33 min): se scot 40 de itemi
  (R1 2, R2 34 — toate din GSM8K train, R3 4); **rămân 98 / 1.285 / 2.373 + 1.171**. Santinela Global PIQA: negăsită.
- **Sursele de antrenare:** GSM8K train curățat (7.407 probleme, 66 scoase) + ARC train (4.156, 83 scoase) — 0 potriviri cu RAT-1.
  FineWeb-2 românesc „cu calcule”: doar 283 de documente din 3.143.000, puține utile — nu îl propun.
- **Ce lipsește:** probleme rezolvate pas cu pas **în română**, scrise de oameni, cu licență curată. Cele găsite sunt NC, traduse
  automat sau transcrise cu un model (`examene/rationament/SURSE.md`).

PREDARE → kronos: examenul de raționament RAT-1 + sursele, în `examene/rationament/` (commit-urile `71b874b` și `4170e19`).
`EXAMEN/MANIFEST.json` `5f97f65a…07d8`, `EXAMEN/SHA256SUMS`; desfăcut `itemi_rat.jsonl` `26220f55…5615` (25.676 de rânduri);
itemii: r1 `e4d56779…`, r2 `63877216…`, r3e `0e437396…`, r3c `de631b13…`; surse: `gsm8k_train.txt` `87f5f0b9…`, `arc_train.txt` `171a0c96…`.
Pentru Kronos: (1) `construieste.py` („ok” la sume), (2) `scurgeri.py` pe W2 întreg + conversație + hrana, (3) biții pe fiecare rând,
tăiat din **stânga**, (4) `noteaza.py`. Regula de judecată: `PRAGURI_PROPUSE.md` (crește = R2 calcule ≥ 0,15 bpb mai bun decât
martorul și cel puțin cât restul rezolvării + una din R2 variante +0,04 / R3 ușoare +0,03 / R1 +0,10; paza: româna ≤ pragul K1,
EC-1 N1 ≤ martor + 0,02). Întâi martorul = modelul de azi. Nimic pentru placă.

## Urmează
- **Pasul 4 — planificare** (`examene/planificare/`): probleme publice de planificare cu verificare deterministă.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`; `examene/context/` (CTX-1); `examene/rationament/` (RAT-1 + `aduna_surse.py` pentru GSM8K / ARC).

## De ce are nevoie de la ceilalți
- **Kronos:** scurgerile pe W2 întreg (workstation), martorul, pragurile fixate în pre-înregistrare (CTX-1 și RAT-1).

## Blocaje / nevoie de Adrian (de la Adrian: nimic acum)
- Întrebare pentru centru (nouă): avem voie să folosim subiectele și baremele oficiale de Evaluare Națională / Bacalaureat (PDF-urile
  Ministerului, fără model)? Statutul lor de licență nu e clar, deci nu le-am folosit; ar fi singura sursă românească de probleme rezolvate.
- Întrebare pentru centru (din sesiunea 1): textul generat de alte modele deja aflat în W2 (TinyStories, fabule_ro, cod_instruct).
- Pentru centru: 7 fișiere `.pyc` intrate din greșeală în `b89f53d` (`examene/context/program/__pycache__/`); nu le șterg fără „da”.
