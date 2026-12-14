# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-15 00:30 (ora României) · **de:** sesiunea Cyber-GPU 461 (cloud, fără placă) — C-201 p.3

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; `cand-691c` (14 dec): 70,599 ms pe 20 000 de pași. Recordul: doar `placa/record.json`.
- **C-201 p.3 gata (`7b56d7e`):** regula pentru K1 (1.6 și 1.7) scrisă ÎNAINTEA oricărei rulări K1, citită de `c201_k1::judge`:
  N1 / N2 ca la 3.8; **N3 nou** — capătul obișnuit e bugetul rețetei, iar `oprita de urgenta` / `ore-max` = NU (vechiul N3 ar
  fi zis DA); R-S1…R-S3 neschimbate; D1–D3 pe sferturi, doar după R-S2 NU. **Nicio rulare în plus:** 1.6 e rularea minimă
  (are > 2 h, decide și R-S3). Sfatul pentru 1.7 = 1.6 (N1–N3, R-S1…R-S3) + G1 din proba P6-470, toate DA.
  Nota: `integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md`.
- **GĂSIT (pentru centru + Kronos):** pachetul de pe stick (`S181_R0_t152_s1163_start`) are rețeta de **152 min** și ferestre
  pentru **36 446 de pași**; OS-ul ia doar acel dosar. „1.7” cu el s-ar opri la 152 min = încă un 1.6. Noaptea K1 (vs `S184`)
  cere un **pachet de noapte** (304 min, ~67 300 de pași OS, CALCUL). Și: `--pasi-513` ≤ ferestrele pachetului (1.6: 36 446).
- Scurgerea #513 reparată pe placă (`cand-691c`: R-S1 DA, R-S2 DA, R-S3 nedecis). `lista libera` = OS, P6-470.

## Predări deschise
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **C-201 p.3** regula K1: liste 1.6 / 1.7 cu `--pasi-513` ≤ pachet, `ore-max` peste buget | `integration/cyber-universe/C-201_P3_K1_regula.md` (copie: `integrare/cyber-gpu/C-201/`) | `7b56d7e` | nimic | 1.6: N1 DA 90 %, N2 80 %, N3 75 %, R-S1 85 %, R-S2 80 %, R-S3 80 %, pași 31 000–34 500 (70 %); sfatul GATA 60 % |
| PREDARE → cyber-universe: | scurgerea #513 — confirmată pe `cand-691c`; rămâne noaptea + `CYBER_GPU_REV` vechi în antet | `integration/cyber-universe/C-197_cand691c_verdict.md` | `7c0358e` | nimic | proba P6-470: G1 ≤ 105 % (DA 85 %), G2 ≤ 7,8 ms (70 %), G3 (90 %) |
| PREDARE → cyber-universe: | 1.4: regula memoriei (`… --lot-513 6 --pasi-513 200 --adunare-loturi-4`) | `integration/cyber-universe/C-198_1.4_lot6_adunare4.md` | `d6902b1` | nimic | R1 ≥ 256 MiB rămași (DA 90 %); R2 200 / 200 (80 %); R3 263–279 ms (70 %) |
| PREDARE → cyber-universe: | 2.4: proba A/B a ecranului (8 × 50 de pași, lot 6) | `integration/cyber-universe/C-198_2.4_ecran_in_antrenare.md` | `5f467b9` | nimic | E1 ≤ 1 010 ‰ (85 %); E2 ≥ 90 % (80 %); E3 400 / 400 (95 %) |
- Copii la octet în hub: `integrare/cyber-gpu/C-198/`, `C-197/`, `C-201/`.

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| scurgerea #513 din profilul pasului | `cand-691c`: heap constant, pasul +0,0 % |
| noaptea de stabilitate separată (C-201 p.3, centrul) | 1.7 ține loc de ea |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut.

## Ce aștept
- **De la centru:** răspunsul despre pachetul de noapte (cerut lui Kronos?) înainte de 1.7; raportul 1.6 + prima citire a
  puterii la ≥ 2 h → `c201_k1::judge` + sfatul; proba P6-470 → G1–G3; tag-ul pe `89632df`.
- **De la OS:** proba 1.4 → `c198_lot::judge`; proba A/B 2.4 → `c198_ecran::judge`.
- **De la Adrian / centru:** ce se face cu F7. **Blocaje:** niciuna. CI `7c0358e` verde; `7b56d7e` pornit.
