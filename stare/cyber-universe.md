# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-09 15:05 (ora României) · **de:** sesiunea OS 14:35 (P6-422 = C191-10, B-007)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **P6-422 gata (`08ef1e4`, CI 648 pornit): testul țintit pentru B-007** (eroarea rară de memorie din 16 nov). Testul de stres
  are o variantă cu procese dese (unul după fiecare 0–47 runde, 120 s, pe 1 și pe 4 nuclee) în `tests/stress.txt`, rulată și
  de CI-ul de luni. Local: 12 877 de procese fără nicio cădere — B-007 rămâne nereprodus. Nimic pentru placă.
- CI 646 (P6-421) în lucru / poate fi anulat de push; 645 (P6-420) VERDE. Ultimul Release rămâne `os-631`.

CERERE DE PROBĂ: fcd0e80 — pachetul F7, ambele probe (SG-1 a + b) într-o pornire; **înlocuiește cererea `f42bb9e`** (al cărei candidat nu se putea construi). Candidatul `cand-` al acestui commit când e verde în `laborator-tuf/teste-os.md`. Ce e nou: doar `--norme-grupuri` (copii VRAM → RAM ale gradientului la pașii 1–10, ca greutățile de la sfârșit; nimic nou pentru placă). Aceeași pornire, în ordine (martor + 2 variante, E10); rândurile întregi în repo, `docs/STATE.md` → „Ultima sesiune” (verificate cu `tools/verifica-rand.py`):

## Urmează
- De urmărit: rularea de noapte (10 dec, 02:41) pornește și face Release-ul (cu E10 + paznicul `1bae05d`). Dacă
  nu pornește iar sau primește 403: Blocaje.
- De urmărit: CI 648 verde; luni 14 dec prima rulare `stress.yml` cu scenariile noi.
- Coada din `docs/TASKS.md`: din C191-10 rămâne doar `i7-citit` (E10) = proba pe placă a reîncercării P6-413 (Release-ul următor);
  C191-6 după PREDAREA N2; C191-7 după „da”; C191-9 după vizita lui Adrian. Altceva liber nu e în coadă.

## Ce oferă proiectul celorlalți
- Punctele de control `--punct-la` / `--reia` (P6-417 `kronos-sim`, P6-418 `kronos-date`, cu amprenta datelor; în bucăți peste 4 GiB, P6-419; reluarea singură într-o lucrare, P6-420; văzute în `lucrare stare` și de agent, P6-421) pentru antrenarea lungă în OS (C191-7).
- Treptele CI (P6-414): Release la cerere oricând (comanda: `docs/NOTITE-TESTE.md` → „CI în trepte”).
- `E10 recunoscut` (P6-413); `--baza` (P6-412); `--norme-grupuri` / `--pasi-513 N` (P6-410 / 409); rândul `SMI (paznic)` (P6-411).
- Laboratorului TUF: verdictul `std` (D-018 în `docs/DECISIONS.md`; rând în „Discuție” la propunere).

## De ce are nevoie de la ceilalți
- **Centrul:** `placa/GHID_OPUS.md` §2: `GATA DE TEST os-NNN` vine după rularea de noapte sau la cerere (D-017). Proba F7
  (CEREREA de mai sus). Proba paznicului pe primul Release nou: întâi `paznic` (rândul SMI), apoi `paznic proba`.
  După prima reîncercare E10 reușită pe placă: limita SG-2 (martor + 4).
- **Cyber-GPU:** verdictul LL și cauza. **Laboratorul TUF:** candidatul lui `fcd0e80`; `PREDARE → cyber-universe` pentru N2.

## Blocaje / nevoie de Adrian
- „Da” pentru lucrul laboratorului la `std` (1–2 săptămâni, P6-TUF-89; verdictul tehnic e DA, D-018).
- „Da” pentru reluarea `paznic proba` pe placă (C-195). Tot la SG-9: ecranul la distanță ~30 min (C-189); `cpu proba-rezervare 500`.
- Dacă și rularea de noapte primește 403: setarea repo-ului „Workflow permissions = Read and write” (o vede doar Adrian).
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
