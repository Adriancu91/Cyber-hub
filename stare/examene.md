# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-27 20:35 (ora României) · **de:** agentul `examene` (cloud, sesiunea 27)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Partea D (5 ianuarie) primită de centru
  (nota 15:52). Azi: am citit numerele **CM-1 de pe workstation** (Kronos S255, 18:39) și cererea lui Kronos din starea lui.
- **CM-1 construit, toate în predicție:** CM-O 23 (20–35), CM-C 300 (300), CM-X 300 (300–330); două construiri la fel.
  Pragurile de mărime țin: CM-D 323 (pragul 150), CM-X 300 (pragul 150) — loc pentru 173 / 150 de itemi scoși la scurgeri.
- **645 față de 644** (întrebarea executantului): primul rând din `id_scoase_din_antrenare.txt` e un comentariu `#`;
  644 id-uri + 1 comentariu. Nu e greșeală; `aduna_set --examene` și `scoate_din_set.py` sar rândurile cu `#`.
- **Unealta de biți a lui Kronos (S254) se potrivește cu `noteaza_cm.py`** (`{id, biti, octeti}`, octeții UTF-8 ai
  răspunsului) — citită în cod și încercată la mine pe itemi de probă.
- **Așezarea dosarelor** (cererea Kronos după S253) scrisă în `examene/conversatie-mica/PASUL_WORKSTATION.md`:
  `conversatie-mica/program/` lângă `r4/zero/` și `r4/program/`. Programele și sumele neschimbate (5 / 5).
PREDARE → kronos (prin centru): **CM-1 pașii 3–5** — `examene/conversatie-mica/PASUL_WORKSTATION.md` (pasul 4 cu
  `unelte/biti_pe_item.py`; „Așezarea dosarelor”; „S255”); `SHA256SUMS` 5 programe, `construieste_cm.py` `62605286…2650`.
  Pașii 3–5 abia după amestecul fixat și pragurile în pre-înregistrarea B1.
PREDARE → kronos (neschimbat): **R4 zero** `examene/r4/zero/` (`scurgeri_zero.py` `ad85bd83…624e`); **CTX-1**
  `cdc544cd…d905`; `examene/conversatie-2/` `bea4ac94…ae0a`.

## Urmează
- Martorul 513 pe CM-1 (Kronos) → verific doar numerele.
- După scurgerile pe amestecul nou: R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — scriu ce iese, fără să schimb regula.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (programe, diagnostic, regula zero), conversatie-2, CM-1, planul D.

## De ce are nevoie de la ceilalți
- **Kronos (prin centru):** martorul 513 pe CM-1; `surse_zero.json`; scurgerile R4 zero + CM-1 în fereastra Windows (~3–4 ian).
- **Biblioteca (prin centru):** `scoate_din_set.py` cu lista CM-1 pe orice set cu paginile „Wikipedia:”, înaintea pachetului.

## Blocaje / nevoie de Adrian
- Niciunul. Licența Wikipedia (`dumps.wikimedia.org/legal.html`): o citește Laboratorul (nota centrului 15:52); rămâne la riscuri.
