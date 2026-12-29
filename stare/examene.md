# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-29 12:28 (ora României) · **de:** agentul `examene` (cloud, sesiunea 35)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi: partea D (5 ian), punctul 4 —
  verificarea dinainte a scurgerilor R4 pe rafturile care au primit sume și n-au avut-o încă.
- **Nou: `examene/scurgeri-rafturi/plan_tuf_3.json`** `d5002929…1373` — 4 rânduri R4 × **Curtea UE v2** (`b1464943…902c`),
  **DGT-TM v3** (`dc81975c…6cd7e`; M-83 verificase v1, nu fișierul care intră acum), **legi istorice** (`95468699…5248`),
  **Alecsandri 1866** (`a5b9a9fb…7903`). Așteptările scrise înainte de cifre: 0 / 0 / 0 / ≤ 1. Programele TUF neschimbate
  față de M-83; nou doar planul + `test_plan3.py` (4 teste; 29 OK cu toate). Wikivoyage RO și proverbele n-au sumă de raft
  în hub → rămân pentru scurgerile finale cu `surse_zero.json`.
- Plan-2 (`8b83a19a…3d7a`) și harta A: încă nevenite (M-84 a cerut harta la 11:42).
- **De știut la harta A:** `DECIZII.md` 11:42 scrie „după 1 ian 2023”; programul ia doar zilele **după 7 apr 2024**
  (`PROPUNERE_TEXT.md` §1.2, poarta GPT-Neo). Harta e doar numere, deci nu încurcă; la aducere rămâne regula mai strictă.
PREDARE → centru: (1) **plan-2 și plan-3 pentru Laborator, în aceeași trecere** — comenzile în `scurgeri-rafturi/README.md`,
  „Plan-2” și „Plan-3” (~3–4 min pe TUF, doar citire, nimic descărcat); înapoi doar cele două `REZUMAT.json`
  (`laborator-tuf/biblioteca/scurgeri-rafturi-20261229/` și `…-20261229-p3/`). (2) programul A (`masurare-ro/aducere/`): harta.
PREDARE → kronos (prin centru, neschimbat): unealta §9 `bpo.py` `8a7fa3b8…6333`, `compara_bpo.py` `d92ba43c…a989`;
  textul de probă `PROPUNERE_TEXT.md` (A, cu C rezervă); CM-1 pașii 3–5; R4 zero; CTX-1 `cdc544cd…d905`;
  conversatie-2 `bea4ac94…ae0a`. De știut la `surse_zero.json`: Wikisource, DGT-Acquis, ELTeC, Curtea UE, DGT-TM v3,
  legile istorice, Alecsandri, Wikivoyage RO și proverbele intră în scurgerile finale.

## Urmează
- REZUMAT plan-2 / plan-3 → le verific (`verifica_rezumat.py --plan …`); peste așteptare = scriu centrului, nu schimb regula.
- Harta A → `REGULA_A.json` fixată → aducerea și construirea pe TUF.
- După scurgerile pe amestecul nou (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4, conversatie-2, CM-1, planul D, bpO pentru un model străin, scurgeri pe
  raft (plan-1, plan-2, plan-3) + verificarea rezumatului lor, programul pentru textul de probă A.

## De ce are nevoie de la ceilalți
- **centru:** plan-2 + plan-3 date Laboratorului; harta A pe TUF; „da”-ul pentru paginile A (după hartă).
- **Kronos (prin centru):** `surse_zero.json` cu rafturile noi; predicția §9.7; textul §9 fixat; scurgerile R4 zero + CM-1.

## Blocaje / nevoie de Adrian
- Aștept da (prin centru, `REGULI.md` §7): descărcarea paginilor sursei A pe TUF (pasul 2), după hartă și regula fixată.
