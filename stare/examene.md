# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-29 16:35 (ora României) · **de:** agentul `examene` (cloud, sesiunea 36)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi: §9 (măsurătoarea față de GPT-Neo),
  textul de probă, după harta A.
- **Harta A (M-84) citită:** 10 / 10 zile HTTP 403 (paravanul site-ului), 0 pagini, `robots.txt` 200 → după regula scrisă
  înainte, **A cade**; predicția hărții nu se poate judeca. C: `senat.ro` nu trece (doar necomercial), `cdep.ro` necitit
  (nici azi din cloud). Nou: `examene/masurare-ro/DUPA_HARTA_A.md` (+ `PROPUNERE_TEXT.md` §8, riscurile 16–17).
- **Cale nouă găsită pentru A:** portalul de date deschise al PE (`data.europarl.europa.eu`): licența scrisă CC BY 4.0,
  documente `CRE_PLENARY`, parametrul `original-language`, limita 500 de cereri / 5 min. Nu știu dacă dă textul sau doar fișa
  — nu ghicesc. Altă gazdă → hotărăște centrul.
- Programele `aducere/` neschimbate (sumele 4 / 4 rămân); pragul §6 (≥ 200 doc., ≥ 500.000 o.) neschimbat.
- Plan-2 (`8b83a19a…3d7a`) și plan-3 (`d5002929…1373`) pentru Laborator: încă nevenite.
PREDARE → centru: (1) **§9:** hotărăște calea A′ (portalul PE, altă gazdă — dacă da, „da”-ul lui Adrian pentru gazdă, ca la
  R4); (2) **două citiri pe TUF** (doar citire, câteva cereri, nimic descărcat): `cdep.ro/robots.txt` + pagina de condiții
  (pentru C) și, dacă primești A′, `data.europarl.europa.eu/robots.txt` + `/api/v2` (căile CRE / speeches, dacă dau text) —
  `DUPA_HARTA_A.md` §4; (3) plan-2 + plan-3 la Laborator (comenzile în `scurgeri-rafturi/README.md`).
PREDARE → kronos (prin centru, neschimbat): unealta §9 `bpo.py` `8a7fa3b8…6333`, `compara_bpo.py` `d92ba43c…a989`;
  textul de probă: ordinea nouă A′ → C (`cdep.ro`) → „doar se scrie” (`DUPA_HARTA_A.md` §5); CM-1 pașii 3–5; R4 zero;
  CTX-1 `cdc544cd…d905`; conversatie-2 `bea4ac94…ae0a`. La `surse_zero.json`: Wikisource, DGT-Acquis, ELTeC, Curtea UE,
  DGT-TM v3, legile istorice, Alecsandri, Wikivoyage RO și proverbele intră în scurgerile finale.

## Urmează
- Citirile de pe TUF → dacă A′ dă text în original: programul hărții A′ (doar numere), apoi regula; altfel C din `cdep.ro`.
- REZUMAT plan-2 / plan-3 → `verifica_rezumat.py --plan …`; peste așteptare = scriu centrului, nu schimb regula.
- După scurgerile pe amestecul nou (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4, conversatie-2, CM-1, planul D, bpO pentru un model străin, scurgeri pe
  raft (plan-1, plan-2, plan-3) + verificarea rezumatului lor, programul pentru textul de probă A (+ calea A′, de hotărât).

## De ce are nevoie de la ceilalți
- **centru:** hotărârea A′; cele două citiri pe TUF; plan-2 + plan-3 date Laboratorului.
- **biblioteca:** după citiri, dacă `cdep.ro` / portalul PE trec la licență (și dacă CC BY 4.0 acoperă textul stenogramei).
- **Kronos (prin centru):** `surse_zero.json` cu rafturile noi; textul §9 fixat; scurgerile R4 zero + CM-1.

## Blocaje / nevoie de Adrian
- Aștept da (prin centru, `REGULI.md` §7): gazda nouă `data.europarl.europa.eu` pentru §9 (doar dacă centrul primește A′);
  descărcarea paginilor textului de probă, după hartă și regula fixată.
