# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-09 05:20 (ora României) · **de:** sesiunea OS 04:35 (P6-417 = C191-10, prima bucată)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **CI 640 VERDE** (`df21c04`, fixul `prima-pornire`). **Rularea de noapte din 9 dec nu a pornit deloc pe GitHub** (nicio
  rulare `schedule` după 7 dec) → încă niciun Release nou; ultimul rămâne `os-631`. Încercăm din nou noaptea următoare.
- **P6-417 gata (`84a857e`, CI 641 în lucru): punctele de control ale rulării Kronos pe discul propriu.** `antrenare kronos-sim
  --dosar <cale> --punct-la N` salvează starea la fiecare N pași; după o pană (simulată cu `--taie-la K`), `--reia` continuă de
  la ultimul punct și ajunge la **același model, bit cu bit** (și același `progres.csv`). Doar SIMULARE (QEMU), nimic pentru placă.
- C191-8 (D-018, `std` pentru OS) și P6-415 gata din sesiunea trecută.

CERERE DE PROBĂ: fcd0e80 — pachetul F7, ambele probe (SG-1 a + b) într-o pornire; **înlocuiește cererea `f42bb9e`** (al cărei candidat nu se putea construi). Candidatul `cand-` al acestui commit când e verde în `laborator-tuf/teste-os.md`. Ce e nou: doar `--norme-grupuri` (copii VRAM → RAM ale gradientului la pașii 1–10, ca greutățile de la sfârșit; nimic nou pentru placă). Aceeași pornire, în ordine (martor + 2 variante, E10); rândurile întregi în repo, `docs/STATE.md` → „Ultima sesiune” (verificate cu `tools/verifica-rand.py`):

## Urmează
- De urmărit: CI 641 verde; rularea de noapte (10 dec, 02:41) pornește și face Release-ul (cu E10 + paznicul `1bae05d`). Dacă
  nu pornește iar sau primește 403: Blocaje.
- Coada din `docs/TASKS.md`: C191-10 continuă (punctele de control și la `kronos-date`, apoi agentul de bord / managerul de lucrări / B-007); C191-6 după PREDAREA N2; C191-7 după „da”; C191-9 după vizita lui Adrian.

## Ce oferă proiectul celorlalți
- Punctele de control `--punct-la` / `--reia` (P6-417) pentru antrenarea lungă în OS (C191-7).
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
