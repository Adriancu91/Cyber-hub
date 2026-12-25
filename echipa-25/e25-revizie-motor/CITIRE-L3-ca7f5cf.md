# Citirea cererii L-3 (`ca7f5cf`, R-3 pe faza pe bucăți) și a lui R31-1, independent

Sesiunea 35 · 2026-12-25 23:25–23:35 (ora României) · doar citire de cod: OS `ca7f5cf9` (= `0b9b9b0` + documente), plus rapoartele din hub. Nimic rulat pe placă; e citire de cod, nu SIMULARE.
Predicția pentru probă: `PREDICTIE-L3-ca7f5cf.md`, scrisă înaintea acestui fișier.
De ce acum: repararea pazei (`--garda-scara`) nu e încă în `main` (sesiunea OS lucrează la ea din 22:38). Centrul pornește o probă care se atinge de disc doar când ambele revizii spun „sigur”. Aici e a doua citire a cererii L-3, făcută separat de `e25-revizie-os` (trecerea 31).

## §0 Pe scurt
1. **R31-1 al lui `e25-revizie-os` e adevărat — sigur** (am urmărit drumul de două ori, separat). Cererea `ca7f5cf` așa cum e scrisă (cu `antrenare punct-nou` înainte) poate pierde punctul 88.000 al nopții A2. Asta se poate întâmpla pe două căi: imediat, la un rând de peste 26.000 de pași, sau la prima rulare a nopții, dacă rândul e mai scurt.
2. **Acum, pe disc, punctul 88.000 nu are acord — probabil** (după rapoartele din hub). Singurul acord scris după noaptea M-A numește pasul **116.964**, nu 88.000. Lista din 24 dec 15:27 l-a scris și nu l-a folosit, pentru că modelul de 116.964 era deja scos. Pericolul apare doar dacă o listă nouă scrie `antrenare punct-nou`.
3. **Faza pe bucăți se poate proba fără risc:** o probă cu N ≤ 26.000 de pași, fără `antrenare punct-nou` (sigur). Ea nu ajunge la trecerea spre simboluri, pentru că faza pe bucăți ține cât ceasul rețetei, 7.296 s (sigur).
4. **Calea fără nicio scriere pentru faza a doua, propusă „probabil” de `e25-revizie-os`, e bună: o fac „sigur”** pentru partea de disc. Rândul nopții A2 + `--zone-comune --greutati-o-data --fara-zone-moarte --nefinit-unde` trece de formă și reia din 88.000. Nu scrie niciun punct și niciun model.
5. Nou, mic: dovada „același sha256” de la `antrenare punct-513` e citită din octeții fișierului (~14 s). Nu e o copie din antet, pentru că punctul e „intr-un fisier” (sigur). Ar fi doar copia din index dacă punctul ar fi vreodată pe bucăți.

## §1 R31-1, drumul urmărit (fișier și rând, `ca7f5cf`)
| Pas | Ce face codul | Rândul | Sigur? |
|---|---|---|---|
| a | `antrenare punct-nou` alege pe placă **mereu** `punct.ck`, nu `punct-proba.ck`, și scrie `acord-punct-nou.txt` cu pasul și semnătura punctului de acolo (88.000) | `antrenare_model513.rs` r. 603–617 (alegerea căii: r. 605) | sigur |
| b | Un rând e „probă” doar cu `--pasi-513` ≤ 26.000; altfel punctele lui merg în `punct.ck` | `gpu_i14.rs` r. 18217–18218, `ckpt_513_place` r. 22837–22844; `ciclu.rs` r. 2445 | sigur |
| c | Rândul lung al cererii: semnătura (`pasi N`, faza pe bucăți) nu e a punctului 88.000 → `Err` → nu e probă → `ckpt_513_guard` | r. 18292, 18342–18348 | sigur |
| d | `ckpt_513_guard`: modelul lui 88.000 nu e scos, dar acordul numește exact punctul → îl mută în `…-folosit.txt` și lasă rularea să pornească de la pasul 1 → la pasul M scrie **peste** 88.000 | r. 22850–22880, apoi `ckpt_at` r. 18658 | sigur |
| e | Rândul scurt (≤ 26.000) sare peste pază (r. 18342–18345), deci acordul **rămâne pe disc** | r. 18343–18345 | sigur |
| f | Prima rulare a rândului nopții (fără `--nefinit-unde`): `row_phase_513` vede acordul → „rulare nouă” → faza pe bucăți de la pasul 1 | `gpu_i14.rs` r. 22920–22932; `reluare.rs` r. 90–94 | sigur |
| g | Semnătura „bucăți” nu e a punctului (care e „după bucăți”) → `Err`; ramura „ambele faze gata” cere `!agreed`, deci nu oprește → paza folosește acordul → peste 88.000 la pasul 4.000 | r. 18335, `ckpt_513_row_done` r. 22935–22939 | sigur |
| h | Cu `--nefinit-unde` (proba pazei, proba (b)) rândul e refuzat curat, înaintea pazei; punctul rămâne, dar proba nu mai rulează | r. 18318–18325 | sigur |

Am verificat separat că trecerea spre simboluri nu poate cădea într-o probă. Ceasul rețetei S230 dă fazei pe bucăți 7.296 s (`NOAPTEA-A2.md` r. 58: ultimul pas pe bucăți a fost 77.139, la 7.296,4 s). Un pas pe bucăți ține ~94 ms, deci 26.000 de pași fac ~2.450 s. Nici la 0,28 s pe pas nu se ajunge la 7.296 s.

