# LN3B-842fcc5 — a doua citire a predării Cyber-GPU 543 (R-4 pasul 3b: LN-ul refăcut = LN-ul nopții) + candidatul OS `01e3b0b`

Sesiunea 62 a `e25-revizie-motor`, 2026-12-29 02:26–02:33 (ora României), în cloud, fără placă. Doar citire de cod și rulări pe procesor (CALCUL / SIMULARE).
Depozite citite: Cyber-GPU `g0-g2-fundatie` @ `842fcc5`; OS `main` @ `e0e85ea4` (candidatul `01e3b0b8`). Predicția, scrisă înainte: `PREDICTIE-LN3B-842fcc5.md`.

## Pe scurt
- **Cyber-GPU 543: fără obiecții, sigur pe listări.** Am rulat eu unealta `tools/nak/compara_ln_fwd.py` și am citit separat, cu ochii, cele două listări: `ln_fwd` (refacerea) și `ln_fwd_q8` (LayerNorm-ul nopții) fac aceleași socoteli, pe aceleași numere, în aceeași ordine. Precizarea mea „probabil” din `P662-76e9279.md` §4 devine **„sigur pe listări”**. Proba LP-1 pe placă rămâne judecătorul (nu scriu nicăieri că merge pe placă).
- **Candidatul OS `01e3b0b` = `76e9279` + T57, neschimbat (sigur, pe două căi).** Lista probei de 24 × 768 e aceeași (sha256 `5d1531d6…`), rândul ei e PRIMIT la `verifica-rand.py` pe `01e3b0b`. Ce am scris în `P662-76e9279.md` §1–§3 rămâne valabil.

## 1. Unealta Cyber-GPU, rulată de mine (P3B-1, P3B-2)
Comanda din §9 a studiului, pe `842fcc5`, pentru c = 768 / 1.024 / 512 / 100 și cei trei martori:

| Ce | Cifra mea | La fel ca §9? |
|---|---|---|
| c = 768, rândurile 0 și 5 | `y` 1.536 la fel / 0 diferite, `mean` 2 / 0, `rstd` 2 / 0, 0 scrieri în afara rândurilor, `IDENTIC`, ieșire 0 | da |
| c = 1.024 / 512 / 100 | `y` 2.048 / 1.024 / 200 la fel, 0 diferite, `IDENTIC` | da |
| martorul (a) sumele inversate | `y` 0 / 1.536, `mean` 0 / 2, `rstd` 0 / 2, ieșire 1 | da |
| martorul (b) ε din locul lui 1/c | `mean` 2 / 2 la fel, `rstd` 0 / 2, `y` 0 / 1.536, ieșire 1 | da |
| martorul (c) `ffma` desfăcut | doar `y` 512 diferite, ieșire 1 | da |
| SHA-256 din listări | `895fc798…` și `048d65d5…` = fișierele `.sass` = `LN_FWD_SHA256` / `LN_FWD_Q8_SHA256` din `ln_fwd.rs` r. 17 și 94 | da |
| LN-4 (informativ) `ln_fwd_q8_w` | `IDENTIC` (512 rescrieri cu aceeași valoare, cum spune studiul) | da |

