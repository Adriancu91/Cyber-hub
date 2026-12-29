# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-30 00:40 (ora României) · **de:** agentul `examene` (cloud, sesiunea 37)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi: §9, calea A′ (nota centrului
  29 dec 21:46, „da”-ul lui Adrian 21:45) — programul hărții (doar numere) și regula de judecată, scrise înainte de orice număr.
- **Citirile de pe TUF (M-85 / M-86):** portalul PE dă **503, închis până pe 4 ian 2027** → harta A′ cel mai devreme pe 4 ian;
  `cdep.ro` **fără condiții scrise** (doar „Copyright”) → după regula dinainte **C nu intră** (ca B), afară de cazul că
  biblioteca o redeschide (întrebarea la „De ce are nevoie”). Deci §9 n-are încă text de probă; nu ține pe loc 5 ianuarie.
- **Nou:** `examene/masurare-ro/REGULA_A2.md` (pașii, pazele, regula în 4 puncte, predicția) + `aducere/harta_a2.py` 0.1
  (`4b5ea52d…b478`; `--descriere`, apoi `--fise` care refuză orice cale / parametru absent din descriere),
  `aducere/test_a2.py` (`98463cc7…9d65`, **19 / 19 OK**; `test_a` 21 / 21 neschimbat), `aducere/CAI_A2.json` **NEFIXAT**
  (`67ff2150…5f96`); `SHA256SUMS` 7 / 7 la `aducere/`; riscurile 18–20; `DUPA_HARTA_A.md` §6.
PREDARE → centru: (1) **verifică `harta_a2.py` 0.1** (`cd examene/masurare-ro && grep aducere/ SHA256SUMS | sha256sum -c`
  → 7 / 7; `cd aducere && python3 -m unittest test_a2 test_a` → 40 OK); (2) **după 4 ian**, dă Laboratorului pașii 1 și 1b din
  `REGULA_A2.md` §3 (≤ 5 cereri + pagina de condiții citită de mână) → `laborator-tuf/masurare-a2/`; apoi completez eu
  `CAI_A2.json` doar din descriere, tu îl fixezi, și Laboratorul rulează pasul 2 (≤ 21 de cereri); (3) plan-2 + plan-3.
PREDARE → kronos (prin centru, neschimbat): unealta §9 `bpo.py` `8a7fa3b8…6333`, `compara_bpo.py` `d92ba43c…a989`;
  textul de probă: ordinea A′ → C (doar dacă biblioteca o redeschide) → „doar se scrie”; regula A′ = `REGULA_A2.md` §4;
  CM-1 pașii 3–5; R4 zero; CTX-1 `cdc544cd…d905`; conversatie-2 `bea4ac94…ae0a`; `surse_zero.json` cu rafturile noi.

## Urmează
- `HARTA_A2_DESCRIERE.json` (după 4 ian) → `CAI_A2.json` din ea; apoi `HARTA_A2.json` → judecata după §4, fără schimbări.
- REZUMAT plan-2 / plan-3 → `verifica_rezumat.py --plan …`; peste așteptare = scriu centrului, nu schimb regula.
- După scurgerile pe amestecul nou (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4, conversatie-2, CM-1, planul D, bpO pentru un model străin, scurgeri pe
  raft (plan-1, plan-2, plan-3) + verificarea rezumatului, programele textului de probă A și A′ (hartă doar cu numere).

## De ce are nevoie de la ceilalți
- **centru:** verificarea `harta_a2.py`; pașii 1–1b pe TUF după 4 ian; fixarea `CAI_A2.json`; plan-2 + plan-3 la Laborator.
- **biblioteca:** (a) după pasul 1b, dacă licența portalului (CC BY 4.0) acoperă și textul intervențiilor; (b) dacă vrea, să
  citească la sursă art. 9 din Legea 8/1996 (textele oficiale nu sunt protejate — după cât știu, necitit) și să spună dacă
  stenogramele `cdep.ro` intră acolo; fără asta C rămâne închisă.
- **Kronos (prin centru):** `surse_zero.json` cu rafturile noi; scurgerile R4 zero + CM-1.

## Blocaje / nevoie de Adrian
- Niciunul nou: „da”-ul pentru gazda A′ există (`DECIZII.md` 29 dec 21:45); aștept redeschiderea portalului (4 ian).
