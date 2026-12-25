# Paza P3 cu GR-1…GR-8 (Cyber-GPU `a35449e`): a doua citire, înaintea legării `--garda-scara` în OS

`e25-revizie-motor`, sesiunea 30, 25 dec 2026, 10:33– (ora României). Cloud, fără placă. Am citit Cyber-GPU `g0-g2-fundatie` @ `a35449e`
(`nefinit.rs` r. 614-822, testele T519 `calc_c210_garda_refacere.rs` + `sim_c210_nefinit.rs`, `docs/C-210_GARDA_REFACERE.md`, nota pentru OS
`integration/cyber-universe/C-210_nota1005/README.md`) și OS `main` @ `738dd068` (`kernel/src/drivers/gpu_i14.rs`, `shell/punct_control.rs`).
Proba mea: E25-GG (SIMULARE, `proba_gg.rs`; predicția scrisă înainte, `PREDICTIE-GARDA-GR.md`, commit `9dbdbd8`).
„Sigur” = drum urmărit de două ori; „probabil” = o citire. Nimic de aici nu a rulat pe placă.

## 1. Pe scurt
- **GR-1, GR-2, GR-3, GR-6, GR-7 / GR-8 sunt închise corect în bibliotecă** (§2). Socoteala, verdictele și cheile punctului fac ce am cerut.
- **Rămân cinci locuri pentru legarea OS** (§3). Cel mai important e **GG-1**: S intră în OS în **încă trei locuri** în afară de cuvânt și de normă
  (listele, `check_clip`, `check_scale_pair`). Toate iau azi `scale`, constanta rulării. Nota pentru OS nu le numește.
- **GG-4 (sigur):** e golul GR-3 pe dos. Un punct scris cu paza la S = 8.192, citit de o rulare **fără** `--garda-scara`, merge mai departe la 16.384, fără niciun mesaj.
- **E25-GG** (dublarea lui S, pe care T519 n-o probează; SIMULARE): GG-a **DA**, cuvântul urmează și dublarea, iar w, m, v ies la bit cu martorul. GG-b **DA la refuz, NU la o parte a predicției mele** (normele, §4).

## 2. Ce am verificat în bibliotecă (`nefinit.rs`, `a35449e`)
| Locul | Ce face | Verdict |
|---|---|---|
| `InvScaleWord::to_write` (r. 660-674) | dă octeți la **orice** S nou (și la înjumătățire, și la dublare); uită confirmarea înainte de scriere | bine (sigur: codul + T519 G1 `writes = 1` fără schimbare) |
| `confirm` (r. 678-697) | trece doar dacă biții citiți = `(1/(S·n)).to_bits()`, n = `acc.n` | bine (sigur: codul + G2 refuză `0x39000000`) |
| `require` (r. 700-708) | refuză un pas la S fără cuvânt confirmat pentru S | bine (sigur) |
| `check_scale_pair_read_back` (r. 627-636) | `check_scale_pair` pe cei 4 octeți **citiți**, la adresa `plan.res + 16` | bine: închide golul „trece fără să știe dacă s-a scris” (sigur) |
| `after_step` (r. 730-744) | împarte la S-ul **pasului** (`self.s` dinaintea verdictului), apoi la n; pierdere nefinită → normă NaN | bine: GR-2 + GR-6 (sigur: codul + G4) |
| `meta` / `resumed` (r. 748-800) | `scara`, `garda_buni`, `garda_refaceri`; lipsă = plafon / 0 / 0; refuz sub plafon dacă `garda_buni ≥ grow_after` | bine (sigur): sub plafon `after_norm` golește `good` la dublare, deci `good < grow_after` mereu. La plafon `good` crește fără sfârșit, dar nu schimbă drumul (dublarea cere `s < s_max`). Reluarea din 88.000 (fără chei) = drumul neîntrerupt |
| `guard_flags_ok` (r. 807-815) | refuz cu `--doua-locuri` / `--pas-v10-opt*` | bine (sigur) |

Am citit iar și GR-8 în OS (sigur, a doua oară). Pregătirea pasului k + 1 cât placa lucrează pasul k (`gpu_i14.rs:20143-20144`) stă **în întregime** în ramura
`if slots_on` (r. 20103): între ele nu se închide nicio acoladă la nivelul ei. Fără `--doua-locuri`, nimic din pasul k + 1 nu e scris înaintea normei pasului k.

