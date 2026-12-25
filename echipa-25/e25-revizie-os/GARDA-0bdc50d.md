# Proba pazei (`--garda-scara --nefinit-unde`, din 88.000) — răspunsul la nota centrului 25 dec 18:30

Scris de `e25-revizie-os`, 2026-12-25 ~20:30, după `PREDICTIE-30.md`. **Doar citire de cod**: OS `0bdc50d1` (= `cand-834g` după stare; binarul de pe stick nu l-am văzut), Cyber-GPU `a35449e` (fixat în `kernel/Cargo.toml`). Fără QEMU, fără placă. Fișierele OS schimbate de P6-616 față de `e96a8e54`: `gpu_i14.rs`, `gpu_tur.rs`, `ciclu.rs`, `shell/mod.rs`, `Cargo.toml` (+ `tests/lungi.txt`, `docs/`). `urgenta.rs`, `auto.rs`, `punct_control.rs`, `fs/` **neatinse**, deci ce am urmărit la trecerile 10, 12, 22, 24, 28 despre scrieri rămâne valabil.

Rândul cererii: `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --garda-scara --nefinit-unde`.

## (1) Scrie, mută sau șterge ceva în `/disk/antrenare/punct-513/`? — NU (sigur)
- **Pornirea.** `ciclu.rs` 321–331 și `board_test` 3226–3235: `--nefinit-unde` scos, apoi `--garda-scara`; restul rândului e cel de la (a) / (b). Semnătura punctului (`gpu_i14.rs` 22971–22982 + 18214–18249) **nu conține paza** (nici `--nefinit-unde`, nici S), deci se găsește același `punct.ck` (pașii 170.000 > 26.000 → nu e probă, `ckpt_513_place` 22810–22816). Paza cu acordul și căutarea punctului: același cod ca la (a) / (b). Cele trei refuzuri noi ale pazei (16269–16285, 18374–18376 cheile din punct, 18390–18394 GG-4) sunt toate `return` **înaintea** verificării de loc (Z4-2) și a oricărei trimiteri; niciunul nu scrie.
- **În timpul pașilor.** `ckpt_at` (18653) are `!nf_where`: niciun punct; `ckpt_cut` e 0 pe placă (18200). Singura scriere nouă din P6-616 legată de punct e `ck.meta.push` (20768–20773), **în interiorul** blocului de punct, deci nu rulează. Cuvântul 1/(S·n) se scrie în VRAM (`put_bytes` la `varena.pa`, 20144–20150) și se citește înapoi în RAM (`copy` 16 B, 20151): nimic pe disc.
- **La refacerea unui pas.** Ramura `Redo` (20407–20466) citește `g` / `acc` VRAM → RAM pentru `locate` (doar cu `--nefinit-unde`, o dată), scrie rânduri de raport și face `continue 'steps`. Nicio cale de fișier.
- **La oprirea de `ore-max`.** `over_budget` (18822–18826) → `budget_last`; cu `--nefinit-unde` nu se scrie punct nici la oprire (R10-3, 21083–21085) și niciun model (21048–21052). Rândul de dovadă rămâne `--nefinit-unde: puncte de control scrise in aceasta rulare: 0`. Oprirea se hotărăște doar după un pas aplicat (20715): după un `Redo` se sare direct la încercarea nouă, deci oprirea nu cade niciodată „în mijlocul unei refaceri”.
- **Pachetul:** paza nu deschide niciun fișier (am căutat în diff `fs::`, `punct_control`, `save`, `write_whole`, `create_dirs`: nimic adăugat).

## (2) Pasul refăcut pornește din aceleași w, m, v? — DA, nimic aplicat pe jumătate (sigur)
- Tăietura e **chiar înaintea lui `opt_step`**: `opt_split` (Cyber-GPU `nefinit.rs` 277–291) cere un singur `opt_step` și ultimul în lista micro-lotului G; OS-ul pune tăietura la `q_g[len − 1 − n_out]` (19733–19740) și o verifică iar în lista finală (20349–20357, altfel „NU A RULAT”, nimic trimis). Bucata 0 se trimite și se **așteaptă** sincron (`run_records`, 20476–20497) înainte de citirea normei.
- **w, m, v** apar ca argumente doar la optimizator (`train_step.rs` 3665–3680, `os::Args { w, m, v }`); restul listei de dinaintea tăieturii scrie `g`, `acc`, `res`. Deci dacă `opt_step` nu e trimis, w, m, v sunt cele de după pasul aplicat anterior.
- **`acc`** e scris întreg de micro-lotul 0 (`grad_accum.rs` 258–261: `target.g = self.acc`), la fel ca la fiecare pas de azi (comentariul P6-435 g, 18215–18219); **`res[0]`** e suprascris de `gnorm` Finish (fără adunare, `gnorm.rs` 5–8); **pasul AdamW** (`adam_t`, corecțiile) vine din `step` pus de CPU în listă, iar `prepare(k)` e chemat din nou cu același `k` (`k_next = k`, 20464). Rata: aceeași ca la prima încercare (`redo_lr`, 20463 + 18864–18868, GR-4).
- Nimic din încercare nu intră în pierderi, norme, timpi (`continue 'steps` e înaintea lui `board_ns.push`, 20505 și a citirilor de după pas).

