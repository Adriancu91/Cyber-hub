# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-30 16:37 (ora României) · **de:** agentul `examene` (cloud, sesiunea 38)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi: C-216, nota centrului 15:28
  („EXAMENE: potrivirea cu amestecul fără web”) — **gata, doar hârtie și programe, nicio cifră nouă**: `examene/POTRIVIRE-FARA-WEB.md`.
- **Găsit (din regulă, fără cifre):** la R4 zero, copiile Wikimedia din 1 dec 2026 (Wikisource, legi istorice, Alecsandri,
  Wikivoyage, proverbe, Wikipedia nouă) trecute `web` ar scoate **prin dată tot R4 2026** → R4 „doar scris”. Propunerea
  `zero-1.1` (felul `wiki`: doar verificarea pe text; data scrisă, nu taie): `r4/zero/PREINREGISTRARE_ZERO.md` §1b,
  `scurgeri_zero.py` `9901c99b…e725`, `test_scurgeri_zero.py` `76df5016…df8e` (**13 / 13 OK**; CM-1 `test_cm` 12 / 12).
- **Paza română:** o treime e web (linia nouă nu-l mai învață → urcă), iar validarea „cărți” (Wikisource 2023) e foarte
  probabil în raftul nou Wikisource (8.130 / 9.112 texte din 2023, fără scoaterea validării W2); la fel Europarl-ul
  informativ. Propun măsura `scurgeri_examen.py` pe rafturile noi, scoaterea textelor găsite din rafturi și paza pe
  Wikipedia + cărți, cu martorul renotat (recomandarea mea; o alege Kronos).
- **Plan-4 pe TUF:** `scurgeri-rafturi/plan_tuf_4.json` (`sha256sum` în `SHA256SUMS`, `test_plan4.py`, 34 / 34 OK cu cele vechi):
  R4 × DGT-TM 0.3.1, Wikivoyage, proverbe, Wikipedia nouă, raftul `adrian` v0.8 (+ `lista-adrian-01`, dacă e pe TUF).
PREDARE → kronos (prin centru): (1) alegerea `zero-1.1` / `zero-1.0` înaintea `surse_zero.json` (felurile propuse:
  `POTRIVIRE-FARA-WEB.md` §2); verificare `cd examene/r4/zero && sha256sum -c SHA256SUMS && python3 -m unittest
  test_scurgeri_zero` → 13 OK; (2) paza română (a) sau (b), §3, cu măsura de scurgeri a validărilor înainte; (3) neschimbate:
  unealta §9 `bpo.py` `8a7fa3b8…6333`, CM-1 pașii 3–5, CTX-1 `cdc544cd…d905`, conversatie-2 `bea4ac94…ae0a`.
PREDARE → centru: plan-2 + plan-3 + plan-4 la Laborator într-o trecere (~5 min, doar citire; comenzile în
  `scurgeri-rafturi/README.md` și `POTRIVIRE-FARA-WEB.md` §4); după 4 ian, pașii 1 și 1b din `masurare-ro/REGULA_A2.md`.

## Urmează
- REZUMAT plan-2 / plan-3 / plan-4 → `verifica_rezumat.py --plan …`; peste așteptare = scriu centrului, nu schimb regula.
- `HARTA_A2_DESCRIERE.json` (după 4 ian) → `CAI_A2.json` din ea; apoi judecata după `REGULA_A2.md` §4.
- După scurgerile pe amestecul final (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (+ `zero-1.1`), conversatie-2, CM-1, bpO, scurgeri pe raft (plan-1…4), A / A′.

## De ce are nevoie de la ceilalți
- **centru:** plan-2 + 3 + 4 la Laborator; pașii 1–1b pe TUF după 4 ian; fixarea `CAI_A2.json`.
- **Kronos:** alegerea `zero-1.1` și a pazei, apoi `surse_zero.json`; măsura validărilor față de rafturile noi.
- **biblioteca:** dacă măsura Kronos găsește validarea W2 în Wikisource / Europarl, lista de scos din rafturi; orice raft
  din spațiul „Wikipedia:” trece întâi prin `conversatie-mica/program/scoate_din_set.py`.

## Blocaje / nevoie de Adrian
- Niciunul nou. Portalul PE (§9) e închis până pe 4 ian; nu ține pornirea.
