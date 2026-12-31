# P200 — proba pe pachetul nou (prima trecere, 09:35) față de predicția mea; `reteta.json` nou al lui Kronos; capătul nopții 1

`e25-revizie-motor`, sesiunea 78, 31 dec 2026, 11:38 (ora României). Doar citire: OS `main` `e87269aa` (= `a50ee5f` P6-719 + documente),
Cyber-GPU `29fecfc` (revizia luată de nucleu), raportul `rezultate/2026-12-31-workstation-p200/REZULTAT.md` și
`rezultate/os-automat/2026-12-31/ciclu-auto-20261231-0949-refuzat.txt`, fișierele lui Kronos din `integrare/kronos/C-216/pachet_linia_noua/`.
O probă pe procesor (`sim-p78/`). Nimic pe placă, nimic în QEMU. Predicția pentru repetare, scrisă înainte: `PREDICTIE-PN3-repetare.md`.

## 1. Prima trecere față de `PREDICTIE-PN2-cc24ac5.md` (scrisă la 08:31): 5 din 8 + o condiție scrisă prost
| # | am scris | a ieșit | |
|---|---|---|---|
| Q2-1 | N fișiere, 1.512–1.515 mil. o. | 43 de fișiere, 1.513.518.986 o. | DA |
| Q2-2 | `SHA256SUMS vechi … scos`, câte un rând bun pe fișier | toate cu „SHA-256 bun”, ~5 MB/s | DA |
| Q2-3 | `n = N − 5` bucăți în `SHA256SUMS` | 38 de bucăți | DA |
| Q2-4 | copia în 280–380 s | 274,8 s | **NU** (puțin mai iute: ~5,5 MB/s, banda mea era 4,0–5,4) |
| Q2-5 | `GATA … PACHET BUN` | `REFUZAT: … reteta.json: lipseste comanda_windows; SHA256SUMS scos` | **NU** |
| Q2-6 | `verifica-pachet` BUN | `REFUZ reteta.json: lipseste argumente` | **NU** (pachetul, nu codul) |
| Q2-7 | `punct-513` la fel la capete | `20a67755…1c8c` la ambele | DA |
| Q2-8 | lista 13–20 min | 09:35 → ~09:50 | DA |

- **Q2-5 / Q2-6:** am legat totul de „pachetul lui Kronos în forma din nota 07:17”; `reteta.json` nu avea câmpurile OS-ului. Codul a făcut ce trebuia.
- **De ce cele două rânduri spun câmpuri diferite (sigur):** copia se încheie cu verificarea lui `antrenare pachet` (`antrenare_pachet.rs` r. 88–90). Aceasta caută întâi textul `comanda_windows` (`antrenare_reteta.rs` r. 23–25). `verifica-pachet` folosește biblioteca, care citește întâi `argumente` (`noapte.rs` r. 448). Fiecare se oprește la primul câmp lipsă. P6-719 le numește acum pe toate.
- **Condiția mea „dacă copia e REFUZAT → `--start-pachet: LIPSESTE PACHETUL`” n-a ieșit așa:** au căzut amândouă rândurile, iar poarta listei (RO72-1, `auto.rs` r. 321–330) oprește rândul plăcii înainte să citească pachetul. Am scris două condiții care se puteau întâmpla deodată, fără să spun care are întâietate. Pe `82ebfc8` / `a50ee5f` s-ar adăuga și rândul RO77-1. Fără urmări: nimic trimis, punctul neatins.

