# Adam-mini în motorul nostru — ce ar elibera și ce ar trebui schimbat (pagina 3 din nota centrului, 24 dec 19:15)

**e25-sim-d · 24 dec 2026.** Doar **socoteală și citire de cod**: nimic rulat pe placă, nimic schimbat în `cyber-gpu`.
Cod citit (doar citire): `Adriancu91/cyber-gpu`, ramura `g0-g2-fundatie`, commit `808d100`. Cifrele: `memorie_cyber_gpu.py`
(ieșirea: `memorie_cyber_gpu.txt`). „Sigur” = drum urmărit în două locuri; „probabil” = citit o dată sau dedus.
**Schimbarea optimizatorului la Kronos e hotărârea lui Kronos (regula A / B), nu a noastră.** Pagina doar arată costul.

## 1. Cum ține motorul starea azi
- **Sigur:** arena pasului are `w`, `g`, `m`, `v` ca **câte un tampon plat f32 de `n_params`**, tensorii unul după altul în
  ordinea `named_parameters()` (`train_step.rs`, capul fișierului r. 8 și `Plan::build`: `(w, g) = (b.alloc(at), b.alloc(at))`,
  `(m, vv) = (b.alloc(at), b.alloc(at))`, afară de planurile `_mv_ram`).
- **Sigur:** adunarea pe micro-loturi adaugă `acc`, încă `4 · n_params` octeți (`grad_accum.rs` r. 7 și r. 62–63).
- **Sigur:** pasul optimizatorului e un singur program pe element, `opt_step` (sursa `tools/nak/opt_step.comp`; aceeași sursă
  dă și `opt_step_h16` și `opt_step_h16_v2`, cu `-DH16` / `-DWARP`): citește `g[i]`, factorul de tăiere `coef[0]` scris de
  `gnorm`, și scrie `w[i]`, `m[i]`, `v[i]`. Argumentele vin din `train_step.rs` r. 3506–3511 (`w: self.w, m: self.m, v: self.v`,
  `n = n_params`), după cele două lansări `gnorm` (r. 3451–3483) și, la pasul mixt, după împărțirea la scara pierderii.
- **Probabil:** fiecare tensor e pe rânduri, ca în PyTorch (`Arch::tensors` dă formele PyTorch, de ex. `qkv` = [3C, C]); n-am
  urmărit urcarea din fișierul `.kgr`. Contează, fiindcă atunci **fiecare bloc al lui Adam-mini e o bucată continuă** din tampon:
  un rând (C sau 4C elemente), un cap al lui Q sau K (C/H rânduri × C = 49.152 elemente la 768 / 12), un element (abaterile, LayerNorm).

## 2. Ce ar elibera (CALCUL, f32, forma lui Kronos: vocabular 16.384, context 512, lățime 768, 12 capete)
| forma | greutăți | v azi | v Adam-mini | **eliberat** | w + g + m + v + acc: azi → cu Adam-mini |
|---|---|---|---|---|---|
| 12 × 768 | 98.032.128 | 374,0 MiB | 203.040 numere = 0,77 MiB | **373,2 MiB** | 1.869,8 → 1.496,6 MiB |
| 16 × 768 | 126.383.616 | 482,1 MiB | 264.576 numere = 1,01 MiB | **481,1 MiB** | 2.410,6 → 1.929,5 MiB |
| (26 × 768, din fișă) | 197.262.336 | 752,5 MiB | 1,60 MiB | 750,9 MiB | 3.762,5 → 3.011,6 MiB |

Numerele de greutăți bat cu cele din hub (98.032.128 la 12 straturi, 126.383.616 la 16). **Ce dispare:** doar `v`-ul pe element.
**Ce rămâne neschimbat:** `w`, `g`, `m`, `acc` (4 × 4 octeți pe greutate), activările, copiile int8 / f16 ale greutăților, zonele lanțului.

