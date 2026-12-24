GATA
# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 07:47 (ora României) · sesiunea 4 (cloud, fără placă; doar citire de rapoarte și de cod, socoteli)

## Rundele 1–3 (pașii 1–9): `HARTA-PAS`, `CORECTITUDINE` (K1–K8), `VITEZA`, `MEMORIA`, `PARITATE`, `COD-NOU`, `NOTARE`, `DRUMUL-NOPTII`, `MARIREA-IN-OS`.

## Runda a patra (nota centrului 24 dec 07:30), gata, în `echipa-25/e25-revizie-motor/`
1. `NOAPTEA-MA.md`: rețeta respectată (rata, trecerea, oprirea la buget, tăierea 1,000, AdamW gol, faza 2 continuată). **D1 (sigur):** pasul 1
   al fiecărei rulări (68,3 s / 72,3 s) intră în ceasul rețetei: −7,5 % din rampa încălzirii, ~994 de pași mai puțin pe noapte (la fel la K-C1).
   −240 de pași față de K-C1 = faza 1 −259 (media pasului +0,33 ms, mediana aceeași) + faza 2 +19. **D2:** A schimbă și K1, și datele V1.
   **F1 corectat:** ~59 % din ferestre la fel ca la K-C1, ~41 % noi. K1: la K-C1 31,5 % din pașii pe bucăți erau tăiați, la A 0,1 %.
   Faza 2 stă în plafonul de putere (282 / 290 W, 1.920 MHz).
2. `DRUMUL-B.md`: L1, L6, L8, L9 gata; L4 pe jumătate (`--zone-comune`, doar 2 / 4); **L2, L3 opresc B** (sigur, refuz cu mesaj). Drumul
   recomandat: mărirea în Windows + `--start-pachet`. **L7 fără cod nou:** notarea în două liste (~53 + 78 min) sau doar în Windows (~37 min copierea).
3. Tot în `DRUMUL-B.md` § (3): harta „memoriei la ieșire” la generare (cheia `h2` al ultimului strat, alegerea pe procesor, notele în `run_exam`).

PREDARE → kronos (prin centru): `NOAPTEA-MA.md` D1 (pasul 1 în ceas: de hotărât, la A și B deodată), D2, F1 corectat, tabelul tăierii; `DRUMUL-B.md`
drumul W (pachetul B: start 16 straturi, același `ferestre.bin` `8e516596…`) și L7 (a) / (b). Se verifică: `ciclu-auto-20261224-0007.txt` r. 344
(rata 4,498e-5 la pasul 2) și `-0007-procesorul-513.txt` „procesorul în pasul 1”.
PREDARE → cyber-universe (prin centru): `DRUMUL-B.md` L2 (`gpu_i14.rs:15273`), L3 (`15472-15473`, `antrenare_ferestre.rs:88-90`), L4 la 8, L5;
`NOAPTEA-MA.md` D1 (`gpu_i14.rs:18346-18355`), M1 (texte vechi în antet).
PREDARE → cyber-gpu (prin centru): `DRUMUL-B.md` (L11: faza pe bucăți la 16 / 3 × 8 neîncercată nici în SIMULARE; memoria la 3 × 8) și
tabelul tăierii din `NOAPTEA-MA.md` § 2 (completează R-K1a).

## Ce urmează
- Nimic de la mine. Centrul alege.

## Blocaje
- Niciunul.
