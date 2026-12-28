Copie din `cyber-gpu` `docs/C-216_R4_REFAC.md` §8–§9 (commit `842fcc5`, ramura `g0-g2-fundatie`), sesiunea Cyber-GPU 543, 29 dec 2026. CALCUL pe listări; nimic de aici n-a rulat pe placă.

## 8. Pasul (3b): biții LN-ului refăcut pe lanțul nopții — predicțiile (sesiunea 543, 29 dec 2026 00:30; scrise ÎNAINTEA uneltei; regula nu se schimbă după cifre)

**De ce:** revizia motorului (`e25-revizie-motor`, sesiunea 61, `P662-76e9279.md` §4) a observat că proba SIMULARE R4-12 e pe lista amestecată, unde LN-ul
înainte e chiar `ln_fwd`; pe lanțul de 8 biți al nopții LN-ul înainte e `ln_fwd_q8` (`048d65d5…`, NAK 26.3.1, `FMA_EXACT=1`), iar refacerea e `ln_fwd`
(`895fc798…`, NAK 25.0.7). Două compilatoare diferite: biții sunt la fel doar dacă cele două listări fac aceleași operații, pe aceleași valori, în aceeași
ordine. Revizia a citit listările o dată („probabil”); propunerea ei: o comparație mecanică, ca la `gelu` (R4-1), înaintea probei LP.

**Unealta (nouă, `tools/nak/compara_ln_fwd.py`):** rulează ambele listări NAK (IR-ul de după `calc_instr_deps`) pe un bloc întreg de fire, cu numerele
întregi calculate exact (adrese, bucle, ramificări) și cu fiecare operație în virgulă mobilă păstrată ca **arbore** (`fadd` / `fmul` / `ffma` / `mufu.rsq`,
frunzele = valorile citite din `x`, `γ`, `β` la indicele lor și constantele). Interschimbările între fire (`shfl.bfly`, memoria comună, `bar.sync`) se fac
ca pe placă. Identitățile folosite sunt doar exacte: comutativitatea lui `fadd` / `fmul` și a produsului din `ffma`, semnul scos din înmulțire,
−(−x) = x, (−0) + X = X doar când X e deja rezultatul unei operații `.ftz`. Orice altă diferență (operație, constantă, ordine a adunărilor, rotunjire)
rămâne diferență. Se cere ca fiecare cuvânt scris în `y`, `mean`, `rstd` să aibă **același arbore** în ambele programe. Unealta verifică și că
„Encoded shader” din listare are SHA-256-ul binarului din bibliotecă (listarea e a programului care rulează).

| # | Ce | Regula (DA dacă) | Predicția |
|---|---|---|---|
| LN-1 | `ln_fwd_q8` față de `ln_fwd`, c = 768 (Kronos), rândurile 0 și 5, 256 de fire | toate cele 768 de cuvinte `y` + `mean` + `rstd` ale fiecărui rând = același arbore; 0 diferite; SHA-256 din listări = `LN_FWD_SHA256` / `LN_FWD_Q8_SHA256` | DA, 80 % |
| LN-2 | Același lucru la c = 1.024, 512 și 100 (alte forme; `ln_fwd_q8` ia c ≤ 1.024) | aceeași regulă, pe fiecare c | DA, 75 % |
| LN-3 | Martorii uneltei (trebuie să pice): (a) în listarea `ln_fwd_q8` două adunări ale sumelor de warp inversate ca ordine; (b) ε citit din locul lui 1/c; (c) `ffma` din `y` desfăcut în `fmul` + `fadd` | (a) toate `mean` / `rstd` / `y` diferite; (b) `rstd` și `y` diferite, `mean` la fel; (c) doar `y` diferit; ieșire 1 la fiecare | DA, 90 % |
| LN-4 | (informativ, nu intră în verdict) `ln_fwd_q8_w` (opțiune, nu pe lanțul nopții) față de `ln_fwd`, c = 768 | același arbore (antetul lui spune „aceiași biți”) | DA, 55 % |

**Ce înseamnă un DA la LN-1 / LN-2:** pe placă, `h1` / `h2` refăcute cu `ln_fwd` și μ / 1/σ rescrise de refacere sunt **la bit** cele scrise de `ln_fwd_q8`
la drumul înainte (aceleași instrucțiuni pe aceleași intrări; `MUFU.RSQ` e aproximativ, dar determinist) — CALCUL pe listări, nu MĂSURAT. Proba LP-1 rămâne
judecătorul pe placă. Un NU: refacerea LN nu se leagă pe lanțul nopții până nu se face un `ln_fwd` cu aceiași biți (notat la predare).

