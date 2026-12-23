# Z4-1 · Punctul de control într-un fișier e recitit înainte ca versiunea veche să plece

**Constatarea:** `../../CONSTATARI.md` Z4-1 (pierdere de date, sigur). Baza `6a08c8b1`. Diferențele: `reparatie.diff`.

## Ce schimbă
- `fs/bucati.rs`: `write_safe_parts` cheamă acum `write_safe_inner(path, data, None)` (aceeași purtare); o funcție nouă
  `write_safe_checked(path, data, check)`: după golirea lui `.nou` și **înainte de redenumiri** se cheamă `check(".nou")`;
  la „nu”: `.nou` e șters, versiunea veche rămâne la `path`, răspunsul `FsError::Io`.
- `shell/punct_control.rs`, drumul „un singur fișier” din `save_inner`: folosește `write_safe_checked` cu `same_sha`
  (funcție nouă: mărimea fișierului = `total` și SHA-256 citit pe bucăți de 16 MiB = SHA-256 dat de codificator, `whole`).
  La nepotrivire, eroarea spune „recitit inainte de inlocuire, dar diferit de ce s-a scris; punctul vechi ramane”.

## Ce NU schimbă
- Recitirea de după redenumiri (`load` + `same_bits`) rămâne, ca a doua pază; forma în bucăți (peste 4 GiB) era deja
  corectă și n-am atins-o; mesajul rândului din `gpu_i14.rs:19553` („punctul vechi ramane”) e acum adevărat.
- Costul: o citire în plus a fișierului nou (~1,1 GB la #513) la fiecare punct de control; memoria în plus: un tampon de
  cel mult 16 MiB. Z4-3 (de 2–3 ori mărimea în memorie) rămâne neschimbat.

## Testul pe procesor
`../IESIRE-TESTE.txt`, „Z4-1”: discul strică un octet al fișierului nou fără eroare. Azi: „recitit, dar diferit” și
punctul vechi **pierdut**; reparat: refuzat înainte de înlocuire, punctul vechi **întreg**.

## Proba în QEMU care mai trebuie (sesiunea OS)
Un comutator de test (ca `test_refuse_writes`) care schimbă un octet la următoarea scriere de date pe `/disk`, apoi
`punct_control::save_with` pe un punct mic deja scris: răspunsul e eroarea nouă, iar `load` dă punctul vechi întreg
(SHA-256 neschimbat). Scenariile existente ale punctului de control (`punct-control`, `bucati`) trebuie să rămână verzi.
