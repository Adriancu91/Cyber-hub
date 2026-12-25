# `--rata-pe-pas` (P6-612, OS `8da513c4`): citirea de cod, înaintea probei M / Z / O

**Scris:** 2026-12-25 06:38 (ora României), sesiunea 26 a `e25-revizie-motor`. Doar citire de cod (OS `8da513c4` = `main` fără
documente; Cyber-GPU `g0-g2-fundatie`, `run_loop.rs`) și rapoartele V4 din hub. Nicio rulare pe placă. Predicția mea, scrisă
înainte: `PREDICTIE-RATA-PAS.md`. Cuvântul „sigur” = drum urmărit de două ori; „probabil” = o singură citire.

## 1. Pe scurt
- **Cuvântul face ce spune, și numai atât (sigur).** Rata pasului k = `ClockLr::at((k − 1) × 0,275 s)`, aceeași formulă ca la
  ceasul de perete, doar cu alt „acum”. Fără cuvânt, codul și textul raportului rămân octet cu octet cele de azi.
- **Nu scrie nimic în `/disk/antrenare/punct-513/` (sigur):** fără `--punct-513` nu se fac nici dosarul, nici punctul, nici modelul.
- **Golul cel mare (sigur):** proba **nu poate dovedi „la bit”** ce cere R-V4a. Raportul tipărește pierderea și norma cu 6 zecimale,
  iar suma SHA-256 a pierderilor, normelor și greutăților există în cod doar pentru faza pe bucăți, oprită pe rândurile acestea.
  Cyber-GPU a cerut în verdictul V4 „pierderile tipărite cu toate cifrele (sau biții)”; P6-612 n-a adăugat asta.