**Ce s-ar putea cumpăra cu ea (DEDUS, din cifrele lui `e25-revizie-motor/MEMORIA.md`):** un strat de 768 aduce 7.087.872 greutăți,
adică 108,2 MiB de stare (w, g, m, acc) plus activările lui; la lotul de azi (6 ferestre × 512) activările sunt ~3.193 MiB pe
12 straturi, deci ~266 MiB pe strat (o margine de sus: în ele intră și capul). Probabil **~1 strat în plus la 12 × 768**
(108 + 266 ≈ 374), ~2 la 16 × 768 cu lotul 3 × 512. Același lucru întreabă SIM-A3 la mic.

## 3. Ce program ar trebui schimbat
1. **`opt_step` (cele trei variante, aceeași sursă):** un mod nou, „Adam-mini”: `den = √(vb[bloc(i)]) / √(1−β2ᵗ) + eps` în loc de
   `√v[i]`; `v[i]` nu se mai citește și nu se mai scrie. `bloc(i)` dintr-un tabel mic de bucăți `{lo, hi, lungimea blocului,
   locul în vb}`, pe tensor (Q, K și V din `qkv` sunt trei bucăți). La 12 straturi sunt ~170 de bucăți; tabelul din `-DWARP`
   ține cel mult 32, deci fie o lansare pe strat (cum face deja `adam_ram`), fie o căutare binară în tabel (probabil).
2. **Un program nou, `v_bloc`:** pentru fiecare bloc, `s = Σ (c·g)²` pe bucata lui, apoi `vb = β2·vb + (1−β2)·s / lungime`. Rulează
   după ce se știe `c` (după `gnorm` și, la pasul mixt, după împărțirea la scară) și înainte de `opt_step`. **Biți ficși:**
   ordinea sumei fixată (de ex. arbore pe 256 de fire, în aceeași ordine la fiecare pas), ca restul motorului. Blocurile au între
   1 și 49.152 de elemente, deci programul trebuie să știe și blocuri mai lungi decât o lansare de 256 (sume parțiale, ca `gnorm`).
3. **Oracolul (`gpu-compute`, `train.rs`):** un `AdamMini::step` lângă `AdamW::step`, cu aceeași ordine a sumei, ca testele de
   paritate să judece pasul de pe placă. Abaterile și LayerNorm rămân „pe element” (bloc de 1) — aici trebuie aceeași hotărâre
   ca în SIM-A (`adam_mini.py`), altfel nu mai e aceeași rețetă.
4. **Salvarea și reluarea:** `v` citit înapoi la salvare / la capăt devine `vb` (de ~480 de ori mai mic); formatul stării se
   schimbă, iar trecerea de la un punct AdamW cere o regulă (v = 0 cu încălzire nouă, ca la mărire; sau media lui v pe bloc).
   La mărire (G-1) blocurile noi pornesc cu `vb = 0`, ca azi.
5. **`adam_ram` (forma V, „v în RAM”) nu mai are rost:** `vb` are ~1 MiB. Forma M („m în RAM”) rămâne o opțiune separată.

**Ce nu se schimbă:** drumul înainte și înapoi, `g` și `acc`, `gnorm` și tăierea (inclusiv corectura K1, care rămâne necesară),
copiile f16 / int8 scrise de `opt_step_h16*`, listele micro-loturilor. Calculul în plus: o sumă de pătrate pe pas peste toți
gradienții (cât o trecere `gnorm`), deci mic (DEDUS, nemăsurat).

## 4. Ce nu spune pagina
- Nimic despre calitate la 12 × 768: avem doar SIM-A (4 × 256, trece) și SIM-A2 (8 × 256, în lucru) pe procesor.
- Nimic măsurat pe placă: nici memoria, nici viteza. Activările pe strat sunt o împărțire grosieră a unei cifre totale.
- Schimbă biții față de AdamW: orice comparație cu nopțile vechi cere o pre-înregistrare a lui Kronos.