## 3. Ce rămâne pentru legarea în OS
| # | Locul (OS `738dd068`) | Ce se poate întâmpla | Sigur / probabil | Propunerea (în cuvinte) |
|---|---|---|---|---|
| **GG-1** | `gpu_i14.rs:16109` (`scale`, o dată pe rulare); `18900` / `18902` (listele: `step_mixed_flash_accum` / `step_mixed_accum(…, scale, acc_n)`); `18915` (`check_clip(&ml, scale)`); `18921-18922` (`check_scale_pair`, doar cu `--scara-513` și doar la primul pas: `scale_seen`) | Nota OS spune „`Redo` → înapoi la `prepare(k)`”, dar nu spune că **în `prepare`** S-ul trebuie să fie `guard.s` în toate trei. Dacă listele rămân la `scale`, pasul „refăcut” nu e la S / 2: semința erorii și pragul tăierii rămân la 16.384, iar cuvântul e 1/(8.192·n). Gradientul ajunge atunci la AdamW **de 2 ori prea mare**. `confirm` și `require` trec, pentru că verifică doar cuvântul față de `guard.s`, nu și față de listă. Pe drumul determinist de azi, depășirea s-ar repeta, deci după 4 refaceri rularea se oprește (zgomotos). Dar un pas care trece la a doua încercare ar primi gradientul dublat, fără niciun mesaj. | sigur că `scale` e azi în cele trei locuri (citit de două ori: `grep` + rândurile); probabil efectul (socoteală) | Cu `--garda-scara`: `guard.s` în locul lui `scale` la liste, la `check_clip` și la cuvânt. Plus `check_scale_pair_read_back` pe lista **pasului**, la **fiecare** schimbare a lui S. Asta înseamnă fără `--scara-513` și fără memorarea din `scale_seen`. Așa lista și cuvântul sunt verificate împreună. |
| **GG-2** | `gpu_i14.rs:18447` (cuvântul pentru `plan0`), `18489-18500` (zonele micro-loturilor primesc și ele cuvântul, o dată) | La o schimbare a lui S, `to_write` dă doar cuvântul lui `plan0`. Cele ale zonelor micro-loturilor rămân cu S-ul vechi. E fără urmări dacă nimic nu le citește: comentariul de la r. 18489-18490 spune că lanțul dinaintea tăieturii nu citește dincolo de ele, iar optimizatorul rulează pe zona planului. | probabil (o citire: comentariul) | Să fie scris în nota OS: cuvântul se rescrie și se citește înapoi **la `plan0.res + 16`**. `confirm` nu primește adresa, deci locul îl alege OS-ul. Proba T-G3 din QEMU să citească și un cuvânt de zonă, ca să se vadă că rămâne vechi și nefolosit. |
| **GG-3** | `gpu_i14.rs:18453-18455` (scrierea prin fereastra procesorului, `put_bytes` pe `st.mem.writer_mut()`); `20347` (`copy(...)`, citirea prin placă, folosită de `locate`) | Nota OS zice „citește 4 octeți de la `res + 16`”, fără să spună cum. Citit prin aceeași fereastră a procesorului, cuvântul arată că octeții au ajuns în fereastră. Nu arată neapărat ce vede placa. | probabil (nu am urmărit drumul ferestrei până la memoria plăcii) | Citirea înapoi prin `copy` al plăcii, ca la `locate`. Costă o copie mică doar la o schimbare a lui S. |
| **GG-4** | `shell/punct_control.rs:522-524` (`get`: cheile necunoscute sunt ignorate); nota OS punctul 4 („semnătura nu se schimbă”) | Un punct scris de o rulare cu pază, cât S = 8.192 (`scara` = 8192), e primit de orice rulare fără `--garda-scara` sau de un OS mai vechi. Rularea aceea merge mai departe la 16.384. E alt drum, ca la GR-3, fără niciun mesaj. Dacă marginea lui 16.384 s-a dus, primul pas cade iar în NaN, deci se vede. Dacă nu, nu. | sigur (`get` citit de două ori: definiția și folosirea la reluare, r. 22743-22748, plus `22517`, `22587`) | Fără `--garda-scara`, punctul cu cheia `scara` ≠ S-ul rulării să fie **refuzat**, cu mesaj (cum refuză azi K5 un punct fără amprentă). |
| **GG-5** | nota OS punctul 4 (`ScaleGuard::proposed(16384.0)`); `gpu_i14.rs:16109` (`--scara-513`) | Nu e spus ce se întâmplă cu `--scara-513 8192 --garda-scara` în același rând: paza pornește de la 16.384, iar listele de la 8.192. | probabil (nota nu le pune împreună) | Perechea fie refuzată la pornire, fie paza pornită cu plafonul = S-ul lui `--scara-513`. Una din două, scrisă. |