## 2. Constatările
| # | Fișier și rând (`8da513c4`) | Ce se întâmplă | Sigur / probabil | Propunerea |
|---|---|---|---|---|
| RP-1 | `gpu_i14.rs:22033` (`pas-lung … {:.6} … {:.6}`); `gpu_i14.rs:20723` (SHA-256 doar `if patch_k > 0`); `ciclu.rs:1294` (`--faza-bucati` cere `--punct-513`) și `ciclu.rs:1184` (`--rata-pe-pas` refuzat cu `--punct-513`) | Pierderile și normele pașilor 2–200 apar doar cu 6 zecimale. La pierderi de 9,7–11,4, un pas al numărului pe 32 de biți e ~0,95e-6, deci 6 zecimale ≈ 1 pas: două numere vecine pot da același text. La norme de ~0,15 (spre pasul 200, la V4 0,1528) un pas e ~1,5e-8, deci 6 zecimale ascund **~67 de pași**. Suma SHA-256 care ar fi dovada nu se tipărește: faza pe bucăți e oprită aici. Pasul 1 are biții (`pierderea pasului 1 … (biti 0x…)`, `gpu_i14.rs:20773`), restul nu. | sigur | Înaintea probei: rândul SHA-256 de la `gpu_i14.rs:20723` (pierderi + norme + greutăți, același cod) tipărit și când `lr_per_step` e pornit (sau la orice rulare lungă fără puncte de control). Nu schimbă niciun număr al pasului: se citesc doar greutățile la capăt (~368 MiB, ca la `locate`). Alternativ: biții `0x…` pe fiecare rând `pas-lung`. Fără una din ele, R-V4a iese iar „la toate cifrele tipărite”, nu „la bit”. |
| RP-2 | `gpu_i14.rs:18731` (rata în `prepare`), `:18707` (oprirea), `:20452` (oracolul ia `step_lr`), `:22283` (`LR_STEP_S_513 = 0.275`); Cyber-GPU `run_loop.rs:39-49` | `prepare(k)` primește indicele pasului (0 = pasul 1; același `k` ca la `data.get(k)`), deci pasul k + 1 ia rata la k × 0,275 s; oprirea „înaintea pasului done + 1 când done × 0,275 ≥ capăt” e aceeași regulă ca la ceasul de perete. Oracolul procesorului ia aceeași rată din `step_lr`. Proba QEMU se potrivește cu socoteala: 6e-4 × 0,275 / 114 = 1,447368e-6 (pasul 2) și × 3 = 4,342105e-6 (pasul 4). | sigur | Nimic. |
| RP-3 | `gpu_i14.rs:18191-18200`, `:20640-20662`; `ciclu.rs:4082, 4107, 4907-4908`; `mod.rs:1924-1925` | Fără cuvânt: `lr_per_step = false`, cele trei locuri noi cad pe ramura veche, iar textul de la capăt primește `""` (același rând ca azi). Atomicul nou se pune și se șterge în aceleași locuri ca `TRAIN_513_LR_KRONOS` și nu lucrează fără el (`lr_clock.is_some()`), deci nu poate trece la alt rând al listei. | sigur | Nimic. |
| RP-4 | `gpu_i14.rs:18136, 18209-18210, 18538`; `:20319` + `:20347` (modelul de la capăt, în blocul `ckpt_at` al punctului) | Fără `--punct-513`: `ckpt_on = false` → nici `create_dirs`, nici punct, nici model. Refuz curat dacă totuși ar fi puncte (`:18193`). Rândurile rulării se scriu ca la V4, în `/disk/raport/` și pe stick, nu în `punct-513/`. **Cine a scris punctul și ce cere cel care îl citește:** rândurile nu citesc punctul 88.000 deloc (fără `--punct-513`, fără reluare). | sigur | Dovada din raport: lipsesc „punct de control dupa pasul …” și „modelul de la capatul rularii”; sha256 la fel la `antrenare punct-513` de la început și de la sfârșit. |
| RP-5 | `docs/plans/P6-612.md`, „Riscuri”; rapoartele V4 `2139` / `2144` / `2150` (pasul 2: rata 4,343889e-5 / 4,446672e-5 / 4,331383e-5) | Planul spune că ratele sunt „cele mici ale începutului, ca în proba V4”. Nu sunt: la V4 pasul 1 a ținut ~66–68 s în ceasul rețetei (D1 din `NOAPTEA-MA.md`), deci ratele au fost 4,3e-5 → 8,0e-5. Cu ceasul pe pași: 1,809e-7 → 3,600e-5 (de ~240 de ori mai mic la pasul 2, de ~2,2 ori la pasul 200). Pentru M = Z = O nu contează (aceleași rate la toți trei), dar pierderile probei **nu se pot pune lângă cele de la V4**. | sigur (aritmetică din rețetă și din rapoarte) | La citire: comparați doar M, Z, O între ele. |
| RP-6 | `gpu_i14.rs:20280` (`minutes.add(run_secs(), …)`), `:20629` | Rândul „pierderea medie pe minut” rămâne pe ceasul de perete, iar ratele merg pe ceasul de pași: în același raport stau două ceasuri. Nu schimbă niciun număr; doar textul poate încurca. | probabil | La citire: „minutul 5 neatins (ceasul la sfarsit ~120 s)” e ceasul de perete, nu cel al ratelor. |

## 3. Ce valori se văd în raport, dacă totul e bine (CALCUL din rețeta S230, nu MĂSURAT)
Rata pasului k = 6e-4 × min(1, t / 912, (18.240 − t) / 4.560), cu t = (k − 1) × 0,275 s:
pasul 1 `0.000000e0` · pasul 2 `1.809211e-7` · pasul 3 `3.618421e-7` · pasul 4 `5.427632e-7` · pasul 100 `1.791118e-5` ·
pasul 200 `3.600329e-5`; la capăt „ceasul pe pasi (--rata-pe-pas) la sfarsit 55.0 s din bugetul 18240 s”. Bugetul ar fi atins abia
după ~66.327 de pași, deci la 200 de pași oprirea vine de la `--pasi-513 200`, nu de la ceas.

## 4. Unde se leagă
- R-V4a (Cyber-GPU, `integrare/cyber-gpu/C-210/verdict_C-210_V4_zone_comune.md`) cere și biții; RP-1 spune că rândul `8da513c` nu-i dă.
- Același rând Z / O e martorul lui R-3 (nota Cyber-GPU `d52979c`): același gol, aceeași propunere.
