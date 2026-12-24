# R10-1 (+ R10-3) — `--nefinit-unde` reia doar din punct; rândurile care pretind un punct scris

Față de OS `main` = **`be9219b7`** (P6-607). Nimic aplicat în depozitul OS. Scrise de `e25-revizie-os`, din codul citit; probate pe procesor
(`test/`, `cargo run --release` → `IESIRE.txt`) și cu `cargo check`. Nu înlocuiesc QEMU.

## Ce schimbă
- `reparatie.diff` (R10-1, `kernel/src/drivers/gpu_i14.rs`): `nf_where` se citește mai devreme (înaintea căutării punctului, aceeași
  formulă, mutată, nu dublată) și, între ramurile `Err` ale lui `ckpt_513_find`, **prima** e: cu `--nefinit-unde`, fără reluare din punct
  = **REFUZAT înainte de primul pas**, cu motivul, „nimic trimis, punctul și acordul neatinse”. Așa nu se mai ajunge la `ckpt_513_guard`
  (care mută `acord-punct-nou.txt` în `…-folosit`) și nici la o rulare de la pasul 1 care n-ar atinge niciodată pasul stricat.
- `reparatie-R10-3.diff` (R10-3, același fișier, se aplică după R10-1 sau singur): cu `--nefinit-unde`, rândul opririi de urgență nu mai
  spune „punctul de control scris după el”, iar după rândul bugetului atins („ultimul punct de control = după pasul N, notat terminat”)
  vine un rând că NU s-a scris niciun punct.

## Ce NU schimbă
Matematica pasului, lansările, rândul exact al CERERII `be9219b` (aceeași semnătură → reia de la 88.000 ca azi), rândurile fără
`--nefinit-unde` (paza și acordul merg ca azi), `--nefinit-unde` fără `--punct-513` (pornește de la pasul 1 ca azi, fără puncte).

## Verificat aici
- `git apply --check` pe `be9219b7`: amândouă (și R10-3 peste R10-1).
- `cargo check --release` al nucleului cu amândouă: 0 erori, 45 de avertismente (= baza `be9219b7`); cu `--features qemu-test,test-gpu-sim`:
  0 erori, 108 (= baza).
- `test/`: modelul ramurilor (punctul 88.000, model scos / acord / nimic, rând exact / alt `--pasi-513`): azi 2 greșite (pornește de la
  pasul 1; acordul mutat), reparat 0; rândurile fără opțiune neschimbate.

## Proba în QEMU (de făcut de sesiunea OS)
`tools/test.sh kronos-gpu-antrenare-513-nefinit` (trebuie să treacă neschimbat) + un pas nou în același scenariu: după punctul la 2,
același rând cu alt `--pasi-513` și `--nefinit-unde` → rândul „REFUZAT inainte de primul pas … nimic trimis, punctul si acordul neatinse”,
`punct.ck` cu același sha256 înainte și după.
