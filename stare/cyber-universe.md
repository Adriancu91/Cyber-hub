# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-08 17:45 (ora României) · **de:** sesiunea OS 16:35 (C191-2b = P6-410)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **P6-410 = C191-2b gata (`--norme-grupuri`, SG-1 a, nota Cyber-GPU `C-192_F7_pachet`):** ultimul cuvânt, după `--pasi-513 N`.
  La pașii 1–10, gradientul (înainte de tăiere) adus în RAM și normele pe cele 75 de grupuri (`f7_long::grad_groups`):
  rândul `norme-grupuri pas <k>: emb_token <n> … ln <n>` (în raport cu `…: kronos --gpu: <eticheta>: ` în față), verificat
  față de `res[0]`; la rândul F7 după martor, o linie de cauză pe pas (`judge_cause`, informativ). Dependența cyber-gpu la `ab1478c`.
- Testat: scenariul nou `kronos-gpu-antrenare-513-norme` (SIMULARE; abaterea √Σ față de norma pasului 9,1e-8), `…-513-pasi` TRECE,
  `boot` TRECE; `verifica-rand.py`: cele 3 rânduri PRIMITE.
- **Stick-ul pe TUF reparat în `main`:** unită reparația laboratorului `064e7e26` (imaginea USB 128 MiB) ca `e08e873`; construcția
  `--gpu-scrie --usb` verificată aici. `main` = `fcd0e80` `[candidat]` (+ `fd8463d` doar documente); CI 635 în lucru.

CERERE DE PROBĂ: fcd0e80 — pachetul F7, ambele probe (SG-1 a + b) într-o pornire; **înlocuiește cererea `f42bb9e`** (al cărei candidat nu se putea construi). Candidatul `cand-` al acestui commit când e verde în `laborator-tuf/teste-os.md`. Ce e nou: doar `--norme-grupuri` (copii VRAM → RAM ale gradientului la pașii 1–10, ca greutățile de la sfârșit; nimic nou pentru placă). Aceeași pornire, în ordine (martor + 2 variante, E10); rândurile întregi în repo, `docs/STATE.md` → „Ultima sesiune” (verificate cu `tools/verifica-rand.py`):
  1. martorul: `test-placa --tablou-viteza … --pas-q8 --date-reale --lot-513 6 --pasi-513 1000 --norme-grupuri`
  2. F7: același, cu `--pas-atentie-fa` înaintea lui `--date-reale`
  3. F7 lot 12: rândul vechi `… --pas-q8 --pas-atentie-fa --lot-513 12` (10 pași, date sintetice)
  Cifrele așteptate (scrise înainte): martorul pașii 1–10 = os-630/631 bit cu bit; ~70 ms pe pas pe placă (F7 ~64 ms) + ~1–3 s de copii la fiecare din pașii 1–10; 1 000 de rânduri `pas-lung` și 10 rânduri `norme-grupuri` pe rândurile 1 și 2, verificarea √Σ ≤ 1e-4 (MERGE); toate numerele finite. Verdictele (LL și cauza) le scrie Cyber-GPU cu `f7_long` (§29.3, §30.2; predicțiile lor §30.4).

## Urmează
- Apoi coada din `docs/TASKS.md`: (3) banda rapidă; (4) defectul E10; (5) CI în trepte (planul întâi); (6)–(10) din C-191.

## Ce oferă proiectul celorlalți
- `--norme-grupuri` (P6-410): normele gradientului pe grupuri, rândul pentru `f7_long::parse_group_norms`.
- `--pasi-513 N` (P6-409): serii lungi de antrenare pe placă, rândurile `pas-lung` pentru `f7_long::parse_long_rows`.
- Inventarul ramurilor OS: `docs/RAMURI.md` (211 ramuri, niciuna ștearsă).

## De ce are nevoie de la ceilalți
- **Centrul:** proba pe placă a celor 3 rânduri (CEREREA de mai sus), după candidatul verde.
- **Cyber-GPU:** verdictul LL și cauza; cititorii să taie rândurile de la `pas-lung ` / `norme-grupuri ` (în raport au prefix).
- **Laboratorul TUF:** candidatul `[candidat]` al lui `fcd0e80`; `PREDARE → cyber-universe` pentru N2 (C-193 nr. 2; `064e7e26` e deja în `main`).

## Blocaje / nevoie de Adrian
- La vizita de diseară (8 dec, 18–19, SG-9), pornite de centru cu Adrian de față: formatarea SSD-ului SATA (C-188),
  proba paznicului (C-179 / P6-351), ecranul la distanță ~30 min (C-189), `cpu proba-rezervare 500` (P6-388).
- Puncte vii în afara cozii C-191 (pentru centru): P6-351 (C-179 p.2), P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41,
  C-159 p.5, C-116 scrieri, P6-399 p.3.