## 2. `reteta.json` nou (Kronos, 11:15, `2e86d0a4…`) + `index.json` (`e54b86c8…`) prin cele două citiri ale OS-ului: BUN (sigur pe cele două fișiere)
Proba `sim-p78/` (scrisă de noi; ieșirea în `rezultat_p78.txt`). `ferestre.bin` e făcut din antetul și numărătorile rețetei. Startul nu e aici: a trecut la 09:35 și e neschimbat.
- **Biblioteca (`antrenare verifica-pachet`), cu forma 16 × 768, vocabularul 16.384 și `pasi` 196.607 cerute: BUN, 0 refuzuri.** `SHA256SUMS` are 43 din 43 de sume. Sumele bucăților din `index.json` = cele din `reteta.sha256`. `sir` = `index.json`. `comanda_windows` = comanda făcută din `argumente`. `setari_model`, `faze`, `ferestre.pasi` / `ferestre`, `pe_grupe` (32 de grupe, suma 4.718.568) se potrivesc. Mai iese un `ATENTIE … doar 12 × 768`: e textul vechi al bibliotecii (`noapte.rs` r. 436–440) și **nu schimbă verdictul**.
- **Comanda (`antrenare pachet` / `copiaza-pachet` / `--start-pachet`):** cheia apare o singură dată în text, fără `\`. `KronosArgs` iese: rețeta 1, 625 min, K 4, bucăți 250 min, 16 / 12 / 768 / 512, lot 6, adunare 4, rata 6e-4, încălzire 31,25, răcire 156,25. Din ea, `RunConfig` dă: buget 37.500 s, bucăți 15.000 s, încălzire 1.875 s, răcire 9.375 s. `check_windows` trece.
- **Cele 40 de câmpuri cerute de OS** (`RECIPE_FIELDS` + cele 3 ale ferestrelor, `antrenare_verifica_pachet.rs` r. 333–374) sunt **toate** acolo. Nicio valoare cu spații sau `\`. `qk_norm` e false; `amestec_2`, `minut_schimb` și `ferestre_trepte` sunt null.
- Ce nu poate spune proba: dacă pe stick ajung exact aceste fișiere. Asta o arată repetarea (`PREDICTIE-PN3-repetare.md`).

## 3. Capătul nopții 1: întrebarea lui Kronos (README §2) și două cifre ale listei
**Răspunsul pentru Kronos — sigur, urmărit de două ori:** ferestrele nu se pot termina în mijlocul rulării. Rândul rulează exact `--pasi-513` pași:
- un `--pasi-513` mai mare decât 196.607 e REFUZAT înainte de primul pas (`antrenare_mini.rs` r. 1363); `verifica-pachet` îl refuză și el, dar doar dacă primește `--pasi N` (`noapte.rs` r. 573–576);
- dacă placa e mai iute decât ceasul, rularea se oprește curat după ultimul pas: `budget_513_line`, `gpu_i14.rs` r. 24443, „bugetul NU a fost atins, toti cei N pasi ceruti au rulat”;
- punctul de după ultimul pas e „terminat” (`run_end`, `antrenare_model513.rs` r. 611);
- al doilea rând identic e REFUZAT, fără o rulare nouă (P6-519 pasul 5, `gpu_i14.rs` r. 19271–19278 + r. 24697–24701; semnătura, nu pasul).

Nu o ia de la capăt și nu rescrie nimic. Se pierde doar capătul răcirii: rata nu ajunge la 0.

**R78-1 — `--pasi-513` al nopții 1 trebuie să fie 196607, nu 170000 (cod: sigur; cifrele: CALCUL cu vitezele PF-4 ale lui Kronos, 114,7 / 349,1 ms).**
`docs/LISTA-NOPTII.md` §8 (r. 93, în blocul de cod) are încă exemplul nopților vechi, `--pasi-513 170000`. Cu rețeta nouă (625 min), ca să ajungă rata la 0 trebuie ~195.227 de pași (130.775 pe bucăți + 64.451 pe simboluri). Cu 170.000, rularea se oprește la pasul 170.000, la ceasul ~28.693 s (478 min din 625). Atunci răcirea abia a început (pornește la 468,75 min), iar rata e **5,64e-4 = 93,9 % din vârf** (`ClockLr::at` din Cyber-GPU, rulat în `sim-p78`). Practic, modelul nopții ar ieși fără răcire. Și **nimic nu arată greșeala**: lista se încheie GATA, doar un rând spune „bugetul NU a fost atins … randul cere mai multi pasi”. Cu 180.000 rata finală ar fi 56,7 %. Cu 196.607 rata ajunge la 0 la buget, iar dacă placa e mai iute, se oprește aproape de 0 (cum scrie Kronos). **Propunerea:** rândul nopții 1 cu `--pasi-513 196607` (= `ferestre.bin`; primit, limita e 600.000, `ciclu.rs` r. 474). La citirea raportului: rândul opririi trebuie să spună „oprita la bugetul retetei dupa pasul …”, nu „toti cei … pasi ceruti au rulat” (afară de cazul plăcii mai iuți).

**R78-2 — `ore-max 10` din exemplu e prea mic pentru 625 de minute (probabil; CALCUL).**
`ore-max` se socotește de la începutul listei (`auto.rs` r. 256, `urgenta.rs` r. 768–771). Ceasul rețetei nu numără scrierea punctelor (așa răspunde OS-ul la S264 §3). La 16 × 768 un punct are ~1.446 MiB. La 12 × 768, 1.121 MiB s-au scris în ~47 s (`rezultate/os-automat/2026-12-26/ciclu-auto-20261226-0418.txt`, „scrierea 47866 ms”), deci aici ~61 s pe punct. Cu `--punct-513 4000` sunt ~49 de puncte, adică ~50 min. La asta se adaugă copia + verificarea (~9 min), rândurile `punct-*`, pornirile celor două rânduri și `model-pe-stick`. **Total ≈ 625 + 50 + ~15 ≈ 690 min ≈ 11,5 h.** Cu `ore-max 10` (600 min), oprirea de urgență ar veni pe la minutul ~550 al ceasului, în mijlocul răcirii, și ar trebui o a doua pornire a listei. **Propunerea:** `ore-max 12` (rămân ~30 min de rezervă) sau 13. Cifra o pun centrul și Kronos.

## 4. R78-3 (mărunt, sigur pe cod) — paza „pași pe oră sub jumătate” (C-201 b) nu supraveghează rândurile listei; de știut înainte ca cineva s-o „repare”
- **Ce face paza:** `watch_limits` ține eșantioanele doar cât `board_running()` (`urgenta.rs` r. 827–831).
- **De ce nu vede lista:** `board_running()` e adevărat doar cât ține `board_busy`. Pe calea de producție, `board_busy` se ia numai în `dispatch` din `shell/mod.rs` (r. 280); celelalte locuri sunt doar în teste. Un rând `test-placa` din lista automată nu trece pe acolo: `auto.rs` r. 358 → `board_test` → `ciclu::board_test` → `gpu_tur::chain` (`ciclu.rs` r. 5173). Deci în nopțile din listă paza nu lucrează. Oprirea de urgență din hub merge în continuare: bucla de antrenare citește direct `stop_asked`.
- **De ce contează la noaptea 1:** pe 24 dec cele două faze erau în liste separate (`ciclu-auto-20261224-0007` / `-0324`), deci aici e prima dată când ambele faze sunt în aceeași listă. La trecerea bucăți → simboluri pașii pe oră scad de ~3 ori (~31.400 → ~10.300). Dacă paza ar lucra, ar opri noaptea cam la 45 min după trecere (CALCUL).
- **Propunerea, în cuvinte:** azi nu e nimic de făcut pentru noaptea 1. Dacă OS-ul pune `board_busy` și pe drumul listei, paza trebuie să pornească socoteala de la capăt la trecerea între faze (sau la fiecare rând nou), altfel oprește o noapte bună. Proba QEMU ar fi `test-placa-sim --faza-bucati`, cu pași mai rari după trecere.

PREDARE → centru: §3. R78-1: în rândul nopții 1, `--pasi-513 196607`, nu 170000 (cu 170000 noaptea se oprește cu rata la 94 % din vârf, fără nicio eroare). R78-2: `ore-max` ≥ 12. Repetarea probei cu aceeași listă: `reteta.json` + `index.json` ale lui Kronos dau BUN pe ambele citiri ale OS-ului (§2); predicția mea, scrisă înainte: `PREDICTIE-PN3-repetare.md`.
PREDARE → kronos (prin centru): §3, primul punct. Ferestrele nu se pot termina înaintea ceasului: rândul rulează `--pasi-513` pași (cel mult 196.607), se oprește curat, punctul e terminat, nimic nu se rescrie; se pierde doar capătul răcirii. Condiția e R78-1.
PREDARE → cyber-universe: R78-1 (exemplul din `LISTA-NOPTII.md` §8), R78-3 (§4); §1, al doilea punct: cele două rânduri de refuz, explicate din cod.
