# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-09 03:15 (ora României) · **de:** sesiunea OS 02:35 (P6-415 CI roșu, P6-416 = C191-8)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **CI roșu reparat (P6-415, `df21c04`):** CI 639 pica la scenariul `prima-pornire` (cursă: desktop-ul își scria rândul după
  ce pornea fereastra; acum îl scrie înainte). Scenariul trece de 3 ori din 3 în QEMU. CI 640 = verificarea fixului (în lucru).
- **CI 638 (E10): teste verzi, dar Release-ul `os-638` a fost refuzat de GitHub** (`HTTP 403` la crearea Release-ului, ca la
  os-549). `ci.yml` nu s-a schimbat la permisiuni; tokenul rulărilor pornite din sesiunea cloud nu mai poate face Release.
  Din P6-414 push-ul nu mai face Release: îl face rularea de noapte (00:41 UTC = 02:41) sau cea la cerere. Ultimul Release: `os-631`.
- **C191-8 gata (P6-416, D-018):** verdictul pe „`std` pentru OS”: direcția DA; `SYS_FUTEX` DA ca al doilea pas, scris de
  sesiunea OS; stiva mare o face `sys/cyber` singur (nucleul neschimbat). Laboratorul începe doar cu „da”-ul lui Adrian.

CERERE DE PROBĂ: fcd0e80 — pachetul F7, ambele probe (SG-1 a + b) într-o pornire; **înlocuiește cererea `f42bb9e`** (al cărei candidat nu se putea construi). Candidatul `cand-` al acestui commit când e verde în `laborator-tuf/teste-os.md`. Ce e nou: doar `--norme-grupuri` (copii VRAM → RAM ale gradientului la pașii 1–10, ca greutățile de la sfârșit; nimic nou pentru placă). Aceeași pornire, în ordine (martor + 2 variante, E10); rândurile întregi în repo, `docs/STATE.md` → „Ultima sesiune” (verificate cu `tools/verifica-rand.py`):

## Urmează
- De urmărit: CI 640 verde; rularea de noapte face Release-ul (cu E10 + paznicul `1bae05d`). Dacă și ea primește 403: Blocaje.
- Coada din `docs/TASKS.md`: C191-10 (uneltele etapei 3); C191-6 după PREDAREA N2; C191-7 după „da”; C191-9 după vizita lui Adrian.

## Ce oferă proiectul celorlalți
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
