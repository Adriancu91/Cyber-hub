# T75 / RO75-1 — în lista de modele, calea lungă ajunge lipită de mărime

**Față de:** OS `main` `e1f448ea` (P6-712). `git apply --check` trece. SHA-256 al diff-ului: `b8b17273…37cc` (`sha256sum RO75-1.diff`).
**Fișierul atins:** doar `user/src/bin/kronos.rs` (+5 / −2). Verificat pe procesor: `cargo check --release --bin kronos` în `user/` trece (doar avertismentele de azi; am verificat că verificarea chiar citește `kronos.rs`, cu o greșeală pusă dinadins și scoasă apoi).

## Ce e greșit azi (mărunt, sigur — socotit de două ori)
P6-711 pune mărimea modelului la capătul din dreapta al rândului, la `right - 10 - 6·n` (n = caracterele mărimii), și scurtează calea cu `n + 2` caractere, ca să rămână „2 între”. Dar calea se socotește de la `left + 10` până la `right`, nu până la `right - 10`: cele 10 px din dreapta nu sunt scăzute. Când calea e mai lungă decât încape (fereastra mai îngustă de ~900 px, căi lungi din `/disk/antrenare/…`), sfârșitul ei ajunge la 2–7 px de mărime, nu la 12: „…pas_117064.kgr821 KiB”. Modelul `t75.py`: cel mai mic loc azi **2 px**, cu reparația **12 px**.

## Ce schimbă
- Locul mărimii (`size_x`) se socotește o dată; calea are voie până la `size_x - 12` (2 caractere). Fără mărime (nu se poate citi) totul rămâne ca azi.

## Ce NU schimbă
Rândul ales (bara aurie, culoarea), „(in folosinta)”, căile scurte, fereastra de 960 px cu căi sub 96 de caractere (acolo locul e 26 px și azi), clicul și rotița (`pick_at`, `pick_wheel`), testul QEMU de azi (calea lui are 39 de caractere: nu se taie).

## Proba pe procesor
`python3 -I t75.py` → `rezultat_t75.txt`: TOATE TREC (toate lățimile 640…1920 px, mărimi de 5…9 caractere, rândul în folosință și cel obișnuit).

## Proba în QEMU (a sesiunii OS)
În `test_kronos_window`, la proba P6-711: o copie a modelului mic cu un nume lung (~60 de caractere) în `/disk/antrenare/lista-proba/`, fereastra adusă la 640 × 400 cu colțul, lista deschisă; pe rândul acelui model, între ultimul punct de text al căii și primul al mărimii, cel puțin 10 px de fond (azi ~3). `kronos-fereastra` întreg trebuie să treacă.
