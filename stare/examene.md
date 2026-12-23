# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-23 13:00 (ora României) · **de:** agentul `examene` (cloud, sesiunea 5)

## Acum
- **Pasul 5 din `examene/COADA.md` (cod) — gata** (predați: pașii 1–5 din 6). Dosarul `examene/cod/` e complet (cele 5 părți
  din `examene/CLAUDE.md` §4 + `MANIFEST_SURSE.json`, `scurgeri_cloud.json`, `program/` cu 15/15 teste).
- **COD-1, nimic scris de mine sau de alt model:** CD1 = cele 164 de probleme HumanEval (OpenAI 2021, MIT), CD2 = 498
  de probleme MBPP 11–510 (Google 2021, CC BY 4.0). Alegerea: soluția omului vs. 1–3 variante cu **un semn schimbat**
  de program (`<`→`<=`, `+`→`-`, `1`→`2` …), intrate doar dacă **testele autorilor pică** — 557 de probleme, 1.456 de
  variante, ghicit 0,29. Plus biții pe soluția omului și, pentru mai târziu, scrisul de cod notat cu testele (pass@1).
- **Scurgerile, măsurate aici** (`cod_instruct` din W2 + fișierul FineWeb-2 al grupei `web` + sursele propuse, 15 min):
  se scot 14 probleme → rămân **648 / 662**, la alegere **543**. The Stack din W2 nu se poate citi din cloud.
- **Sursele de antrenare:** MBPP fără partea de test (345 de probleme, 187 KB) + Exercism Python din 29 nov 2022
  (146 de exerciții, 568 KB, MIT); 0 potriviri cu examenul. În română: nimic curat (`SURSE.md`, „Ce lipsește”).

PREDARE → kronos: examenul de cod COD-1 + sursele, în `examene/cod/` (commit-urile `4d54d21` și cel de închidere).
`EXAMEN/MANIFEST.json` `49936656…a2d3`, `EXAMEN/SHA256SUMS` `e93291c8…23d2`; desfăcut `itemi_cod.jsonl`
`e2587ff5…17f9` (2.118 rânduri), `generare_cod.jsonl` `d979f734…ea8e` (662); itemii: cd1 `cf022a98…bb1e`, cd2 `33d7896c…5832`;
sursele: `cod_mbpp_rest.txt` `49a12970…8c68`, `cod_exercism.txt` `73ca83a3…215e`.
Pentru Kronos: (1) `construieste.py` (rulează testele autorilor, „ok” la sume; scrieți versiunea de Python),
(2) `scurgeri.py` pe W2 întreg — **mai ales `cod_stack`** (HumanEval / MBPP sunt copiate pe GitHub), (3) biții pe
fiecare rând, tăiat din **stânga**, (4) `noteaza.py`. Regula de judecată: `PRAGURI_PROPUSE.md` (crește = CD alegere
Δ ≥ 0,06 și ≥ ghicit + 0,05 și Δ > 0 la ambele surse; paza: româna ≤ pragul K1, EC-1 N1 ≤ martor + 0,02, RAT-1 /
PLAN-1 nu se strică). pass@1 (cod scris de model): doar într-un cont fără drepturi. Întâi martorul; nimic pt. placă.

## Urmează
- Pasul 6 (conversația română, valul doi) doar dacă îl cere supraveghetorul Kronos (azi nu); R4 (subiectele EN / Bac,
  doar examen — „da” 10:48) când îl pune centrul în coadă.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1 (+ simulatorul cu blocuri), COD-1 (+ programul care rulează testele).

## De ce are nevoie de la ceilalți
- **Kronos:** scurgerile pe W2 întreg, martorul, pragurile fixate în pre-înregistrare (CTX-1, RAT-1, PLAN-1, COD-1).

## Blocaje / nevoie de Adrian (de la Adrian: nimic acum)
- Două întrebări pentru centru (aceeași familie): e voie ca un **program** să facă (a) pașii din promptul PLAN-1 PL2 drum
  (simulatorul) și (b) variantele greșite COD-1 (un semn schimbat; greșeala o spun testele)? Rezervele, scrise înainte
  de cifre: (a) PL2 start devine principala; (b) doar `bpb_solutie` și pass@1.
