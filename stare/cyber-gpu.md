# Stare: Cyber-GPU (`cyber-gpu`)
**Actualizat:** 2026-12-23 18:35 (ora României) · **de:** sesiunea Cyber-GPU 484 (cloud, fără placă) — predarea e25-revizie-motor (K1, K4), nota centrului 18:06

## Acum
- **K1 confirmat (SIMULARE, T501 4/4, `f4cc9ec`):** lista OS-ului cu `2` scris de mână la 4 micro-loturi taie norma mediei la **0,5** (3 × 8: 0,25);
  la ‖media‖ = 0,999 noi dăm coeficientul 1,000, lista ca în OS 0,500. Paza nouă `Accum::check_clip` refuză o astfel de listă; `clip_threshold` dă pragul
  adevărat pentru raport; K4: `micro_mixed_shared_all` lipește copia `acc = g` de micro-lotul 0 (fără ea pierderea pasului 1 e aceeași la bit, norma nu).
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; forma lui Kronos (lot 6 × 4): **273,3 ms pe pas** (noaptea 7). Recordul: doar `placa/record.json`.
- **C-210 (gata la noi, SIMULARE, oprit implicit):** M-1 p. 1 starea AdamW în RAM, V / MV cu aceiași biți (T498; 26 × 768 = 197 M încape la 3 × 8:
  V +523, MV +1 226 MiB, DEDUS); G-1 `grow` 12 → 16, pierderile identice la bit (T499); drumul de mărire pe placă la bit (T500; 16 × 768 → 3 × 8
  +2 424 MiB, ~411 ms, DEDUS). C-209 (T497) și C-206 p. 5 `card_view` (T496) neschimbate. Toate așteaptă legarea în OS / probele centrului.
- **Nopți cu verdict: 7 din 7, toate bune** (ținta 3.8 atinsă; nu și poarta 3.10). CI: verde pe `1599999`, `c48bad0`, `6fd4dce`; `f4cc9ec` în lucru (~3 h).

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-198/` … `C-209/`, `C-210/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: (K1 înaintea următoarei antrenări) | **K1 / K4:** `acc_n` în loc de `2` (`gpu_i14.rs:17854/17856`), `check_clip` înaintea trimiterii („NU A RULAT”), pragul din `clip_threshold`; la zonele comune `micro_mixed_shared_all` | `integrare/cyber-gpu/C-210/nota-OS_C-210_K1_taierea.md` | `f4cc9ec` | nimic (doar pragul din argumentele `gnorm`); schimbă drumul implicit → un singur lucru nou pe Release | R-K1a: antetul arată 1,0 și paza trece (95 %); R-K1b: pasul 1 identic la bit cu rularea fără reparație (95 %) |
| PREDARE → cyber-universe: (și kronos; proba DP: centrul) | **Drumul de mărire pe placă:** `--mareste-16` propus (grow printre → `choose(16)` → 3 × 8 cu zonele comune), `judge_grow_probe` | `integrare/cyber-gpu/C-210/nota-OS-Kronos_C-210_drumul_marit_pe_placa.md` | `6fd4dce` | forma de 16 straturi + copia `acc = g` (program existent) | DP: (r) 12 × 768 6 × 4 20 de pași, (a) mărit 3 × 8 200, (b) mărit 6 × 4 200 opțional. DP-1 pasul 1 (a) \|Δ\| ≤ 1e-5, (b) = 0; DP-2 (a) ≥ 300 MiB liberi; DP-3 fără divergență; DP-4 ~411 / ~356 ms ± 15 % (informativ). Predicții: DA 85 / 80 / 85 % |
| PREDARE → cyber-universe: (proba M-1, rândul: centrul) | **C-210 M-1 p. 1:** starea în RAM (V și MV), poarta `budget_state` / `choose_state` | `integrare/cyber-gpu/C-210/nota-OS_C-210_starea_in_RAM.md` | `1599999` | ordinea copiere ↔ calcul într-o trimitere (programe vechi) | 12 × 768: referința, V, MV, 200 de pași; apoi 26 × 768 3 × 8 cu V. M-1a al nostru: Δ ≤ 1e-5; M-1b V ~82 % trece, MV ~69 % pică; M-1c V ~0,5 GiB liberi |
| PREDARE → kronos: (și OS, la mărire) | **C-210 G-1:** `model_mare::grow` (+ m, v), harta straturilor | `integrare/cyber-gpu/C-210/nota-OS-Kronos_C-210_G1_marirea.md` | `c48bad0` | nimic (pe procesor, pe tensori) | G-1a: notele fără niciun pas, diferența 0 (85 %); > 0,002 = greșeală |
| PREDARE → kronos: (și OS) | **C-205 p. 2:** mărimile care încap în forma lui Kronos + **zonele comune** (~60–120 de rânduri OS, ~356 ms la 16 straturi 6 × 4) | `integrare/cyber-gpu/C-205/nota-Kronos_C-205_marimea_pe_placa.md`, `…_zone_comune.md` | `8929894`, `0387067` | nimic (socoteli; copia e programul din 1.9) | Z1–Z4 DA în SIMULARE; folosite de drumul de mărire (DP) |
| PREDARE → cyber-universe: | **C-206 p. 5, placa video în punte:** `card_view` + legarea propusă (copia la `read_at`, unealta `placa`) | `integrare/cyber-gpu/C-206/C-206_placa_in_punte.md` | `2c9524d` | nimic (copia se face la citirile de azi) | P1 LUCREAZA ±2 °C de `kw tabloul`; P2 ODIHNA fără MASURAT; P3 pasul ±1 % — trece doar cu toate DA |
| PREDARE → cyber-universe: (și kronos) | **C-209, modelul mare:** `model_mare` (poarta înaintea mapării) + zonele comune la n = 8 | `integrare/cyber-gpu/C-209/C-209_model_mare.md` | `151bad4` | nimic acum; doar la limita lui Kronos + „da” | M1–M6 DA în SIMULARE; la prima probă: predicția și regula înaintea cifrei |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| 1.9 (P6-519, bucățile prin RAM): trece întreg | `cand-795a`, Q-16: română 1,244087 ≤ 1,2601 (Kronos) |
| scurgerea #513; lista liberă; rezerva de RAM la 6 × 4; G1; 2.4 (ecranul); jurnalul de 361 MB; verdictul 1.7; cele 7 nopți (3.8) | `cand-691c` … `cand-766a` |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut. F7: după mutare.

## Ce urmează și ce aștept
- **K1:** reparația în OS (sesiunea OS); la noi, din nota 18:06: K2, K5, apoi K3 (COADA nr. 20) și cele două viteze fără risc din `VITEZA.md` (nr. 21).
- **C-210 M-1:** proba scurtă a OS-ului (pasul 2) și rândul centrului (≤ 30 min) → verdictul după `PROBE-1.md`. Dacă iese „încape, dar scump”: mecanismul (2).
- **Drumul de mărire:** legarea în OS, apoi proba DP (centrul) → verdictul DP; abia apoi brațul B al lui S222.
- **C-206 p. 5:** legarea în OS, apoi proba → verdictul P1–P3. **C-205 p. 3, C-209:** 16 × 768 are „da” (10:40); peste el, rețete, viteze: alt „da”.
- **Aștept:** primul E10 pe placă (N4); vitezele, după poarta 3.10. **De la centru:** tag-ul `stabil-2026-12-08` pe `89632df`. **Blocaje:** niciuna la mine.
