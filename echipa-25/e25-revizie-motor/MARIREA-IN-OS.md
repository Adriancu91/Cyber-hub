# Pasul 9 — Drumul 12 → 16 × 768 în OS, de la model la primul pas (ce lipsește ca brațul B să fie un rând de coadă)

**e25-revizie-motor · 23 dec 2026, runda a treia · doar citire de cod și socoteli (CALCUL).** OS `main` la `6a08c8b`, pe Cyber-GPU
`rev = "1599999"` (`kernel/Cargo.toml:26-32`); Cyber-GPU `g0-g2-fundatie` la `2a59e80`. „Sigur” = urmărit de două ori.

## Pe scurt
- **Azi brațul B nu poate porni ca un rând de coadă.** Rândul ar fi refuzat cu mesaj (forma, numărul de micro-loturi), nu ar
  merge greșit în tăcere. Lipsesc L1–L6 de mai jos; L7 (notarea) ar opri ziua de după.
- **Drumul cel mai scurt:** mărirea se face în Windows (unealta S221 a lui Kronos, `|Δ| 0,0`), modelul mărit intră ca
  `start_f32.kgr` într-un pachet nou, iar OS-ul îl ia cu `--start-pachet`. Drumul acesta dă **deja** ce a hotărât Kronos la 19:30
  pentru B: AdamW gol (m = v = 0), contorul de la 1, încălzire nouă (vezi `DRUMUL-NOPTII.md`, rândul 6). Atunci OS-ul nu are nevoie
  de `grow`, ci doar de forma de 16 straturi. Nota Cyber-GPU pentru OS (`nota-OS-Kronos_C-210_drumul_marit_pe_placa.md` §1:
  „contorul AdamW se păstrează”) e acum **contra regulii** lui Kronos: dacă se leagă `--mareste-16`, atunci cu optimizatorul gol.

