# PROBA-P624-8e6c77a — răspunsul la nota centrului din 26 dec, 07:06 (paza pe două locuri, `8e6c77a` = `e8e88a3`)

**Data:** 2026-12-26 08:32 (ora României) · sesiunea 38 · doar citire de cod: OS `8e6c77a2` față de `bc5d60d5`, Cyber-GPU `b6f38fa` (aceeași bibliotecă: `kernel/Cargo.toml` neschimbat). În cloud, fără placă. Predicția, scrisă înainte: `PREDICTIE-P624-8e6c77a.md`.
Rândurile din cod sunt din `kernel/src/drivers/gpu_i14.rs` la `8e6c77a`, dacă nu scrie altfel.

**Ce s-a schimbat în nucleu de la `bc5d60d`:** P6-623 (`antrenare punct-nou` refuză un punct neterminat fără model, afară de `antrenare punct-nou <pas>`; `antrenare punct-513` are un rând nou despre acord) și P6-624 (paza pe două locuri, ~350 de rânduri în `gpu_i14.rs`). `ciclu.rs`, `urgenta.rs`, `reluare.rs` neschimbate.

## §1. Rândurile cererii pot scrie, muta sau șterge ceva în `/disk/antrenare/punct-513/`? — **NU, sigur** (drumul urmărit de două ori)
- Fără `--punct-513`, fiecare `test-placa` pune `TRAIN_513_CKPT_EVERY = 0` (`ciclu.rs` r. 4182, la fiecare rând, deci nimic rămas de la un rând dinainte). Atunci `ckpt_off_why = Some("")` și **`ckpt_on = false`** (r. 18345–18355).
- Tot ce scrie pe disc stă sub `ckpt_on`: `create_dirs` și `ckpt_513_guard`, singurul loc care mută sau șterge `acord-punct-nou.txt` (r. 18428–18487, funcția r. 23281–23300); punctul (`save_with`, r. 21217) și modelul de la capăt (`write_model`, r. 21197) doar sub `ckpt_at`, care cere `ckpt_on` (r. 18798). **`punct-proba.ck` nu e atins:** locul probei e ales tot acolo, dar folosit doar sub `ckpt_on`.
- A doua plasă: `--rata-pe-pas` refuză orice rând cu puncte de control („NU A RULAT, nimic trimis”, r. 18411–18417).
- Codul nou al pazei pe două locuri (r. 16171–16183, 20298–20412, 20481–20690) nu are nicio operație pe disc: doar scrieri în arenă, copii prin placă și trimiteri.
- **`acord-punct-nou.txt`:** rândurile nu ajung la `ckpt_513_guard`. Rândul nou din `antrenare punct-513` (`agree_state`, `shell/antrenare_model513.rs` r. 615–624) doar citește fișierul (`fs::read_all`). `antrenare punct-nou` nu e în listă.
- **Dovada din raport:** la fiecare rând `… (fara --punct-513: niciun punct de control)` (r. 21520), niciun `punctele de control (--punct-513`, `REIAU` sau `modelul de la capatul rularii`; `antrenare punct-513` la ambele capete cu sha256 `e01eb2b4…` și același rând `antrenare punct-513: acordul: …`.

## §2. Pornirea, ce e nou pentru placă și dovezile
**Pornirea e primită (sigur).** `--baza` aduce cele două locuri. Fără `--nefinit-unde`: `guard_two = true`, `slots_on = true` (r. 16180–16182). Biblioteca e întrebată de „două locuri” doar fără forma nouă (`guard_flags_ok(slots_on && !guard_two, …)`, r. 16359), deci refuzul GR-8 nu apare. Celelalte refuzuri ale pazei: rulare lungă, pas mixt, adunare, fără `--scara-513`, fără `--pas-v10-opt` (r. 16353–16358). Rândul cererii le trece pe toate. Paza nu refuză `--rata-pe-pas`.

**Nou pentru placă (sigur, din cod):**
1. **Ordinea trimiterilor.** Pasul k pleacă în două bucăți: până la tăietură, apoi `opt_step` + copiile înapoi. După verdict, bucata a doua a pasului k e urmată imediat de prima bucată a pasului k + 1, pe celălalt loc (r. 20632–20669). Pasul k + 1 citește `w`, pe care `opt_step` al pasului k îl scrie. Ordinea pe care se bazează e aceeași ca la martor: un singur canal, executat la rând; și martorul pune părți ale pasului k + 1 în coadă în spatele pasului k (probabil la fel de sigur ca la martor).
2. **Cuvântul locului 2:** la pasul 1 se scriu ambele cuvinte și se citesc înapoi prin placă. Cel al locului 2 se citește printr-o copie de 16 B în plus (r. 20341–20376). Fiecare loc are `res`-ul lui (`Plan::into_slot`, Cyber-GPU `train_step.rs` r. 2722–2733): sigur, două cuvinte în două locuri.
3. **O pagină de înregistrări în plus pe loc** (r. 17652–17654): memoria practic neschimbată.

