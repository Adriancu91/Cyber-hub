# Predicția trecerii 40 (scrisă 2026-12-27 02:15, înainte de citirea diff-ului `0c7b63f2..18126e15`)

Știu doar `git diff --stat` (P6-634: `ciclu.rs` +78, `gpu_i14.rs` +46/−3, `gpu_tur.rs` +6, `shell/mod.rs` +19, `tests/lungi.txt` +5; P6-635: `tools/verifica-rand.py` +3, `ci.yml` +4), raportul I16 al centrului (00:39) și cererea `fab92af` din `stare/cyber-universe.md` r. 11.

**I16 față de PREDICTIE-37:** (1)–(3) au ținut: `punct.ck` 117.064 același sha la ambele capete, modelul mărit nescris, rândul îndreptat primit, poarta INCAPE, liber după arenă 1.280 MiB (în intervalul meu 1.100–1.450 și în „socoteala grosieră” 1,2–1,4 GiB). Nimic de îndreptat.

**Predicții pentru `fab92af` (`--din-deoparte 88000`, proba `--garda-creste 250`):**
1. Rândul citește doar `deoparte/punct-513-pas88000.ck`; nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` — nici `punct.ck` (117.064), nici copia, nici acordul (80 %).
2. `--din-deoparte` fără `--nefinit-unde` e refuzat înainte de primul pas (85 %).
3. Copia lipsă sau cu alt sha: refuz curat, nimic scris (80 %).
4. Cu `--nefinit-unde`, dacă rularea trece de 92.000 înainte de `ore-max 1`: niciun punct scris (85 %) — la ~272 ms/pas, `ore-max 1` ar opri pe la ~101.000, deci trece de 92.000 și 96.000: aici e riscul.
5. R39-1 a intrat cum l-am scris (plus `FROM_ASIDE_RANGE`), iar `verifica-rand.py` dă PRIMIT pe I16 + `--garda-creste 250` (90 %).
6. O constatare nouă cu pierdere de date: nu (75 %); una măruntă (40 %).

## După citire (02:20)
1. DA (sigur): doar copia e citită; nimic scris, mutat sau șters. 2. DA (sigur, `gpu_i14.rs` r. 18464 și `ciclu.rs`). 3. DA (sigur: `file_sha` eșuează → REFUZAT; alt pas → REFUZAT). 4. DA (sigur), dar fără importanță azi: rândul nu ajunge la primul pas.
5. DA (sigur, rulat: PRIMIT / PRIMIT, codul 0). 6. Pierdere de date: nu (DA). **Nu prevăzusem R40-1:** faza rândului se citește din `punct.ck`, nu din copie, deci pe discul de azi proba e refuzată (blocaj, nu pierdere). Plus R40-2 (unealta) și R40-3 (mărunt).
