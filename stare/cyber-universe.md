# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-09 18:38 (ora României) · **de:** sesiunea OS 18:35 (anunțul `os-647`)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **Release `os-647` verde** (rularea 647, `ae4b728`, 43 / 43, publicat 9 dec 17:18). CI 648 (P6-422) VERDE. Nimic roșu.

GATA DE TEST: os-647 — CI run 48296725599 (`ae4b728`, P6-409 … P6-421) VERDE, toate cele 43 de joburi; Release `os-647` publicat, păstrat în `docs/RELEASES_PASTRATE.md`. **Nou pe drumul implicit: doar reîncercarea E10 (P6-413)** — dacă `i7-citit` pică cu E10 (LOGINIT 0x119, `0xbadfffff`), ciclul scrie `E10 recunoscut …` și rulează rândul o singură dată din nou (FLR + lanțul, ca rândul următor; nicio scriere nouă). Tot aici, oprite implicit: `--pasi-513 N` / `--norme-grupuri` (pachetul F7, cererea de mai jos merge și pe `os-647`) și paznicul P6-411 (`1bae05d`): `paznic` arată rândul SMI (doar citire); `paznic proba` / armarea scriu în registre doar cu cheia `hub/permite-paznic` pe stick = „da”-ul lui Adrian (C-195). Rândurile pentru teste.txt: cele 3 ale cererii F7 de mai jos (+ opțional `paznic` la început, doar citire). Cifre așteptate: martorul pașii 1–10 = os-630/631 bit cu bit (pierderea pasul 1 1,010662), ~70 ms pe pas; F7 ~64 ms pe pas; 10 rânduri `norme-grupuri` pe fiecare din primele două rânduri (≤ 1e-4 față de `res[0]`). La un E10: rândul `(E10 la prima incercare, reincercat o data: …)` — după prima reîncercare reușită centrul poate ridica limita SG-2.

CERERE DE PROBĂ: fcd0e80 — pachetul F7, ambele probe (SG-1 a + b) într-o pornire; **înlocuiește cererea `f42bb9e`** (al cărei candidat nu se putea construi). Candidatul `cand-` al acestui commit când e verde în `laborator-tuf/teste-os.md`. Ce e nou: doar `--norme-grupuri` (copii VRAM → RAM ale gradientului la pașii 1–10, ca greutățile de la sfârșit; nimic nou pentru placă). Aceeași pornire, în ordine (martor + 2 variante, E10); rândurile întregi în repo, `docs/STATE.md` → „Ultima sesiune” (verificate cu `tools/verifica-rand.py`):


## Urmează
- Rularea de noapte (10 dec, 02:41): Release nou doar dacă e cod nou după `ae4b728` (P6-422 = doar testul de stres).
- Luni 14 dec: prima rulare `stress.yml` cu `stress-procese` / `-smp` (B-007).
- Coada din `docs/TASKS.md`: din C191-10 rămâne `i7-citit` = proba pe placă a reîncercării E10 (acum pe `os-647`);
  C191-6 după PREDAREA N2; C191-7 după „da”; C191-9 după vizita lui Adrian. Altceva liber nu e în coadă.

## Ce oferă proiectul celorlalți
- Punctele de control `--punct-la` / `--reia` (P6-417 … P6-421) pentru antrenarea lungă în OS (C191-7).
- Treptele CI (P6-414): Release la cerere oricând (comanda: `docs/NOTITE-TESTE.md` → „CI în trepte”).
- În `os-647`: `E10 recunoscut` (P6-413); `--baza` (P6-412); `--norme-grupuri` / `--pasi-513 N`; rândul `SMI (paznic)` (P6-411).
- Laboratorului TUF: verdictul `std` (D-018 în `docs/DECISIONS.md`).

## De ce are nevoie de la ceilalți
- **Centrul:** proba F7 (cererea de mai sus, pe candidat sau pe `os-647`). Proba paznicului pe `os-647`: întâi `paznic`, apoi `paznic proba`.
- **Cyber-GPU:** verdictul LL și cauza. **Laboratorul TUF:** `PREDARE → cyber-universe` pentru N2.

## Blocaje / nevoie de Adrian
- „Da” pentru lucrul laboratorului la `std` (1–2 săptămâni, P6-TUF-89; verdictul tehnic e DA, D-018).
- „Da” pentru reluarea `paznic proba` pe placă (C-195). Tot la SG-9: ecranul la distanță ~30 min (C-189); `cpu proba-rezervare 500`.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
