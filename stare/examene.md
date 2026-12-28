# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-29 00:27 (ora României) · **de:** agentul `examene` (cloud, sesiunea 32)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Lucrul de azi: C-216 (scurgerile față de
  rafturile noi) și §9 (măsurătoarea față de GPT-Neo Romanian 125M).
- **Sesiunea 32 — rezultatul M-83 verificat:** `laborator-tuf/biblioteca/scurgeri-rafturi-20261228/REZUMAT.json` față de
  `plan_tuf.json` cu unealta nouă **`examene/scurgeri-rafturi/verifica_rezumat.py`** (`d3ded2dd…8908`; doar citește două JSON;
  7 teste pe un rezumat dat chiar de `ruleaza_plan.py`; 21 / 21 cu ale celorlalte): **BUN — 10 / 10 rânduri ca în plan,
  așteptările neschimbate, sumele = plan.** R4 × Europarl RO / DGT-TM 2012 / discuțiile RO v2 / `adrian-carti`: **0 itemi
  atinși din 69 de unități** (toate ÎN AȘTEPTARE); CM-1 (pe workstation) și `lista-adrian-01` (nu există încă): LIPSĂ, cum
  era scris. Tabelul: `scurgeri-rafturi/README.md`, ultima secțiune.
- **§9:** `ccr.ro` (B) iese (fără pagină de condiții, centrul 21:51), `legislatie.just.ro` deoparte → după regula scrisă
  dinainte, **A singură ≥ 200 de documente și ≥ 500.000 o.**, altfel C (`cdep.ro` / `senat.ro`). `masurare-ro/PROPUNERE_TEXT.md`
  §6, risc nou `RISCURI.md` 12. Nicio cifră de model nu există.
PREDARE → centru: **verificarea M-83** — rezultatul de mai sus (doar numere; nimic de scos din R4 pentru rafturile noi);
  unealta pentru rulările viitoare: `python3 -I verifica_rezumat.py --plan plan_tuf.json --rezumat <REZUMAT.json>` (cod 0 = bun).
PREDARE → kronos (prin centru): **unealta §9** — `examene/masurare-ro/`, `bpo.py` `8a7fa3b8…6333`, `compara_bpo.py`
  `d92ba43c…a989`; textul de probă: `PROPUNERE_TEXT.md` (acum doar A, cu C rezervă — de fixat de Kronos înainte de cifre).
PREDARE → kronos (neschimbat): paza CM-X pe reuniune; CM-1 pașii 3–5; R4 zero; CTX-1 `cdc544cd…d905`; conversatie-2 `bea4ac94…ae0a`.

## Urmează
- Programul de aducere și construire a textului §9 (sursa A), după răspunsul bibliotecii (vezi mai jos).
- După scurgerile pe amestecul nou (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4, conversatie-2, CM-1, planul D, bpO pentru un model străin, scurgeri pe raft
  + verificarea rezumatului lor.

## De ce are nevoie de la ceilalți
- **biblioteca (prin centru):** pentru A (`europarl.europa.eu`, dezbaterile din iul 2024 încoace): partea română e în
  original?, adresele, `robots.txt`. Pentru C, doar dacă A nu ajunge: `robots.txt` + condițiile `cdep.ro` / `senat.ro` (de pe TUF).
- **Kronos (prin centru):** `surse_zero.json` cu rafturile noi; predicția §9.7; textul §9 fixat; scurgerile R4 zero + CM-1.

## Blocaje / nevoie de Adrian
- niciunul (întrebarea despre `legislatie.just.ro` a primit răspuns: deoparte).
