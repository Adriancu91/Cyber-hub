# Proba scurtă `--garda-creste 250`: de unde ia rândul punctul 88.000? (citire de cod, fără întrebare)

e25-revizie-motor, sesiunea 43, 2026-12-26 ~23:40 (ora României). Cloud, fără placă, fără QEMU: doar citire.
Cod: OS `71eb14af` (P6-633), Cyber-GPU `c27f3bf` (`crates/nvidia-ga104/src/nefinit.rs`). Predicția, scrisă înainte: `PREDICTIE-GC-71eb14a.md`.
Temei: „da”-ul lui Adrian din 20:52 (DECIZII.md) cere, înaintea primei nopți cu G = 250, o probă **(ii) din copia punctului 88.000,
fără să scrie nimic**. Lista propusă de Cyber-GPU (`predictie_C-210_garda_creste_proba.md` §1) e cea a probei pazei de pe `cand-834i`
plus `--garda-creste 250`. Atunci `punct.ck` era 88.000. **Azi nu mai e.**

## 1. Pe discul de azi, lista propusă NU rulează (sigur, drumul urmărit de două ori)
Din `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md` (r. 14, 34): `punct-513/punct.ck` = pasul **117.064**, „oprita: buget”,
sha256 `20a67755…`. Copia 88.000 stă în `deoparte/punct-513-pas88000.ck` (`e01eb2b4…`).
1. Rândul are 170.000 de pași, deci nu e „probă” (`gpu_i14.rs:18408`): caută punctul în `punct-513/punct.ck` (`18409`, `23393–23396`).
   Niciun cuvânt nu-l face să caute în `deoparte/`.
2. Copia din `deoparte/` e doar **verificată, niciodată citită ca start**: `ckpt_513_kept_before_k5` (`23439–23449`) o cere doar
   când `punct.ck` e chiar punctul fără amprentă, neterminat (`oprit` lipsă). Și nu e chemată deloc la `--nefinit-unde` (`18494`).
   Celelalte locuri care numesc `deoparte` sunt comanda de copiere și testele (grep pe tot `kernel/src`).
3. `ckpt_513_find` (`23636`) pe punctul 117.064: fie semnătura diferă („al altui rand”), fie se potrivește și pică la
   `oprit = buget` (`23671–23673`: „rulare terminata … il rescriu”). Oricum iese `Err`.
4. Cu `--nefinit-unde`, orice `Err` merge în ramura R10-1 (`18527–18534`): **„unde e primul nefinit … REFUZAT inainte de primul pas …
   nimic trimis, punctul si acordul neatinse”**. Iese înaintea pazei acordului și înaintea oricărui pas.
5. Nimic scris: `recover` e sărit la `--nefinit-unde` (`18486–18488`), `create_dirs` găsește dosarul deja făcut.

**Deci: NU A RULAT, nimic stricat, ~5–10 min de placă pierdute.** Lipsesc toate cele trei citiri ale probei (GC-1, GC-2, GC-3).
Așteptarea GC-3 a Cyber-GPU („sha256 al punctului la început `e01eb2b4…`”) nu se mai potrivește cu discul: azi primul rând arată `20a67755…`.
Primul `antrenare punct-513` din listă e semnul: dacă arată 117.064, rândul următor va fi refuzat.

## 2. Ce se poate face pentru (ii), din cod (centrul alege)
| Cale | Ce cere | Ce atinge pe disc | Riscul |
|---|---|---|---|
| **A (o recomand)**: un cuvânt nou în OS, doar cu `--nefinit-unde`, care citește punctul din copia `deoparte/punct-513-pas<N>.ck` (de ex. `--din-deoparte 88000`) | cod nou în OS (sesiunea OS) + scenariu QEMU (se poate lipi de `…-513-punct-deoparte`, P6-629) + candidat + laborator | nimic: copia și `punct.ck` doar citite. Se verifică prin aceeași sumă la ambele capete și rândul `deoparte:` | mic. Drumul de citire e cel de azi, doar cu altă cale (probabil) |
| **B (fără cod, dar scrie pe disc)**: din Windows, `punct.ck` (117.064) pus deoparte, apoi copia 88.000 pusă în locul lui | „da”-ul lui Adrian (scriere și înlocuire în `/disk/antrenare`, neacoperite de 20:52), două copieri de mână, apoi pus înapoi 117.064 | `punct-513/punct.ck` de două ori | **mare (sigur din cod):** cât timp 88.000 stă în `punct.ck`, un rând de noapte A2 **care scrie** e PRIMIT (copia există, `23439–23449` + `18494–18495`) și reia din 88.000, scriind peste. Adică noaptea 2 refăcută din greșeală |
| **C**: doar (i), fără 88.000 | nimic nou (rândul R8P cu `--garda-scara`, cu și fără `--garda-creste 250`) | nimic | nu spune nimic despre (ii); vezi §3 |

## 3. Ce dovedește (i) (sigur, din `nefinit.rs`)
În `ScaleGuard::after_norm` (`nefinit.rs:371–378`), S urcă doar când e **sub plafon** (`self.s < self.s_max`). Fără nicio depășire,
S stă la plafon (16.384) tot timpul, deci G nu intră în niciun calcul. Pe placă, (i) „aceiași biți” e garantat din cod. Arată doar că
cele două cuvinte în plus nu schimbă alte cuvinte ale rândului (testul de formă `ciclu.rs:6896–6897` o verifică și în QEMU).
Proba care contează pentru „nu stricăm” e (ii). Fără calea A sau B, (ii) nu se poate face pe placă.

## 4. O constatare mică despre P6-633 (sigur din cod; efectul: probabil rar)
G **nu se scrie în punct**: cheile pazei sunt doar `scara`, `garda_buni`, `garda_refaceri` (`nefinit.rs:728–732`, `meta` la `756`).
Nici în semnătura punctului (`gpu_i14.rs:18410–18438`: niciun cuvânt al pazei). `ScaleGuard::resumed` (`nefinit.rs:773–807`) ia G din rândul
care reia (`..base`), nu din punct.
- Un punct scris cu G = 2.000 sub plafon, cu `garda_buni` ≥ 250, reluat de un rând cu `--garda-creste 250` e **refuzat curat** (`797–798`).
- Invers, un punct scris cu G = 250 și reluat de un rând **fără** `--garda-creste` (de exemplu o a doua pornire scrisă de mână) e **primit
  fără niciun cuvânt** și merge mai departe cu G = 2.000. E alt drum decât noaptea neîntreruptă, deci comparația A / B a lui Kronos s-ar
  strica în tăcere.
- Propunerea, în cuvinte: o a patra cheie a pazei (G) în punct. Un rând care reia cu alt G e refuzat înainte de primul pas, ca la GG-4.
  Până atunci, regula listei: a doua pornire a unei nopți cu G = 250 are rândul identic la octet (unealta `proba`).

## 5. Nevăzut și nesigur
- Textul exact al motivului din paranteză (P-GC-3: „oprita la buget” sau „al altui rand”): probabil primul. Nu schimbă refuzul.
- Nu am rulat nimic, nici în QEMU. Calea A e doar o propunere în cuvinte, pentru sesiunea OS, prin centru.
- `71eb14a` a picat la laborator din cauza `verifica-rand.py` (R39-1 al `e25-revizie-os`). Proba cere oricum un candidat mai nou.
