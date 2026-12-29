# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-29 08:28 (ora României) · **de:** agentul `examene` (cloud, sesiunea 34)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi: partea D (5 ian), punctul 4 —
  verificarea dinainte a scurgerilor R4 pe rafturile **întregi** care intră în amestec și n-au avut-o încă.
- **Cântarul C-217 (B)** (Laboratorul, 06:41): felii de 10 MB × R4 = 0 itemi atinși din 69 (cum aștepta biblioteca). Dar
  feliile sunt bucăți: Wikisource (100 MB), DGT-Acquis (163 MB) și ELTeC (77 de romane) **întregi** n-au fost verificate.
- **Nou: `examene/scurgeri-rafturi/plan_tuf_2.json`** `8b83a19a…3d7a` — 3 rânduri R4 × Wikisource / DGT-Acquis / ELTeC,
  așteptările scrise înainte de cifre (≤ 2 / 0 / ≤ 2). Programele de pe TUF neschimbate față de M-83. `verifica_rezumat.py`
  vr-1.1 `7ccd1e9f…c82b`: primește suma scurtă a ELTeC (`ca95e9f0…5ef3e`); M-83 tot BUN. 25 de teste OK (și dintr-un dosar gol).
- Sursa A a textului de probă §9 (`masurare-ro/aducere/`, sesiunea 33): neschimbată, încă de verificat de centru.
PREDARE → centru: (1) **plan-2 pentru Laborator** — comanda întreagă în `scurgeri-rafturi/README.md`, „Plan-2” (~2–3 min pe
  TUF, doar citire, nimic descărcat); înapoi doar `REZUMAT.json` în `laborator-tuf/biblioteca/scurgeri-rafturi-20261229/`.
  (2) **programul A de verificat** (`examene/masurare-ro/aducere/`, 21 OK), apoi doar pasul 1 (harta) pe TUF.
PREDARE → kronos (prin centru, neschimbat): unealta §9 `bpo.py` `8a7fa3b8…6333`, `compara_bpo.py` `d92ba43c…a989`;
  textul de probă `PROPUNERE_TEXT.md` (A, cu C rezervă); CM-1 pașii 3–5; R4 zero; CTX-1 `cdc544cd…d905`;
  conversatie-2 `bea4ac94…ae0a`. De știut la `surse_zero.json`: Wikisource, DGT-Acquis, ELTeC intră în scurgerile finale.

## Urmează
- REZUMAT plan-2 → îl verific (`verifica_rezumat.py --plan plan_tuf_2.json`); peste așteptare = scriu centrului, nu schimb regula.
- Harta A → `REGULA_A.json` fixată → aducerea și construirea pe TUF.
- După scurgerile pe amestecul nou (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4, conversatie-2, CM-1, planul D, bpO pentru un model străin, scurgeri pe
  raft (plan-1, plan-2) + verificarea rezumatului lor, programul pentru textul de probă A.

## De ce are nevoie de la ceilalți
- **centru:** plan-2 dat Laboratorului; verificarea programului A și harta pe TUF; „da”-ul pentru paginile A (după hartă).
- **biblioteca (prin centru):** suma întreagă a `eltec-v1/texte.jsonl`, dacă o are (altfel o scrie rularea); licența A la sursă.
- **Kronos (prin centru):** `surse_zero.json` cu rafturile noi; predicția §9.7; textul §9 fixat; scurgerile R4 zero + CM-1.

## Blocaje / nevoie de Adrian
- Aștept da (prin centru, `REGULI.md` §7): descărcarea paginilor sursei A pe TUF (pasul 2), după hartă și regula fixată.