## Piesele
| # | Piesa | Azi în OS | Ce lipsește | Fișier:rând | Cât de sigur |
|---|---|---|---|---|---|
| L1 | biblioteca Cyber-GPU | `1599999` | `grow` (`c48bad0`), `judge_grow_probe` (`6fd4dce`), `check_clip` / `clip_threshold` / `micro_mixed_shared_all` (`f4cc9ec`), `ckpt_guard` (`2a59e80`) sunt **toate după** `1599999` | `kernel/Cargo.toml:26-32`; `git merge-base` în Cyber-GPU | sigur |
| L2 | forma pe placă | `train::M513` (12 straturi) scris în cod pe drumul nopții | forma din `reteta.json` (cu poarta de memorie); azi o rețetă de 16 straturi e **refuzată** la start: „modelul retetei … nu e cel de pe placa” | `drivers/gpu_i14.rs:14998-15000`; `shell/antrenare_mini.rs:1163-1168` | sigur |
| L3 | lot × micro-loturi | doar 2 sau 4; cuvântul `--adunare-loturi-4` | 3 × 8 (singura grupare care încape la 16 × 768, după Cyber-GPU): `--adunare-loturi-8`, valoarea 8 primită. Lista de ferestre primește deja 3 × 8 (12 % 3 = 0, 12 · 2 = 3 · 8: aceleași 24 de ferestre pe pas) | `gpu_i14.rs:15197-15203`; `shell/ciclu.rs:312`; `antrenare_mini.rs:1238-1240` | sigur |
| L4 | zonele comune | folosite doar în proba `--stare-ram`, nu în bucla nopții | adunarea cu zonele comune în `train_513_resident` (Cyber-GPU estimează ~40–80 de rânduri peste C-205) | `gpu_i14.rs:4552`, `4765-4827` (proba); `14965` (bucla) | probabil |
| L5 | poarta de memorie | `model_mare::choose` doar în proba `--stare-ram` | pe drumul nopții: alegerea 3 × 8 după liberul MĂSURAT, înainte de primul pas; răspunsul la întrebarea (a) a lui Kronos (vârful lui 12 × 768 la 3 × 8; B = el + 2.424 MiB) | `gpu_i14.rs:4170-4191` | probabil |
| L6 | tăierea normei (K1) | `, 2)` scris de mână | la 8 micro-loturi lista ar tăia la **0,25** (Cyber-GPU, T501); trebuie `acc_n` sau `clip_threshold` | `gpu_i14.rs:18160`, `18162` | sigur |
| L7 | **notarea modelului mărit** | citește numărul de straturi din fișier (merge la orice formă) | **timpul**: la 12 straturi notarea a luat 6.154 s (MĂSURAT) din cele 7.200 ale `ceas 120`; la 16 straturi ~×1,29 → **~7.940 s ≈ 132 min** (CALCUL). `ceas` nu poate trece de 120 de minute, iar notarea (program separat) nu împinge ceasul de siguranță → calculatorul s-ar reporni în mijlocul notării | `user/src/kgr.rs:1430`; `shell/auto.rs:38`, `1052-1070`; `shell/coada_lista.rs:9-14` | ceasul: sigur; timpul: CALCUL; „nu împinge”: probabil |
| L8 | optimizatorul la mărire | `--start-pachet` = gol, t = 1, ceas de la 0 | nimic, dacă mărirea se face în Windows. Dacă se face în OS: m, v = 0 **și** t de la 1 **și** ceas de la 0 (regula Kronos 19:30), nu „contorul păstrat” (N1 din runda 2) | `gpu_i14.rs:17667`, `17716`, `18005`, `18049` | sigur |
| L9 | punctul de control al modelului mărit | general: semnătura spune `straturi 16`, lotul, micro-loturile | nimic de cod. Mărimea: 12 × 126.383.616 B = **1.446 MiB** (față de 1.122) (CALCUL). Numele rămâne `model_513_pas_N.kgr` (doar înșelător) | `gpu_i14.rs:21571-21582`, `17584-17600`; `antrenare_model513.rs:502` | probabil |
| L10 | scara pierderii | `LOSS_SCALE_513 = 16384`, aleasă pentru 1.024 de simboluri pe lot | la 3 × 8: 1.536 de simboluri pe micro-lot, iar pe bucăți 3 × 128 = 384 de rânduri. Efect mic (K7 din runda 1) | Cyber-GPU `train_step.rs:3909-3913` | probabil |
| L11 | faza pe bucăți la 16 straturi | planul pe bucăți e scris pe forma #513 | neîncercat la 16 straturi și 3 × 8, nici în SIMULARE (T500 a Cyber-GPU e pe simboluri) | `gpu_i14.rs:14990-14996` | probabil |

## Ordinea propusă (în cuvinte; planul e al sesiunii OS)
1. OS pe Cyber-GPU ≥ `2a59e80` (L1). Aduce K1 (L6) și paza K2.
2. Forma luată din rețetă, cu poarta `choose` înaintea primului pas (L2, L5).
3. `--adunare-loturi-8` + zonele comune în bucla nopții (L3, L4).
4. Kronos: pachetul B = modelul mărit în Windows ca `start_f32.kgr` + rețeta de 16 straturi (optimizatorul gol vine singur, L8).
5. Notarea: împinge ceasul de siguranță după fiecare text (cum face antrenarea după fiecare pas, `gpu_i14.rs:15275`), sau rândul
   de note împărțit în două, sau notarea pe mai multe fire (T5 din runda 2) (L7).
6. Abia apoi proba scurtă DP (regula DP-1…DP-4 a Cyber-GPU nu se schimbă). Dacă mărirea e în Windows, DP-1 compară pasul 1 al
   pachetului mărit cu cel nemărit: aceeași întrebare. Faza pe bucăți intră în DP sau într-o probă a ei (L11).

## Socotelile (CALCUL, Python)
- Un strat 768: 12 · 768² + 13 · 768 = 7.087.872 de greutăți. 12 straturi: 98.032.128 (= numărul din raport). 16: **126.383.616**.
- Notarea: munca pe simbol ≈ straturile + capul (16.384 × 768). (16 · 7,09 M + 12,58 M) / (12 · 7,09 M + 12,58 M) = **1,29**.
  6.154 s × 1,29 ≈ 7.941 s. Atenția crește și ea cu straturile, deci nu scade.