## §2 Ce acord e pe disc acum (probabil: doar din rapoartele din hub)
- În rapoartele din 24 și 25 dec din `rezultate/` apar doar două `ACORD scris`: `ciclu-20261224-0325.txt` r. 45 (pasul 117.204) și `ciclu-20261224-1527.txt` r. 45 (pasul 116.964).
- În lista de la 15:27 rândul a pornit de la pasul 1 pe ramura „modelul e scos” (r. 429: `punctul vechi (pasul 116964) e scos ca model`), nu pe acord. Deci `acord-punct-nou.txt` cu pasul 116.964 a rămas nefolosit.
- `agreed()` compară textul întreg, pas și semnătură (`antrenare_model513.rs` r. 596–599). Un acord pentru 116.964 nu se potrivește cu 88.000, deci azi nu face rău (sigur din cod, dacă acordul de pe disc e acela).
- „Probabil”, pentru că nu văd discul. Un `antrenare punct-nou` dat în afara listelor din hub nu l-aș vedea.

## §3 Listele pe care le-aș pune (pentru centru și sesiunea OS; stăpâna rândurilor e sesiunea OS)
**L3-A, faza pe bucăți (scriere doar în `punct-proba.ck`, sigur):** `antrenare punct-513` · `ceas 30` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 2000 --punct-513 1000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --fara-zone-moarte` · `antrenare punct-513`. Fără `antrenare punct-nou`, fără `reia`. Martorul este același rând fără ultimul cuvânt, pentru că și el e probă. Martorul are aceeași semnătură ca rândul R-3, deci citește același `punct-proba.ck`. După o probă terminată (2.000 din 2.000) pornește curat de la pasul 1, pentru că `ckpt_513_find` dă „rulare terminată, il rescriu” (r. 23087–23089, sigur). Dacă însă proba e tăiată la mijloc, martorul o **reia** și comparația nu mai e curată. De aceea pun martorul primul sau îi dau alt număr de pași. Ce se citește: `R-3 … (faza pe bucati) … -57,0 MiB`, `check … DA`, `pornesc de la pasul 1 (…); proba: punctele ei stau separat, punct.ck neatins`.
**L3-B, faza pe simboluri după bucăți (nicio scriere, sigur pentru disc):** `antrenare punct-513` · `ceas 30` · rândul nopții A2 cuvânt cu cuvânt + `--zone-comune --greutati-o-data --fara-zone-moarte --nefinit-unde` · `antrenare punct-513`.
- Forma e primită (probabil până trece `verifica-rand.py`). Cuvintele se citesc de la coadă în ordinea `--nefinit-unde`, `--fara-zone-moarte` (cere înainte `--zone-comune` / `--greutati-o-data`), `--greutati-o-data`, `--zone-comune`, apoi `--faza-bucati` (`ciclu.rs` r. 321–357).
- Reia din 88.000 (sigur). Cuvintele zonelor nu intră în semnătură: semnătura e `ckpt_513_signature` r. 22998, plus adaosurile de la r. 18219–18252 (adunare, mărit, loturi, ferestre, bucăți, după bucăți, amprenta). Punctul fără amprentă e primit doar cu `--nefinit-unde` (R14-1, r. 18294–18300), ca la proba (b).
- Nu scrie nimic (sigur). `ckpt_at` e fals cu `--nefinit-unde` (r. 18658), iar rândul de capăt numără punctele (r. 21075–21080). Oprirea la buget nu scrie (r. 21110). Codul punctelor și al semnăturii e neschimbat de la `0bdc50d` la `ca7f5cf` (diff-ul are doar textele R-3).
- R-3 nu e refuzat. Cere zonele comune, fără F7, cu GELU lipit (r. 15963–15976); GELU lipit vine din `--baza` (`ciclu.rs` r. 205). La M / Z / O + R-3 (`cand-834e`) aceleași cuvinte au mers pe placă.
- Ce se citește: `REIAU … dupa pasul 88000` și `R-3 … (faza pe simboluri, dupa bucati) … -228,0 MiB` cu `check … DA` la primul pas reluat (`k == start`, r. 16240, 20975–20983). Apoi, la 16.384, NaN-ul de la 90.290 apare probabil iar (PL-5) și rularea se oprește după ~2.300 de pași, adică ~10 min. La capăt: `puncte de control scrise in aceasta rulare: 0`.
- Variantă, dacă centrul vrea și viteza fazei a doua cu R-3 pe mai mulți pași: același rând + `--scara-513 8192` după `--nefinit-unde` (r. 314). E tot fără scriere, iar `ore-max 1` o oprește pe la ~97.900, ca proba (b) (B3 din `PROBA-B-c579448.md`: ultimul `antrenare punct-513` nu mai rulează).

## §4 Propunerea în cuvinte (fără diff; e a sesiunii OS și a centrului)
La fel ca `e25-revizie-os`: `antrenare punct-nou` să refuze un punct neterminat al unei rulări care se poate relua, fără model, cum e 88.000, dacă lista nu-l numește pe pas. Sau acordul nefolosit să fie șters la capătul listei care l-a scris. În plus: rândul `antrenare punct-nou` din raport să spună dacă punctul numit e „neterminat, se poate relua”. Câmpul există deja în `antrenare punct-513`: „capatul rularii: NU”. Așa, cine citește lista vede pericolul înaintea rândului lung.
**Proba în QEMU**, cum a propus `e25-revizie-os`: un `punct.ck` mic, neterminat, pe bucăți-apoi-simboluri; o listă cu `antrenare punct-nou` și o probă scurtă; apoi rândul lung. Azi punctul e rescris la primul punct de control. Reparat: rândul lung e refuzat sau reia.
