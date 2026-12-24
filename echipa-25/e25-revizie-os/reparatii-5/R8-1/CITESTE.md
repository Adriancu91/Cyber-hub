# R8-1 (+ R8-2) — rândul de memorie `--lot-513` socotit pe 12 straturi la o rulare de 16 (OS `main` `fa2e17d0`, P6-605)

Scris de `e25-revizie-os` (runda a cincea, trecerea 8), după codul citit. Nimic aplicat în depozitul OS; hotărăște sesiunea OS.

## Ce e greșit (sigur: drumul urmărit de două ori, în cod și cu proba)
`train_513_resident` (`kernel/src/drivers/gpu_i14.rs`): verificarea `--lot-513 N` (P6-208, r. 15441–15490) face planul arenei cu `a`
(r. 15454) **înainte** ca P6-605 să înlocuiască `a` cu forma din rețeta pachetului (r. 15566). La o rulare B (16 straturi, `--lot-513 3`)
rândul „lot 3 x 128 (--lot-513 3): arena … MiB + zona lansarilor … KiB … incap” arată arena modelului **de 12**.
Proba (`../verificari-605/`, bibliotecile Cyber-GPU `253b531`, aceleași ca nucleul): la 3 × 128 rândul ar scrie **1.807 MiB** în loc de
**2.321 MiB**; la 3 × 512, **3.092** în loc de **3.957 MiB** (lipsesc 22 %). Foaia de pornire B (`e25-revizie-motor/B-PORNIRE.md`,
citirea 7 „Memoria”) citește tocmai acest rând.

**Cât de grav:** mărunt (o citire greșită a memoriei în raport). Nu pierde date și nu pornește nimic greșit: după el vin poarta L5
(`model_mare::preflight` pe forma de 16, r. 16118) și `batch_fits` pe arena adevărată; amândouă văd 16 straturi.
Singurul alt efect: dacă rândul de 12 ar spune „NU INCAPE”, lotul s-ar întoarce la 2 și rularea ar fi refuzată mai târziu, la împărțirea
ferestrelor (2 × 8 ≠ 24), deci tot fără pagubă.

## Reparația (`reparatie.diff`, față de `fa2e17d0`)
Mută blocul P6-605 L2 (citirea formei din rețetă + proba ei în SIMULARE) **înaintea** verificării `--lot-513`; `pkg_start` și
`shared_req` se citesc acolo din aceleași comutatoare (rândurile lor de mai jos rămân, dau aceeași valoare). Nimic altceva schimbat:
aceleași refuzuri, aceleași rânduri, doar ordinea lor în raport (rândul „forma din reteta pachetului” vine înaintea rândului `lot`).

**`reparatie-R8-2.diff`** (separat, text): rândul startului (`shell/antrenare_mini.rs:1180`) scrie „{} tensori = forma #513 si a retetei”
și la 196 de tensori (16 straturi). Devine „= forma retetei (16 straturi)”, iar la 12 „= forma retetei (12 straturi, #513)”.
Mărunt, sigur. Foaia B (verificarea 1) caută „196 tensori”: cuvintele de dinainte nu le schimbă.

## Ce am verificat aici
- `git apply --check` pe `fa2e17d0`: amândouă da.
- `cargo check --release` al nucleului cu amândouă: 0 erori, 44 de avertismente (= baza); și cu `--features qemu-test,test-gpu-sim,test-auto`: 0 erori.
- Proba pe procesor: `../verificari-605/` (`cargo run --release` = `IESIRE.txt`): cifrele de mai sus. Nu e un test al ordinii din nucleu
  (aceea se vede doar în QEMU), ci arată cât de departe e rândul de azi de cel corect.

## Ce NU schimbă
Poarta L5, `batch_fits`, startul, ferestrele, punctele de control, semnătura. În SIMULARE modelul rămâne cel mic (P6-605 nu-l citește din rețetă).

## Proba în QEMU (a sesiunii OS)
`tools/test.sh kronos-gpu-antrenare-513-start` (rândul „forma din reteta (L2, P6-605, SIMULARE): … MERGE” tot acolo). Pe placă, la B:
rândul „lot 3 x 128 (--lot-513 3): arena 2321 MiB …” (cifra de 16 straturi, nu 1807), după rândul „forma din reteta pachetului (L2, P6-605): 16 straturi …”.
