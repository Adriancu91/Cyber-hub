# T74 / RO74-1 — colțul tras peste marginea ecranului face din nou o pânză la fiecare pixel

**Față de:** OS `main` `bdafc195` (P6-708). `git apply --check` trece. SHA-256 al diff-ului: `3a9c183c…28df` (`sha256sum RO74-1.diff`).
**Fișierul atins:** doar `kernel/src/ui/server.rs` (+18 / −5). Verificat pe procesor: `cargo check --release` în `kernel/` trece (doar avertismentele de azi).

## Ce e greșit azi (sigur, urmărit de două ori)
P6-704 (RO70-2) sare peste pașii mai mici de 8 px comparând mărimea **cerută** de cursor cu mărimea de acum a ferestrei (`size_to`). Dar `set_client_size` taie mărimea la locul rămas pe ecran și la minimul programului. Când o latură a ajuns la margine (sau sub minim), diferența pe ea rămâne mereu ≥ 8, deci pragul nu mai oprește nimic: fiecare mișcare de 1 px pe cealaltă latură face iar o pânză nouă (până la ~8 MiB) și un desen întreg. Modelul `t74.py`: lățimea la margine, 200 de mișcări în diagonală → **185 de pânze azi**, 25 cu reparația.

## Ce schimbă
- O funcție mică `fit_client` dă mărimea pe care fereastra o poate lua (locul de pe ecran, minimul); `set_client_size` o folosește (aceeași socoteală ca azi), iar `size_to` măsoară pragul de 8 px pe mărimea tăiată.

## Ce NU schimbă
Mărimea exactă la eliberarea butonului, mărirea / înapoi, ferestrele fără colț, evenimentele `Resize`, testul QEMU de azi (200 de pași, loc destul: tot 25 de pânze).

## Proba pe procesor
`python3 -I t74.py` → `rezultat_t74.txt`: TOATE TREC (cazul 2: azi 185, cu reparația 25; cazul 3, sub înălțimea minimă: azi 225, cu reparația 50).

## Proba în QEMU (a sesiunii OS)
În `test_kronos_window`, după proba RO70-2: colțul dus până la marginea din dreapta a ecranului, apoi încă 200 de mișcări (+1, +1) cu butonul ținut; `resized_total()` pe drum ≤ 27 (azi ~ câte o pânză pe mișcare). `kronos-fereastra` întreg trebuie să treacă.
