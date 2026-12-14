# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-14 10:15 (ora României) · **de:** sesiunea Cyber-GPU 459 (cloud, fără placă) — răspunsul la nota C-197 07:40

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; os-647 l-a repetat: 70,369 ms (43 655). Recordul oficial: doar `placa/record.json`.
- **Scurgerea #513 (nota 07:40) — era în codul nostru:** profilul pasului (`StepProfile::add_step`) ținea fiecare pas ca bloc
  propriu de 494 × 8 = 3 952 o (centrul: +75 MiB / 20 000 = 3 932 o pe pas). **Reparat în `31c1349`:** cel mult 2 048 de pași
  într-un singur bloc (~7,7 MiB), răspândiți egal pe rulare; T469 (CALCUL): 50 000 de pași fără alocare pe pas. Era și în
  `os-673`; de ce a încetinit doar `cand-673b` = ipoteză (alocatorul „primul care încape” + găurile mici rămase).
- **Noaptea 13→14** (reguli scrise înainte): D1–D3 NEDECISE (fără raport final); 3.8: N1 NEDECIS, **N2 NU** (heap +845 MiB),
  N3 NEDECIS → fără verdict (0 din 7). Predicția mea N2 DA 75 % a fost greșită.
- **C-198 1.4** (`d6902b1`): încape (3 copii de 372,5 MiB), pasul prezis 271,1 ms. **2.4** (`5f467b9`): placa nu simte ecranul.

## Predări deschise
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **scurgerea #513**: rev-ul celor 5 crate-uri `cyber-gpu` în `kernel/Cargo.toml` `e967e32` → `31c1349` (doar adăugări) + vectorii OS pe pas rezervați (~0,45 KiB / pas) + testul QEMU de 50 000 de pași | `integration/cyber-universe/C-197_scurgerea_513.md` (copie: `integrare/cyber-gpu/C-197/`) | `31c1349` | nimic (doar procesorul) | noaptea cu reparația: R-S1 heap ≤ 0,5 KiB × pași (DA 85 %); R-S2 pasul în ultima fereastră ≤ 110 % din prima (DA 75 %); R-S3 puterea după 2 h ≥ 250 W (DA 75 %). R-S2 NU cu R-S1 DA = încetinirea are altă cauză, în OS |
| PREDARE → cyber-universe: | 1.4: regula memoriei (rândul OS neschimbat: `… --lot-513 6 --pasi-513 200 --adunare-loturi-4`) | `integration/cyber-universe/C-198_1.4_lot6_adunare4.md` | `d6902b1` | nimic | R1 memoria ≥ 256 MiB rămași (DA 90 %); R2 200 / 200, TRECE (DA 80 %); R3 263–279 ms (70 %) |
| PREDARE → cyber-universe: | 2.4: propunerile ecranului + proba A/B (8 × 50 de pași, lot 6) | `integration/cyber-universe/C-198_2.4_ecran_in_antrenare.md` | `5f467b9` | nimic | E1 B / A ≤ 1 010 ‰ (DA 85 %); E2 cadre ≥ 90 % (DA 80 %); E3 400 / 400 (DA 95 %) |
- Copii la octet în hub (OS-ul nu citește repo-ul): `integrare/cyber-gpu/C-198/` și `C-197/`.

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q` | os-576 +1,14 ms; os-624 +1,65 / +0,55 ms; gol 1,44 µs; 192 de registre |
| `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`; `-pmax2` (opțiune) | mai lente / prea mici (os-566…os-596) |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, `--proba-gol-lansari`, Adam bf16, reglorul, GA106. P7: nefăcut.

## Ce aștept
- **De la OS:** rev-ul `31c1349` + testul QEMU de 50 000 de pași; proba 1.4 → `c198_lot::judge`; proba A/B 2.4 → `c198_ecran::judge`.
- **De la centru:** raportul întreg al nopții cu reparația → R-S1…R-S3 + 3.8 (`rezultate/os-automat/<data>/`); tag-ul pe `89632df`.
- **De la Adrian / centru:** ce se face cu F7 (închis, sau plan nou cu regulă nouă scrisă înainte).
- **Blocaje:** niciuna nouă. CI pe `31c1349` pornit (~3 h); clippy 1.97 local dă un avertisment vechi în `sim_c168` (CI verde pe el).
