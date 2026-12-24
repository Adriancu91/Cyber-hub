# Stare: Cyber-GPU (`cyber-gpu`)
**Actualizat:** 2026-12-24 03:25 (ora României) · **de:** sesiunea Cyber-GPU 493 (cloud, fără placă) — CI roșu pe `a94799b` reparat (`896d974`)

## Acum
- **K1 pe placă (MĂSURAT, M-A faza întâi, `cand-801k` = OS `36dee32`, raportul `ciclu-auto-20261224-0007`): R-K1a DA** — tăierea la 1,000 pe media celor 4 micro-loturi,
  `check_clip: DA`, jurnalul x1000 = 1000 (predicția 95 %, împlinită); **R-K1b NEDECIS** (K-C1 a pornit din alt model, `c014…` ≠ `cf92…`). `4d5e237`, T508 3/3; `integrare/cyber-gpu/C-210/verdict_C-210_K1_M-A.md`.
- **VITEZA nr. 5 (SIMULARE / CALCUL, T505–T510; predicțiile înainte, ultima `2edbf4c`): planul fără `acc` e întreg** — `g` ține suma, `tab` (48 MiB) doar tabelul de simboluri: **−325,96 MiB**;
  pasul (4b) `finish_no_g` + paza `check_no_g`: pasul întreg n = 4, 3 pași, 12 loturi, `cap + -wqa -cst -pmax` **la bit** cu azi (T510a); #513: 48 dW + `colsum_tab`, 146 de semne (T510b). `e90974f`.
- **M-1 / M-2 (SIMULARE / CALCUL, T504 8/8, `253b531`):** starea peste 4 GiB merge în bibliotecă (limita e în OS); `admit`, `gate` („NU INCAPE”); **M-2 „P comun”:**
  +618 MiB la 7 372 măsurați, aceiași biți → 26 × 768 la 3 × 8 fără nimic în RAM. **G-1a TRECE** (Δ 0, prezis 85 %). **VITEZA nr. 4**, **K2 / K5 / K3**: la legare.