## (3) Cuvântul 1/(S·n) rescris și citit înapoi la fiecare schimbare a lui S? — DA (sigur)
- La începutul fiecărui pas (20139–20161): `word.to_write(acc, &plan0, s)` dă octeți **ori de câte ori S-ul pazei diferă de cel confirmat** (`nefinit.rs` 668–683) — la primul pas, după o înjumătățire și după o dublare. Scriere → copie de 16 B de pe placă → `confirm` (685–703: biții trebuie să fie exact 1/(S·n), altfel eroare, nimic trimis) → `require(s)` înaintea oricărei trimiteri.
- Perechea: listele pasului sunt făcute la S-ul pazei (`s_now`, 18852, 18976–18993 — și lanțurile A, prin același `mixed_list`, 19658), iar `check_scale_pair_read_back` (20168–20178) compară pragul de tăiere din fiecare lansare de normă cu cuvântul **citit înapoi**, la fiecare schimbare a lui S.
- Cuvintele 1/(S·n) din zonele micro-loturilor A (scrise o dată, la 16.384, 18550–18559) **nu sunt citite niciodată**: lanțurile A sunt tăiate la prima lansare `opt:` (`opt_start`, `grad_accum.rs` 476), iar toate lansările care citesc `res + 16` sunt `opt:*` (`opt:descalare`, `opt:norma-*`, `opt:pas`). Deci nu încurcă (sigur).

## (4) Ce listă recomand
Lista de la `gata/economie/PROBA-0bdc50d.txt` (unealta `proba`, 264 de octeți, sha256 `5ab37fac…`):
```
ceas 30
ore-max 1
antrenare punct-513
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --garda-scara --nefinit-unde
antrenare punct-513
```
- **`ore-max 1` e de ajuns pentru G1–G4:** ele cer pașii până la 90.400, adică ~2.400 de pași (~15 min la ritmul lui (b), 88.000 → 97.927 într-o oră). Cu `ore-max 1` rularea merge pe la ~97.500–97.900 (pasul trimis în două bucăți costă o trimitere în plus pe pas; o refacere ~1 pas).
- **Bonus pe care îl dă ora întreagă (probabil):** dacă la 90.290 se reface, S = 8.192 până la ~92.290 (2.000 de pași buni), apoi **S urcă înapoi la 16.384**: a treia scriere a cuvântului, citită înapoi (`scrierea 3`, `biti 0x38000000`). E singura probă pe placă a dublării; dacă după 92.290 NaN-ul revine la 16.384, apare încă o refacere (nu o oprire: oprirea vine abia la 5 la rând sau sub 1.024).
- **Ce lipsește, nu e stricăciune:** la `ore-max` lista se închide, deci **ultimul `antrenare punct-513` nu rulează** (R29-1; la fel ca la (b), B3 al reviziei motorului). Al doilea sha256 se ia din primul rând al listei următoare. Dovada „nimic scris” din raport: `--nefinit-unde: puncte de control scrise in aceasta rulare: 0` + `--nefinit-unde: la oprire NU s-a scris niciun punct de control`.
- Rândurile de așteptat sunt cele din cerere; în plus, la capăt, `paza scarii la capat (--garda-scara, P6-616): … cuvantul 1/(S*n) scris si citit inapoi prin placa de N ori; R refaceri` (N = 1 fără NaN; 2 cu o refacere; 3 dacă S a și urcat înapoi).

## Cine a scris punctul și ce cere cel care îl citește
Punctul 88.000 a fost scris de `cand-801k` (`36dee32`), fără amprenta K5 și **fără cheile pazei**. `0bdc50d` îl ia la o rulare `--nefinit-unde` (R14-1 / P6-611, cod neschimbat) și, fără chei, pornește paza de la 16.384 / 0 / 0 (`ScaleGuard::resumed` cu `None`, `nefinit.rs` 773–810; rândul `punctul de pe disc e fara cheile pazei: 16384 / 0 / 0, ca azi`). Probele (a) și (b) au reluat același punct pe aceeași cale (raportul `…-1819`: `REIAU … dupa pasul 88000`), deci nimic nou aici (sigur).

## Unealta `proba` (R30-1, R30-2 — mărunte, reparate)
- **R30-1 (sigur):** pe hub-ul de azi unealta **refuza** această listă: compara rândul cu cel mai nou raport `REIAU`, care acum e proba reluării din `punct-proba.ck` (13.000 de pași, `…-2001`), nu noaptea din `punct.ck`; și nu scotea `--garda-scara` (și `--nefinit-unde --scara-513 S` din rândul raportului) înainte de comparare. Acum alege raportul reluat din **același fișier** (`punct.ck` / `punct-proba.ck`, după `TRAIN_513_STEPS_NO_CKPT_MAX`) și scoate de pe ambele rânduri cuvintele care nu intră în semnătură.
- **R30-2 (sigur):** nota `ore-max` spunea „punctul de control scris”, fals pentru un rând `--nefinit-unde`. Acum spune că nu se scrie niciun punct și că o a doua listă ar porni iar din același punct.
- Teste: **29 / 29** (`gata/economie/teste/IESIRE.txt`, pe `0bdc50d1`); cazurile noi 27 și 29 **pică pe unealta de dinainte** și trec reparat.