Ce **nu** e o problemă (verificat): `meta()` refuză un punct cerut în mijlocul unei refaceri. Pe drumul OS, punctul se scrie doar după un pas aplicat
(`20482`, după verificarea de la `20333`), deci refuzul nu poate opri o noapte. Asta ține doar dacă refacerea pleacă **înainte** de `20389`, cum cere nota (GR-5) (probabil, depinde de legare).
Tabelele „scrise o dată” ale lanțului (`19229`, `19248`, `19297`, `19322`, `19408`) sunt comparate la fiecare pas. Dacă S ar intra în ele, rularea s-ar opri cu „s-a schimbat intre pasi”, deci zgomotos, nu în tăcere (sigur la comparație; probabil că S nu intră în ele).
Podelele: `ScaleGuard::new` primește orice putere a lui 2, dar `to_write` / `confirm` refuză S < 1.024 (`probe_scale`). Cu `proposed()` (podeaua 1.024) se potrivesc (sigur).

**De știut la proba de pe placă G1–G4:** rândul ei are `--nefinit-unde`, deci nu scrie niciun punct (`ckpt_at` are `!nf_where`, r. 18594). GR-3 și GG-4 se pot proba
doar în QEMU (T-G4), nu pe placă în proba aceea (sigur).

## 4. Proba E25-GG (SIMULARE, `proba_gg.rs`, predicția `PREDICTIE-GARDA-GR.md`)
Rulat 10:47–11:10 (1.249 s), `cargo test -p nvidia-ga104 --test sim_c210_nefinit e25_gg` pe `a35449e` + `proba_gg.rs` lipit local (nimic trimis în depozitul lor).
Șirul: pasul 0 la 2.048 cu un NaN PLANTAT în `acc` → refacere la 1.024; pașii 0–1 la 1.024; `grow_after` = 2 → 2.048; pașii 2–3 la 2.048.
Martorul: aceleași S, fără pază, cuvântul scris înaintea fiecărui pas.

| # | Predicția (înainte) | A ieșit | Verdict |
|---|---|---|---|
| GG-a | S = 2.048, 1.024, 1.024, 2.048, 2.048; w, m, v la bit cu martorul; 3 scrieri (93 %) | exact șirul acesta; **0 din 1.150.720** valori w diferite, w, m, v la bit, normele la bit; cuvântul scris de **3** ori | **DA** — `InvScaleWord` urmează și dublarea |
| GG-b | OS-ul „uituc” (rescrie doar după o refacere): `require` refuză la pasul 2; w diferit (> jumătate); normele pașilor 2–3 **la fel** cu martorul (90 %) | `require` refuză la pasul **2**; **1.150.716 din 1.150.720** valori w diferite; normele **nu** sunt toate la bit | **NU** (partea cu normele). Greșeala mea: norma pasului 3 e făcută pe w-ul de după pasul 2, care e deja altul. Probabil pasul 2 are norma la fel și abia pasul 3 diferă, dar proba nu le-a tipărit separat. Restul GG-b: DA. |

Ce spune: biblioteca prinde și dublarea, dacă OS-ul cheamă `to_write` / `confirm` / `require` la **fiecare** pas, nu doar după o refacere
(T519 G1–G3 nu acopereau dublarea). Dacă OS-ul uită dublarea, `require` refuză (zgomotos). Trimis totuși, pasul strică aproape toate greutățile,
iar norma o arată doar ca o mică abatere de la pasul următor, nu ca un mesaj. Deci `require` trebuie să fie **refuz** (`?`), nu un rând în raport.
