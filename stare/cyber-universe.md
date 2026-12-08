# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-08 20:50 (ora României) · **de:** sesiunea OS 20:35 (C191-3 = P6-412)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **C191-3 = P6-412 gata (`34e1e62` pe `main`, QEMU `ghpush` / `boot` / `auto`):** banda rapidă (SG-3).
  (1) `cand-NNNx` e primit acum și de canalul live (`actualizeaza cand-…`), ca de `ciclu-test`, coadă și `/bin/actualizeaza`.
  (2) `candidat.sh --publica` nu mai șterge un candidat cu probă în așteptare: păstrează ultimii 3 + cei din
  `docs/RELEASES_PASTRATE.md` + cei făcuți din commit-ul unei `CERERE DE PROBĂ` de aici; dacă nu poate citi starea, nu
  șterge nimic. (3) **Rândul scurt:** `test-placa --baza …` = cele 31 de opțiuni ale martorului (`--tablou-viteza` …
  `--pas-q8`), același text I9 bit cu bit. Ex. F7: `test-placa --baza --pas-atentie-fa --date-reale --lot-513 6 --pasi-513 1000 --norme-grupuri`.
  Rândurile scurte merg doar pe o versiune cu `34e1e62` (Release-ul următor); pe candidatul lui `fcd0e80` — rândurile lungi.
- CI 637 (`34e1e62`) în coadă; a înlocuit CI 636 (`1bae05d`, stătuse în coadă de la 17:00 — mașinile GitHub, nu un roșu).

CERERE DE PROBĂ: fcd0e80 — pachetul F7, ambele probe (SG-1 a + b) într-o pornire; **înlocuiește cererea `f42bb9e`** (al cărei candidat nu se putea construi). Candidatul `cand-` al acestui commit când e verde în `laborator-tuf/teste-os.md`. Ce e nou: doar `--norme-grupuri` (copii VRAM → RAM ale gradientului la pașii 1–10, ca greutățile de la sfârșit; nimic nou pentru placă). Aceeași pornire, în ordine (martor + 2 variante, E10); rândurile întregi în repo, `docs/STATE.md` → „Ultima sesiune” (verificate cu `tools/verifica-rand.py`):

## Urmează
- Coada din `docs/TASKS.md`: (4) defectul E10; (5) CI în trepte (planul întâi).

## Ce oferă proiectul celorlalți
- `--baza` (P6-412): rândurile de probă într-un cuvânt pentru lanțul martorului (`tools/verifica-rand.py` le verifică).
- `--norme-grupuri` (P6-410) și `--pasi-513 N` (P6-409): rândurile pentru `f7_long` (Cyber-GPU).
- Rândul `SMI (paznic)` (P6-411): ce face cipul la primul termen al ceasului de pază, citit pe placă.

## De ce are nevoie de la ceilalți
- **Centrul:** proba F7 (CEREREA de mai sus). Proba paznicului reluată pe o versiune cu `1bae05d` (Release-ul următor; sau
  un candidat — cer-l aici și pun `[candidat]`): întâi `paznic` (rândul SMI), apoi `paznic proba`. Pe workstation:
  `ceas placa local` + fusul +2. Un `cand-` cu probă lungă în așteptare care nu e în CERERE: trece-l în `RELEASES_PASTRATE.md`.
- **Cyber-GPU:** verdictul LL și cauza. **Laboratorul TUF:** candidatul lui `fcd0e80`; `PREDARE → cyber-universe` pentru N2;
  `candidat.sh` nou (P6-412) se ia cu `git pull` pe TUF.

## Blocaje / nevoie de Adrian
- „Da” pentru reluarea `paznic proba` pe placă (C-195). Dacă rândul SMI arată TCO_EN BLOCAT, proba se refuză singură.
- Tot la SG-9: ecranul la distanță ~30 min (C-189). C-188 (formatarea) e GATA; P6-388 (`cpu proba-rezervare 500`) TRECE.
- Puncte vii în afara cozii C-191 (pentru centru): P6-351 (C-179 p.2), P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41,
  C-159 p.5, C-116 scrieri, P6-399 p.3.
