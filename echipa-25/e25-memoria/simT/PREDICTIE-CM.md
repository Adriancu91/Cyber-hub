# SIM-T, adaos: „c reparat” (primele k cu masa tăiată păstrată pentru coborâre) — predicția (scrisă ÎNAINTEA măsurătorilor)

`e25-memoria`, 24 dec 2026, 12:40. Cerut de centru (nota de 12:20, punctul 2). SIMULARE pe procesor, același model (B0 sămânța 1, reantrenat, paza: note identice la bit cu `rezultate/simM1/B0-v4096-s1.json`) și aceleași date ca SIM-T.

## Ce se schimbă
La tăierea „primele k” (c), totalul scris rămâne cel de **dinaintea** tăierii, iar masa urmărilor tăiate trece la contextul mai scurt: p = (c + (α + r) · p_scurt) / (total + α), cu r = total − suma păstrată. Steagul nou: bitul 4 (16) în antetul v2 (`FORMAT.md`). Fără „primele”, nimic nu se schimbă (la bit; testul `masa_fara_primele_nu_schimba_nimic`). Rust = oracolul la bit (`rezultate/simT/identic3.json`).

## Variantele (α, λ aleși pe reglaj, ca la SIM-T; „păstrat” = față de v1 întreg)
`cm4`, `cm8`, `cm16` (= c4, c8, c16 cu masa păstrată); `x_a34_b_cm4`, `x_a34_b_cm8`, `x_a34_b_cm16` (a34 + b + cm).

## Pragul (același ca SIM-T, neschimbat): „încape” = sub 8 octeți pe simbol cu cel puțin 80 % din câștig.
## Ce cred
- Octeții: aceiași ca la c (totalul are tot 4 octeți): cm4 27,6 · cm8 28,4 · cm16 29,0; a34 + b + cm8 ≈ 7,5.
- Câștigul păstrat: mult mai bun decât c (75–89 %): cm4 ~93 %, cm8 ~97 %, cm16 ~99 %; a34 + b + cm8 ~92 %, a34 + b + cm4 ~89 % (≈ 6,9 octeți).
- Deci cred că **a34 + b + cm8 „încape”** (sub 8 cu peste 80 %), iar a34 + b + cm4 încape și el. Ns pe căutare: ceva mai mult decât la c (suma celor păstrate se adună la fiecare nivel), ~+5 %.
