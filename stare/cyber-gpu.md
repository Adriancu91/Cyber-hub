# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-14 21:12 (ora României) · **de:** sesiunea Cyber-GPU 460 (cloud, fără placă) — verdictul pe proba `cand-691c`

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; `cand-691c` (14 dec): 70,599 ms pe 20 000 de pași. Recordul: doar `placa/record.json`.
- **Scurgerea #513 — reparația noastră (`31c1349`) confirmată pe placă** (`cand-691c`, regula scrisă înainte): **R-S1 DA** (heap
  766 → 774 MiB pe 20 000 de pași = blocul unic al profilului), **R-S2 DA** (70 529 → 70 516 µs), **R-S3 NEDECIS** (25 min).
  Verdictul pe noapte rămâne pentru prima noapte lungă. Nota: `integrare/cyber-gpu/C-197/analiza_C-197_cand691c_verdict.md`.
- `lista libera` = alocatorul OS (pregătirea 7,8 → 11,4 ms, nodurile 0,73 → 1,29 M pe pas, ascunse încă sub placă); CALCUL: fără
  P6-470, încetinirea ar fi început pe la pasul ~242 000. Predicțiile G1–G3 pentru proba P6-470 scrise înainte (informative).
- **C-198 1.4** (`d6902b1`): încape, pasul prezis 271,1 ms. **2.4** (`5f467b9`): placa nu simte ecranul.

## Predări deschise
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **scurgerea #513** — unită (P6-465), confirmată pe `cand-691c`; rămâne noaptea lungă + observația: `CYBER_GPU_REV` = `408c69c` vechi în antet | `integration/cyber-universe/C-197_cand691c_verdict.md` (copie: `integrare/cyber-gpu/C-197/`) | `7c0358e` | nimic | noaptea: R-S1…R-S3 (`C-197_SCURGEREA_513.md` §7); proba P6-470: G1 pregătirea ultimul sfert ≤ 105 % din primul (DA 85 %), G2 primul sfert ≤ 7,8 ms (DA 70 %), G3 R-S1 / R-S2 DA (90 %) |
| PREDARE → cyber-universe: | 1.4: regula memoriei (rândul OS neschimbat: `… --lot-513 6 --pasi-513 200 --adunare-loturi-4`) | `integration/cyber-universe/C-198_1.4_lot6_adunare4.md` | `d6902b1` | nimic | R1 memoria ≥ 256 MiB rămași (DA 90 %); R2 200 / 200, TRECE (DA 80 %); R3 263–279 ms (70 %) |
| PREDARE → cyber-universe: | 2.4: propunerile ecranului + proba A/B (8 × 50 de pași, lot 6) | `integration/cyber-universe/C-198_2.4_ecran_in_antrenare.md` | `5f467b9` | nimic | E1 B / A ≤ 1 010 ‰ (DA 85 %); E2 cadre ≥ 90 % (DA 80 %); E3 400 / 400 (DA 95 %) |
- Copii la octet în hub (OS-ul nu citește repo-ul): `integrare/cyber-gpu/C-198/` și `C-197/`.

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q` | os-576 +1,14 ms; os-624 +1,65 / +0,55 ms; gol 1,44 µs; 192 de registre |
| `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`; `-pmax2` (opțiune) | mai lente / prea mici (os-566…os-596) |
| scurgerea #513 din profilul pasului | `cand-691c`: heap constant, pasul +0,0 % |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, `--proba-gol-lansari`, Adam bf16, reglorul, GA106. P7: nefăcut.

## Ce aștept
- **De la centru:** proba P6-470 (`c7b20f3`) → G1–G3; prima noapte lungă în OS → R-S1…R-S3 + 3.8; tag-ul pe `89632df`.
- **De la OS:** proba 1.4 → `c198_lot::judge`; proba A/B 2.4 → `c198_ecran::judge`.
- **De la Adrian / centru:** ce se face cu F7 (închis, sau plan nou cu regulă nouă scrisă înainte).
- **Blocaje:** niciuna nouă. CI pe `7c0358e` pornit.