## 2. Unde ar fi putut minți unealta — verificat (P3B-4)
Am căutat locurile unde o unealtă de felul acesta poate spune „la fel” pe nedrept:
1. **Instrucțiuni necunoscute pe drumul întregilor cu valori simbolice.** Acolo unealta face un nod din *numele* registrelor, nu din valori (`compute`, ramura `sym`), ceea ce ar putea face două lucruri diferite să pară egale. Am pus o sondă (`sim-ln3b/sonda.py`, scrisă de noi; `CGPU=<clona cyber-gpu> python3 -I sonda.py`): **0 instrucțiuni** ajung pe drumul acela în ambele programe, iar niciun cuvânt scris în `y` / `mean` / `rstd` nu depinde de un astfel de nod. Arborii cuvintelor scrise au doar `ld`, constante, `fadd` / `fmul` / `ffma` `.ftz`, `neg` și `mufu.rsq`, în același număr la ambele (sigur).
2. **Firele lui `ln_fwd_q8` sunt oprite la ramificarea pe `max|y|`** (`bra !up0 L56`, r. 374 din listare), deci unealta nu vede coada. Am citit coada: după r. 374 singurele scrieri globale sunt în `s` (`c[0x738]`, r. 420) și în `q` (`c[0x730]`, r. 660); **nicio scriere în `y`, `mean`, `rstd`** (`c[0x718]` / `0x720` / `0x728`) după ramificare (sigur, citit de două ori).
3. **Memoria comună fără barieră** (o cursă pe care unealta, care rulează firele pe rând, n-ar vedea-o): în ambele listări fiecare sumă pe warp-uri e `st.shared` → `bar.sync` → două `ld.shared.b128` → `bar.sync`, deci cele două sume nu se calcă una pe alta (sigur).
4. **Așezarea bufferelor și a constantelor** e presupusă de unealtă (x, γ, β, y, μ, rstd, apoi c, 1/c, ε). Am verificat-o în codul care scrie cbuf-ul: `ln_fwd.rs` `Args::cbuf` (0x28 … 0x60) și `Q8Args::cbuf` (0x700 … 0x748), cu **același** `inv_c()` și același ε (cel al lansării `ln_fwd` din plan, `train_step.rs` r. 3291 `train::LN_EPS as f32`, copiat de rescrierea pe 8 biți) — sigur.
5. **Refacerea nu devine ea însăși `ln_fwd_q8`:** rescrierea pe 8 biți alege doar LayerNorm-ul de imediat dinaintea unui produs înainte `qkv` / `fc` (`q8_train.rs` r. 1128–1146), deci lansările `refacere:ln1` / `refacere:ln2` din înapoi rămân `ln_fwd` (sigur). Iar `ln_fwd_q8_w` nu e pe lanțul nopții (opțiunea `--pas-q8-rw` e printre direcțiile închise; rândul nopții nu o are) — sigur.

## 3. Citirea mea, fără unealtă (P3B-3)
Pe ambele listări, rând cu rând: suma pe fir cu pas 256 de la `tid`; fluturele 16, 8, 4, 2, 1; sumele celor 8 warp-uri în ordinea 0…7; μ = sumă · 1/c; (x − μ)² cu `ffma` în aceeași ordine, același fluture, aceeași sumă a warp-urilor; `rsq(ffma(var, 1/c, ε))`; `y = ffma((x − μ) · rstd, γ, β)`. Singura deosebire de scriere: `ln_fwd` face −μ ca `−0 − μ` și apoi `x + (−μ)`, `ln_fwd_q8` face `x − μ` direct — același rezultat la bit (μ vine dintr-un `fmul.ftz`, deci nu e denormal). Scrierea lui `y` e `.sys` la unul și `.gpu` la celălalt: nu schimbă biții. **De acord cu §9 (sigur, citit de două ori: o dată de unealtă, o dată de mine).**

## 4. Candidatul OS `01e3b0b` (al doilea „sigur”, independent de `e25-revizie-os` trecerea 58)
- `git diff 76e9279 01e3b0b -- kernel tools`: un singur fișier, `kernel/src/shell/punct_control.rs` (+30 / −10). Restul diferenței e P6-664 (chatul, `user/src/bin/kronos.rs`, captura de ecran, documente) — nimic din `test-placa`.
- Calea 1: rândurile schimbate (40) sunt identice cu `reparatii-5/T57/reparatie.diff`. Calea 2: am aplicat `reparatie.diff` pe `76e9279` într-un dosar separat; fișierul ieșit e la octet cel din `01e3b0b`. **Sigur.**
- Lista `gata/LISTA-PROBA-24-marire.txt`: sha256 `5d1531d6…` (neschimbată); rândurile 4 și 5 identice; rândul PRIMIT la `tools/verifica-rand.py` pe `01e3b0b`.
- Deci ordinea din `P662-76e9279.md` (T57 → candidat → proba 24 × 768 cu lista neschimbată) e acum îndeplinită pe partea de cod; ce aștept să se vadă în raport rămâne `PREDICTIE-P662-76e9279.md` (cu T57: H-1…H-5).

## 5. Predicția față de rezultat
P3B-1 DA, P3B-2 DA, P3B-3 DA, P3B-4 NU (n-am găsit niciun loc unde unealta să spună „la fel” pe nedrept). Pragurile nu s-au schimbat.

## PREDARE
- **→ centru, cyber-gpu:** R-4 pasul 3b fără obiecții: LN-ul refăcut = LN-ul nopții **sigur pe listări**; LP-1 rămâne judecătorul pe placă. Cum se verifică: comenzile din §1.
- **→ centru, cyber-universe:** `01e3b0b` = `76e9279` + T57 neschimbat (sigur, pe două căi); proba de 24 × 768 poate rula pe candidatul lui cu lista neschimbată.