## 9. Rezultatul pasului (3b) (după rulare; predicțiile de la §8 neschimbate)

Unealta: `tools/nak/compara_ln_fwd.py` (CALCUL pe listări, nimic nu rulează pe placă și nimic în `gpu-sim`). Comanda:
`python3 tools/nak/compara_ln_fwd.py tools/nak/out/ln_fwd.sm86.txt tools/nak/out2/ln_fwd_q8.sm86.txt --sass-a tools/nak/out/ln_fwd.sm86.sass --sass-b tools/nak/out2/ln_fwd_q8.sm86.sass [--c N]`.

| # | Cifra | Verdict |
|---|---|---|
| LN-1 | c = 768, rândurile 0 și 5, 256 de fire: **`y` 1.536 / 1.536, `mean` 2 / 2, `rstd` 2 / 2 același arbore, 0 diferite**; 0 scrieri în afara rândurilor, 0 rescrieri; SHA-256 din listări = `895fc798…` (`LN_FWD_SHA256`) și `048d65d5…` (`LN_FWD_Q8_SHA256`) | **DA** |
| LN-2 | c = 1.024: `y` 2.048 / 2.048; c = 512: 1.024 / 1.024; c = 100: 200 / 200; `mean` / `rstd` 2 / 2 la fiecare; 0 diferite | **DA** |
| LN-3 | martorii: (a) adunările sumelor de warp inversate → `y` 0 / 1.536, `mean` 0 / 2, `rstd` 0 / 2 (ieșire 1); (b) ε din locul lui 1/c → `mean` 2 / 2 la fel, `rstd` 0 / 2, `y` 0 / 1.536 (ieșire 1); (c) `ffma` desfăcut → doar `y` 512 diferite (copia j = 0 a celor două rânduri), `mean` / `rstd` la fel (ieșire 1) | **DA** |
| LN-4 (inf.) | `ln_fwd_q8_w` (32 de fire, `bc81e27d…`): `y` 1.536 / 1.536, `mean` / `rstd` 2 / 2, 0 diferite (scrie de două ori aceleași 256 de cuvinte pe rând, cu aceeași valoare: indicele e prins în rând, `imnmx`, cum spune antetul) | DA |

Predicțiile: **3 / 3 în verdict + LN-4 informativ DA.** Pragurile nu s-au schimbat.

**Ce s-a comparat, pe scurt (CALCUL):** în ambele programe, pentru fiecare rând: suma pe fir pe pas 256 în ordine de la 0, fluturele pe warp 16 … 1, sumele
celor 8 warp-uri în ordine, μ = sumă · 1/c (o singură rotunjire), (x − μ)² adunat cu `ffma` în aceeași ordine, același fluture și aceeași sumă a warp-urilor,
`rsq(ffma(var, 1/c, ε))`, apoi `y = ffma((x − μ) · rstd, γ, β)`. NAK 25.0.7 scrie −μ ca `fadd −0, −μ` și apoi `x + (−μ)`; NAK 26.3.1 scrie direct `x − μ`:
aceeași operație (identitate exactă). Firele lui `ln_fwd_q8` se opresc abia în coada pe 8 biți (ramificarea pe `max|y|`), după ce `y`, `mean`, `rstd` sunt scrise.

**Limita:** unealta citește IR-ul NAK de după `calc_instr_deps`, nu decodează biții instrucțiunilor; legătura listare ↔ binar e SHA-256-ul cuvintelor „Encoded
shader” (egal cu fișierul `.sass` din bibliotecă). `MUFU.RSQ` e aproximativ pe placă, dar aceeași instrucțiune pe aceeași intrare dă același rezultat.

**Ce înseamnă (în cuvinte simple):** LayerNorm-ul pe care îl face refacerea (`ln_fwd`) și cel al drumului înainte din lanțul nopții (`ln_fwd_q8`) fac exact
aceleași socoteli, pe aceleași numere, în aceeași ordine. Deci `h1` / `h2` refăcute și μ / 1/σ rescrise sunt **la bit** cele de la drumul înainte și pe placă,
nu doar în simulare (CALCUL, nemăsurat). Precizarea „probabil” a reviziei (`P662-76e9279.md` §4) devine „sigur pe listări”. Proba LP-1 (200 de pierderi la
bit) rămâne judecătorul pe placă; regula LP-1…LP-4 (§7) nu se schimbă.