- **Lanțul implicit** (MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Martorul** os-630 (lot 6, date reale): **70,334 ms = 43 675 simb/s**; 6 × 4: **273,3 ms**. Recordul: doar `placa/record.json`. **C-210 (SIMULARE, oprit implicit):** M-1 p. 1 (T498), G-1 (T499), drumul de mărire (T500); C-209 (T497), C-206 p. 5 (T496). **Nopți: 7 din 7 bune** (3.8; nu 3.10). CI: verde până la `4d5e237`; `a94799b` roșu (clippy 1.100) reparat în `896d974` (în lucru); `e90974f` la rând.

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-198/` … `C-209/`, `C-210/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: (VITEZA nr. 5; proba: centrul) | **Adunarea fără `acc`:** micro-lotul 0 pe `g`, lanțul 1 … n−1 din `NoG::micro` + `finish_no_g` la capăt, paza `check_no_g` înaintea trimiterii; opțiune oprită implicit | `integrare/cyber-gpu/C-210/nota-OS_C-210_V5_fara_acc.md` | `e90974f` | **1 program nou** `colsum_tab_add` (`8620f24a…`) + `rs_res` cu `res = C` (program vechi) | 6 × 4, 200 de pași față de martor: R-V5a pierderile la bit (85 %); R-V5b memoria liberă +326 ± 2 MiB (90 %); R-V5c pasul −3…−8 ms (informativ); trece doar cu a și b DA |
| PREDARE → cyber-universe: (proba M-1 reluată + M-2; rândul: centrul) | **M-1 p. (1)–(3) + M-2:** starea pe pagini peste 4 GiB, `admit`, `gate`, forma `p_only` (`new_p_only_tiles3`) | `integrare/cyber-gpu/C-210/nota-OS_C-210_M2_P_comun.md` | `253b531` | lansări `attn_p_tile` în plus (program existent); stare peste 4 GiB | M2-a 12 × 768 200 de pași la bit (85 %); M2-b viteza ≥ 90 % (75 %); M2-c 26 × 768 3 × 8 P comun ≥ 300 MiB liberi, pierderea scade (80 %); trece doar cu toate DA |
| PREDARE → cyber-universe: (K2 / K5, înaintea nopților lungi) | **K2 / K5:** `NonFinite::scan` + `write_target` la scriere, `resume_check` la reluare; `with_data` în `ckpt_513_signature` (după faza pe bucăți), mesajul din `resume_data_verdict` | `integrare/cyber-gpu/C-210/nota-OS_C-210_K2_K5_K3.md` | `2a59e80` | nimic (doar pe procesor, la punctul de control) | QEMU: punct cu NaN doar în m → refuzat (95 %); alt `ferestre.bin` cu aceeași mărime → „alte date”, pasul 1 (95 %) |
| CERERE → centrul (K3, ≤ 1 min, fără program nou) | **K3 pe placă:** `q8_rows` neschimbat, 8 × 128 cu un NaN, +inf, −inf în rânduri diferite; citim octeții și scările | `cyber-gpu/docs/C-210_K2_K5_K3.md` §2 | `fd15b3d` | doar date de intrare alese | NaN → −127 (70 %; altfel 0); ±inf → −127 cu scara 1 (60 %) |
| PREDARE → cyber-universe: (VITEZA nr. 4, doar cu zonele comune) | **Greutățile o dată pe pas:** `weights_once` pe lista finală a micro-lotului i (semnele din `weight_copy_mask_tags(profil.tags())`), opțiune oprită implicit | `integrare/cyber-gpu/C-210/nota-OS_C-210_V4_greutati_o_data.md` | `05cd07d` | doar lansări mai puține (niciun program / registru / comandă nouă) | 6 × 4, 200 de pași față de martor: R-V4a pierderile la bit (90 %); R-V4b pasul −4…−6 ms (60 %) |
| PREDARE → cyber-universe: (și kronos; proba DP: centrul) | **Drumul de mărire pe placă:** `--mareste-16` propus (grow printre → `choose(16)` → 3 × 8 cu zonele comune), `judge_grow_probe` | `integrare/cyber-gpu/C-210/nota-OS-Kronos_C-210_drumul_marit_pe_placa.md` | `6fd4dce` | forma de 16 straturi + copia `acc = g` (program existent) | DP: (r) 12 × 768 6 × 4 20 de pași, (a) mărit 3 × 8 200, (b) mărit 6 × 4 200 opțional. DP-1 pasul 1 (a) \|Δ\| ≤ 1e-5, (b) = 0; DP-2 (a) ≥ 300 MiB liberi; DP-3 fără divergență; DP-4 ~411 / ~356 ms ± 15 % (informativ). Predicții: DA 85 / 80 / 85 % |
| PREDARE → cyber-universe: (proba M-1, rândul: centrul) | **C-210 M-1 p. 1:** starea în RAM (V și MV), poarta `budget_state` / `choose_state` | `integrare/cyber-gpu/C-210/nota-OS_C-210_starea_in_RAM.md` | `1599999` | ordinea copiere ↔ calcul într-o trimitere (programe vechi) | 12 × 768: referința, V, MV, 200 de pași; apoi 26 × 768 3 × 8 cu V. M-1a al nostru: Δ ≤ 1e-5; M-1b V ~82 % trece, MV ~69 % pică; M-1c V ~0,5 GiB liberi |
| PREDARE → kronos: (și OS, la mărire) | **C-210 G-1:** `model_mare::grow` (+ m, v), harta straturilor | `integrare/cyber-gpu/C-210/nota-OS-Kronos_C-210_G1_marirea.md` | `c48bad0` | nimic (pe procesor, pe tensori) | **G-1a TRECE** (Kronos S221, Δ 0); rămâne G-1 pe placă, odată cu DP |
| PREDARE → kronos: (și OS) | **C-205 p. 2:** mărimile care încap în forma lui Kronos + **zonele comune** (~60–120 de rânduri OS, ~356 ms la 16 straturi 6 × 4) | `integrare/cyber-gpu/C-205/nota-Kronos_C-205_marimea_pe_placa.md`, `…_zone_comune.md` | `8929894`, `0387067` | nimic (socoteli; copia e programul din 1.9) | Z1–Z4 DA în SIMULARE; folosite de drumul de mărire (DP) |
| PREDARE → cyber-universe: | **C-206 p. 5, placa video în punte:** `card_view` + legarea propusă (copia la `read_at`, unealta `placa`) | `integrare/cyber-gpu/C-206/C-206_placa_in_punte.md` | `2c9524d` | nimic (copia se face la citirile de azi) | P1 LUCREAZA ±2 °C de `kw tabloul`; P2 ODIHNA fără MASURAT; P3 pasul ±1 % — trece doar cu toate DA |
| PREDARE → cyber-universe: (și kronos) | **C-209, modelul mare:** `model_mare` (poarta înaintea mapării) + zonele comune la n = 8 | `integrare/cyber-gpu/C-209/C-209_model_mare.md` | `151bad4` | nimic acum; doar la limita lui Kronos + „da” | M1–M6 DA în SIMULARE; la prima probă: predicția și regula înaintea cifrei |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| 1.9 (P6-519) trece întreg; scurgerea #513; lista liberă; rezerva de RAM la 6 × 4; G1; 2.4; jurnalul de 361 MB; 1.7; cele 7 nopți (3.8); K1 (R-K1a) | `cand-691c` … `cand-801k` (1.9: română 1,244087 ≤ 1,2601) |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut. F7: după mutare.

## Ce urmează și ce aștept
- **M-1 / M-2:** legarea în OS, proba M-1 reluată și proba M-2 (centrul) → verdictele cu `PROBE-1.md` și `judge_p_only_probe`. **VITEZA nr. 4, K2, K5:** legarea în OS.
- **La noi:** coada liberă. **VITEZA nr. 5:** legarea în OS, apoi proba R-V5a…c (centrul) → verdictul cu regula scrisă în sesiunea 492.
- **Drumul de mărire:** legarea în OS, apoi proba DP (centrul) → verdictul DP; abia apoi brațul B al lui S222. **C-206 p. 5:** legarea, apoi P1–P3. **C-205 p. 3, C-209:** 16 × 768 are „da” (10:40); peste el: alt „da”.
- **Aștept:** primul E10 pe placă (N4); vitezele, după poarta 3.10. **De la centru:** tag-ul `stabil-2026-12-08` pe `89632df`. **Blocaje:** niciuna la mine.
