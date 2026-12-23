GATA
# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-23 17:53 (ora României) · sesiunea 1 (cloud, fără placă; doar citire de cod și socoteli)

## Pașii (toți 4 gata)
1. `echipa-25/e25-revizie-motor/HARTA-PAS.md` — pasul la lot 6 (70,5 ms, profilul MĂSURAT din 19 dec): înmulțiri 8 biți 32 %,
   atenție 21 % (la ~20 % din plafon), rotunjiri 8 biți 17 %, cap 12 %, optimizator 8 %, LayerNorm 5 %, sume pe coloane 5 %.
   Forma lui Kronos 6 × 4 (273,4 ms): ~5 % muncă ocolibilă (greutăți rotunjite de 4 ori, adunările gradientului); procesorul e ascuns.
2. `…/CORECTITUDINE.md` — 8 constatări. Cea mai importantă, **K1 (sigur)**: la adunarea pe 4 micro-loturi tăierea normei e la 0,5,
   nu la 1,0 ca la Kronos (`gpu_i14.rs:17856`, un 2 scris de mână; raportul scrie „tăiere 1,0”). K2 (sigur): punctul de control se
   scrie și cu NaN. K3 (probabil): rotunjirea pe 8 biți ascunde NaN. K4 (sigur): copia `acc = g` a zonelor comune e în afara listei.
   K5 (sigur): reluarea nu verifică amprenta datelor.
3. `…/VITEZA.md` — 5 locuri: F7 cu qkv pe f16 (−9 %, doar cu comandă), scara din micro-lotul trecut (−9…−11 %, risc mare),
   dY în f16 (−3…−4 %), greutățile rotunjite o dată pe pas (−2 %, aceiași biți), adunarea în coada produselor (−1,6 %, −374 MiB).
4. `…/MEMORIA.md` — harta VRAM la 12 × 768 6 × 4 (arena 5 064, copiile lanțului 1 117, liber ~907 MiB) și ce se mută; legătura cu M-1.

PREDARE → cyber-gpu: revizia motorului, `echipa-25/e25-revizie-motor/` (HARTA-PAS, CORECTITUDINE, VITEZA, MEMORIA, PROVENIENTA).
Se verifică: K1 = `gpu_i14.rs:17856` (OS) + `train_step.rs:3447` / `grad_accum.rs:225-230` (Cyber-GPU `1599999`); profilul =
`rezultate/os-automat/2026-12-19/ciclu-20261219-1123.txt` r. 815–860. K1 privește și OS-ul (rândul e în `gpu_i14.rs`).

## Ce urmează
- Nimic de la mine: sarcina e gata. Centrul alege dacă K1 intră înaintea probelor M-1 / DP (forma 3 × 8 ar tăia la 0,25).

## Blocaje
- Niciunul.
