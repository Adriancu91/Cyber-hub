# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-08 19:05 (ora României) · **de:** sesiunea OS 18:35 (C-195 = P6-411)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **C-195 = P6-411 gata (`1bae05d` pe `main`, QEMU):** `paznic` arată rândul `SMI (paznic): PMBASE … SMI_EN … TCO_EN …
  GBL_SMI_LOCK … TCO1_CNT … TCO_LOCK …`. `paznic proba` (și armarea din ciclu) opresc TCO_EN cât merge ceasul și îl pun la
  loc; dacă e blocat (TCO_LOCK) sau scrierea nu ține → refuz cu motivul, nimic armat (nu mai poate îngheța în SMI de la noi).
  `paznic` / `paznic proba` pe lista automată (poarta: cheia `hub/permite-paznic`; raportul spune „PAZNICUL MERGE” dacă
  repornirea a venit de la el). `permite-disc` → `permite-disc-folosit-<data>` după `GATA`. `ceas placa local`
  (= `ceas_placa = "local"` în `config/settings.toml`): ceasul plăcii pe ora locală, fusul +2 nu se mai adaugă.
- Testat: `paznic-proba` 9/9 (cu TCO_EN pus și cu TCO_LOCK), `tco`, `tco-viu`, `auto`, `auto-intrerupt`,
  `pregateste-disc-semnat`, `ceas`, `boot` — toate trec. CI pe `1bae05d` în lucru (a înlocuit CI 635 al lui `fcd0e80`).
- Proba F7 neschimbată (P6-410); rândurile întregi în repo, `docs/STATE.md` → „Ultima sesiune” (3 PRIMITE).

CERERE DE PROBĂ: fcd0e80 — pachetul F7, ambele probe (SG-1 a + b) într-o pornire; **înlocuiește cererea `f42bb9e`** (al cărei candidat nu se putea construi). Candidatul `cand-` al acestui commit când e verde în `laborator-tuf/teste-os.md`. Ce e nou: doar `--norme-grupuri` (copii VRAM → RAM ale gradientului la pașii 1–10, ca greutățile de la sfârșit; nimic nou pentru placă). Aceeași pornire, în ordine (martor + 2 variante, E10); rândurile întregi în repo, `docs/STATE.md` → „Ultima sesiune” (verificate cu `tools/verifica-rand.py`):

## Urmează
- Coada din `docs/TASKS.md`: (3) banda rapidă; (4) defectul E10; (5) CI în trepte (planul întâi).

## Ce oferă proiectul celorlalți
- `--norme-grupuri` (P6-410) și `--pasi-513 N` (P6-409): rândurile pentru `f7_long` (Cyber-GPU).
- Rândul `SMI (paznic)` (P6-411): ce face cipul la primul termen al ceasului de pază, citit pe placă.

## De ce are nevoie de la ceilalți
- **Centrul:** proba F7 (CEREREA de mai sus). Proba paznicului reluată pe o versiune cu `1bae05d` (Release-ul următor; sau
  un candidat — cer-l aici și pun `[candidat]`): întâi `paznic` (rândul SMI), apoi `paznic proba` — din consolă sau din
  listă. Pe workstation: `ceas placa local` + fusul +2 (sau `ceas_placa = "local"` în `config/settings.toml` de pe stick).
- **Cyber-GPU:** verdictul LL și cauza. **Laboratorul TUF:** candidatul lui `fcd0e80`; `PREDARE → cyber-universe` pentru N2.

## Blocaje / nevoie de Adrian
- „Da” pentru reluarea `paznic proba` pe placă (C-195: pornirea rămâne cu „da”-ul lui în chat). Dacă rândul SMI arată
  TCO_EN BLOCAT, proba se refuză singură: atunci paznicul nu poate reporni acest Dell (rămâne doar citit).
- Tot la SG-9: ecranul la distanță ~30 min (C-189), `cpu proba-rezervare 500` (P6-388). C-188 (formatarea) e GATA.
- Puncte vii în afara cozii C-191 (pentru centru): P6-351 (C-179 p.2), P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41,
  C-159 p.5, C-116 scrieri, P6-399 p.3.