**Neprobat de cererea aceasta** (cum spune și sesiunea OS): refacerea și schimbarea lui S pe două locuri, adică pregătirea aruncată. De știut pentru noaptea în care apar: un pas refăcut rămâne pe același loc (`slot = k % 2`, r. 19028, sigur), iar rata unui pas refăcut e cea a primei încercări (`step_lr` după index, r. 19021, sigur).

**Unde se duce costul (probabil, din cod + o măsură din raportul martorului R8P):** la verdict, placa stă. Procesorul citește norma și pierderile ultimului micro-lot direct din VRAM, prin fereastră, câte un cuvânt: 6 × 512 = 3.072 de citiri (r. 20577). Celelalte trei micro-loturi se citesc din RAM. Rândul `antrenare mini` din `ciclu-auto-20261226-0604.txt` r. 168 dă 65 de cuvinte în 65 µs, deci ~1 µs pe cuvânt: **~3–4 ms pe pas cu placa oprită, ~+1,2–1,5 % față de 268 ms**. Pregătirea pasului următor rămâne suprapusă, ca la martor. Dacă P624-2 iese la limită, aici e câștigul: verdictul ar putea lua pierderea din RAM după bucata a doua (nu se schimbă acum nimic).

**Ce se citește în raport:**
- Pornirea: `--garda-scara (P6-624, forma pentru noapte): doua locuri de lot pastrate …`; `comenzile unui pas (paza pe doua locuri, P6-624): <need> octeti (… parti pana la taietura + … dupa) …`. Dacă rândul are la capăt „(bucata pasului urmator asteapta locul)”, prima bucată a pasului următor nu încape lângă a doua și costul crește: de notat lângă P624-2.
- La pasul 1: `paza scarii: inaintea pasului 1 (scrierea 1, locul 1): … (biti 0x37800000) …; celalalt loc: 0x37800000` (S = 16.384, n = 4: 1/65.536 = 0x37800000, sigur).
- La capăt: `… de 1 ori la locul 1 si de 1 ori la locul 2 (P6-624, doua locuri); N parti … trimise dupa verdictul pasului dinainte, 0 pregatiri aruncate`, `0 refaceri`. N = 999 × numărul de părți de până la tăietură (pașii 1…999 își pregătesc următorul pas; la ultimul nu).
- **P624-1 la bit (sigur ca drum, probabil ca rezultat):** în raport, norma și pierderile vin din aceleași copii în RAM ca la martor (r. 20982–21026). Norma se împarte la `guard_s_step` = 16.384 = S-ul martorului, apoi la n = 4. Fără NaN, calculul pe placă e același. Dovada: cele două sume RP-1 (pierderi + norme, greutățile de la capăt) la fel cu ale martorului din aceeași listă. La 1.000 de pași nu există o sumă mai veche de comparat.
- **P624-2:** rândul `banc antrenare … ms pe pas <X>` (ca `269.383` în `…-0604.txt` r. 586) la martor și la pază; `placa ms pe pas` alături.
- Rândul `NU TRECE (vezi randurile de mai sus)` poate apărea la amândouă (loturi sintetice cu `--rata-pe-pas`, RP-7), ca la R8P.

**O mică lipsă (probabil fără efect):** perechea GG-1 (pragul tăierii din listă față de cuvântul citit înapoi) se verifică doar pe lista locului 1, la pasul 1. Lista locului 2 nu e verificată separat. E făcută cu același S (`prep.s == g.s`, r. 20382–20388), deci riscul e mic. Propunere în cuvinte: aceeași verificare și la primul pas al locului 2, după fiecare schimbare a lui S.

## §3. Lista
```
ceas 40
antrenare punct-513
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 1000 --rata-kronos --start-pachet --adunare-loturi-4 --rata-pe-pas
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 1000 --rata-kronos --start-pachet --adunare-loturi-4 --garda-scara --rata-pe-pas
antrenare punct-513
```
Fără `antrenare punct-nou`, fără `--punct-513`, martorul primul. **Ceasul:** la R8P, 4 rânduri cu 200 de pași au durat 723 s. De aici: pornirea unui rând ~4,9 min, plus ~0,27 s pe pas. Un rând de 1.000 de pași ia ~9,5 min, deci lista ~20 min. `ceas 30` ar ajunge (~10 min rezervă), dar `ceas 40` e mai liniștit. O tăiere de ceas nu scrie nimic oricum (§1), doar ar pierde cifra P624-2 și ultimul sha256. **`ore-max`** nu trebuie: niciun rând nu se apropie de o oră. Dacă îl pui, `ore-max 1` nu se declanșează.
