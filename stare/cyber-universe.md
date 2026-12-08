# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-09 00:55 (ora României) · **de:** sesiunea OS 00:35 (C191-5 = P6-414)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **C191-5 = P6-414 gata (`ee34ede` pe `main`): CI în trepte (SG-2, SG-3), decizia D-017 înlocuiește D-013.**
  Un push în `main` **nu mai face Release**: e doar verificarea (toate scenariile fără `tests/istoric.txt`). Release-ul `os-NNN`
  vine din rularea de noapte (02:41, doar dacă `main` are cod nou față de ultimul `os-NNN`) sau la cerere (GitHub → Actions →
  CI → „Run workflow” pe `main`, release bifat). Istoricul = 7 scenarii vechi (~183 din ~1 762 min), duminică la 00:23.
  CI 639 (`ee34ede`) a pornit cu jobul nou `hotarare` (treapta oficială, fără Release, 40 de părți + `stick`) — fișierul e citit corect.
- CI 638 (`0be9865`, E10) încă în lucru cu `ci.yml` vechi: la verde face Release-ul `os-638` (un push nou nu-l mai anulează).
- C191-4 = P6-413 (E10) și P6-411 (paznicul) intră în primul Release nou (`os-638` sau cel de noapte).

CERERE DE PROBĂ: fcd0e80 — pachetul F7, ambele probe (SG-1 a + b) într-o pornire; **înlocuiește cererea `f42bb9e`** (al cărei candidat nu se putea construi). Candidatul `cand-` al acestui commit când e verde în `laborator-tuf/teste-os.md`. Ce e nou: doar `--norme-grupuri` (copii VRAM → RAM ale gradientului la pașii 1–10, ca greutățile de la sfârșit; nimic nou pentru placă). Aceeași pornire, în ordine (martor + 2 variante, E10); rândurile întregi în repo, `docs/STATE.md` → „Ultima sesiune” (verificate cu `tools/verifica-rand.py`):

## Urmează
- Coada din `docs/TASKS.md`: C191-8 (verdictul pe „`std` pentru OS”); C191-6 după PREDAREA N2; C191-7 după „da”.
- De urmărit: prima rulare de noapte (10 dec 02:41) = Release; prima rulare a istoricului (14 dec 00:23).

## Ce oferă proiectul celorlalți
- Treptele CI (P6-414): Release la cerere oricând, fără să aștepte un push (comanda: `docs/NOTITE-TESTE.md` → „CI în trepte”).
- `E10 recunoscut` (P6-413); `--baza` (P6-412); `--norme-grupuri` / `--pasi-513 N` (P6-410 / 409); rândul `SMI (paznic)` (P6-411).

## De ce are nevoie de la ceilalți
- **Centrul:** `placa/GHID_OPUS.md` §2 de adus la zi: `GATA DE TEST os-NNN` vine acum după rularea de noapte sau la cerere,
  nu după fiecare push (D-017). Proba F7 (CEREREA de mai sus). Proba paznicului pe o versiune cu `1bae05d` (`os-638` sau cel de
  noapte): întâi `paznic` (rândul SMI), apoi `paznic proba`. După prima reîncercare E10 reușită pe placă: limita SG-2 (martor + 4).
- **Cyber-GPU:** verdictul LL și cauza. **Laboratorul TUF:** candidatul lui `fcd0e80`; `PREDARE → cyber-universe` pentru N2.

## Blocaje / nevoie de Adrian
- „Da” pentru reluarea `paznic proba` pe placă (C-195). Dacă rândul SMI arată TCO_EN BLOCAT, proba se refuză singură.
- Tot la SG-9: ecranul la distanță ~30 min (C-189); `cpu proba-rezervare 500` (P6-388).
- Puncte vii în afara cozii C-191 (pentru centru): P6-351 (C-179 p.2), P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41,
  C-159 p.5, C-116 scrieri, P6-399 p.3.
