# `CITIRE-AB.md` pusă pe OS-ul care are R14-1: ține, cu trei îndreptări mici
e25-revizie-motor, sesiunea 24, 2026-12-25 ~05:00. Doar citire de cod, în cloud, fără placă. **Nimic nu e rulat pe placă.**
Citit: OS `main` `09b9240d` (= candidatul `3955688` P6-611 + documente, după `e25-integrator` tura 7), OS `36dee32` (noaptea 1),
Cyber-GPU `1951888` (commit-ul fixat în `kernel/Cargo.toml` al OS-ului) și `f4cc9ec` (cel fixat în `36dee32`).
Predicția `PREDICTIE-AB.md` (AB-1 … AB-5) rămâne **neschimbată**: nicio probă n-a rulat încă (`rezultate/os-automat/2026-12-25/` nu există la 04:55).

## 1. Ce a intrat de la foaia de la 03:36
R14-1 (+ R10-1, R10-3) e în `main`. Diferența `432463b0 → 3955688` în `gpu_i14.rs`: doar primirea punctului la reluare și rânduri de raport;
**nimic în matematica pasului** (sigur: am citit toate cele 68 de rânduri schimbate).

## 2. Verificările, una câte una
| # | Întrebarea | Răspunsul | Unde (OS `09b9240d`) | Sigur / probabil |
|---|---|---|---|---|
| V1 | Proba (b) (`--nefinit-unde --scara-513 8192`) primește punctul 88.000, ca (a)? | **Da.** Semnătura punctului nu conține S: se face din formă, pași, lot, rată, start, adunare, ferestre, faze, amprentă — fără scară. Comentariul de la `--scara-513` spune la fel: semnătura n-are S, de aceea scara merge doar cu „nimic scris”. | `gpu_i14.rs` r. 18140-18180 (semnătura), r. 16203-16204 (comentariul), r. 22464-22475 (`ckpt_513_signature`) | sigur (urmărit de două ori) |
| V2 | La (b) e pornit și „nimic scris” (`nf_where`), deci și primirea R14-1? | **Da.** `--scara-513 S` e primit doar dacă cuvântul dinainte e `--nefinit-unde`; amândouă se scot de la capătul rândului, scara întâi. | `shell/ciclu.rs` r. 306-315 și 3127-3137; `gpu_i14.rs` r. 18187, 18196 | sigur |
| V3 | Se scrie ceva peste punct la (a) / (b)? | **Nu.** Punctele: `ckpt_at` cere `!nf_where`; modelul se scrie doar în blocul lui `ckpt_at`; tăierea de probă e 0 pe placă; paza acordului rulează doar pe ramura de eroare, iar eroarea cu `--nefinit-unde` iese înaintea ei. | r. 18521; 20299 → 20327; 18125; 18251 și 18222 | sigur (la fel ca `DP-DISEARA.md` §4 pe `be9219b`, citit acum a doua oară pe codul nou) |
| V4 | Pasul nopții e același ca în `36dee32` (de el depinde AB-1)? | **Probabil da.** Cyber-GPU `f4cc9ec → 1951888`: în fișierele pasului (`q8_step`, `grad_accum`, `q8_train`, `mm_s8_v9`, `mm_tc_v10`, `colsum_tab`, `train_profile`) **zero rânduri scoase**, doar adăugări (numărat). În OS (`gpu_i14.rs`, 76 de rânduri de cod scoase) cele de pe drumul pasului sunt: plafonul micro-loturilor 4 → 8, scara citită din `--scara-513` (implicit aceeași 16.384), un loc de control în plus doar cu `--zone-comune`, alegerea zonelor și `g = acc` la micro-lotul 0 neschimbate fără `--zone-comune`. Rândul probelor nu are `--zone-comune`. | diff `36dee32..09b9240d`, `gpu_i14.rs` (hunk-urile cu `clamp(2, 8)`, `shared_on`) | probabil (n-am urmărit toate cele ~1.100 de rânduri adăugate) |
| V5 | Rândul de citit că punctul a fost primit | „punctul de pe disc e fara amprenta datelor (scris inainte de K5) … PRIMIT DOAR pentru --nefinit-unde (R14-1; …); amprenta datelor de acum: ferestre.bin … index.json …”, apoi „REIAU … dupa pasul 88000”. Dacă apare „unde e primul nefinit (--nefinit-unde, R10-1) REFUZAT inainte de primul pas”: nimic trimis, punctul și acordul neatinse. | r. 18202; 18224 | sigur (textul din cod) |

## 3. Îndreptări la `CITIRE-AB.md`
1. §2 punctul 4: împărțirea normei la S e acum la **`gpu_i14.rs:20156`** (era 20138 pe `432463b0`; aceeași linie de cod, mutată de R14-1). Scara: tot r. 16066.
2. §4 ultimul punct (lăsat „de urmărit”): **|g| din `locate` e în unitățile lui S**, nu adevărat — probabil, puternic: norma citită din `res[0]` se împarte la S și apoi la n (r. 20155-20160), deci `acc` ține gradientul înmulțit cu S (și sumat pe cele n micro-loturi), iar `g` cu S. Urmarea: „max |g| finit” **nu se poate pune lângă 65.504** ca dovadă de margine. Depășirea se face în părțile f16 ale drumului înapoi, nu în `g` (f32). Pentru regula din §3 contează doar **câte valori nefinite** și **în ce tensor**, nu |g|.
3. Referința `nefinit.rs:242-266` rămâne bună: fișierul e identic între `1951888` (fixat în OS) și `d52979c` (citit la 03:36).

## 4. Ce rămâne de văzut doar în raport
- AB-1 (rândurile din (a) identice cu `1624`) e martorul lui V4: dacă pică, OS-ul nou a schimbat pasul, iar (b) nu se mai citește față de A2 (`CITIRE-AB.md` §2.1).
- Regula de despărțire margine / derivă (`CITIRE-AB.md` §3) rămâne cum a fost scrisă, înaintea cifrelor.
