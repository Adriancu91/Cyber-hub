# M · Refacerea selectivă a activărilor (P refăcut la întoarcere; apoi stratul întreg)
**Ce e:** la drumul înapoi nu mai păstrăm tot ce s-a calculat la dus. Refacem doar bucățile care ocupă mult și se calculează
ieftin — probabilitățile atenției P (B·H·T² numere pe strat). Treapta a doua: păstrăm doar intrarea fiecărui strat și refacem
tot stratul la întoarcere. Memoria plătită cu puțin calcul în plus.

**Sursa (deschisă):** Korthikanti, Casper, Lym, McAfee, Andersch, Shoeybi, Catanzaro — „Reducing Activation Recomputation in
Large Transformer Models” (arXiv 2022; https://ar5iv.labs.arxiv.org/html/2205.05198).
**Raportat:** activările pe strat = s·b·h·(34 + 5·a·s/h); partea 5·a·s/h e a atenției (softmax și ce ține de el). Refăcând doar
atenția, memoria activărilor scade de ~5 ori și pierderea de timp față de refacerea completă scade cu peste 90 %. Refacerea
completă: 30–40 % timp în plus în rulările lor. Modele de 22 de miliarde – 1 000 de miliarde (cifrele pe mărimi le-am citit doar
din rezumat: costul selectiv ~2–11 %, nesigur). **La noi:** a·s/h = 12·512/768 = 8 → partea atenției (40) e chiar mai mare decât
restul (34), deci ideea se potrivește mai bine la noi decât la ei.

**Ce avem deja (citit o dată în `cyber-gpu`, `train_step.rs` și `docs/`, deci „probabil”):** `Plan::new_p_only_tiles3` (un singur P, refăcut cu
`attn_p_tile`, aceiași biți, SIMULARE) și `Plan::with_recompute` (stratul întreg, T203 bit cu bit, SIMULARE, 24 nov). **Nu am găsit
nicio rulare pe placă** și niciuna nu apare între variantele C-205 / M-1 („ce ar face loc”). C-173 §1 spune că P comun există doar
pe programele vechi, nu pe cele rapide (`attn_fwd_tc`): acolo e lucrul de cod (probabil).

**Ce cere de la motor:** legarea P-ului refăcut pe programele rapide ale atenției; apoi, opțional, `with_recompute` pe lanțul
`--pas-q8`. Niciun program nou pentru treapta (b): doar lansări în plus ale celor de azi.
**Costul (DEDUS):** (a) o atenție „doar P” în plus pe strat: ~1–2 % din calcule, probabil 2–6 % din timp (programele atenției
sunt mai lente pe operație decât înmulțirile). (b) Cyber-GPU a socotit +15–25 %; sursa a măsurat 30–40 % la ei.
**Riscuri:** aceiași biți doar dacă relansarea folosește exact aceeași așezare (regula din C-173 §2); pe placă „aceiași biți la a
doua lansare” nu e dovedit (C-160 P7). (b) mănâncă viteză: se adună cu V doar dacă rămâne ≥ 75 %.

**Proba mică pe procesor (FĂCUTĂ, MODEL):** `probe/memoria.py` → `probe/memoria-rezultat.txt`. La 3 × 8 cu zonele pe rând:
azi cel mult 24 de straturi; cu (a) **27** (204 M), cu (b) **39** (289 M). 26 × 768 (197 M) încape cu (a) la +720 MiB, fără
nimic în RAM. Verificarea modelului față de Cyber-GPU: 50 MiB abatere (vezi `PREDICTIE.md`, P-M1).
**Proba pe placă propusă centrului (pragul scris acum):** ca M-1, mecanism nou „P comun”: la 12 × 768, pierderea după 200 de pași
**identică la bit** cu referința (altfel greșeală); viteza ≥ 90 % din referință; apoi 26 × 768 la 3 × 8: 200 de pași cu ≥ 300 MiB
liberi și pierderea în scădere.
**Verdict: ÎNCERCĂM — primul la tema M.** Codul există în SIMULARE, biții rămân aceiași (deci nu cere rețetă nouă) și dă ținta
M-1 fără drumul placă ↔ RAM la fiecare pas. Treapta (b) mai târziu, doar dacă vrem peste ~27 de straturi.
