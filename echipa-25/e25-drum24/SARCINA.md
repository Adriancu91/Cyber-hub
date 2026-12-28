# SARCINA — e25-drum24 (centrul, 2026-12-28 17:48; comanda C-216, Adrian 28 dec 17:45)
**Scopul:** ce trebuie schimbat în cod ca o **probă** (nu o noapte) la 20 × 768 și 24 × 768 să poată rula pe placă, scris ca diff-uri gata de unit de sesiunea OS. Doar citire de cod + SIMULARE pe procesor; nimic pe placă, nimic în depozitul OS (îl clonezi doar pentru citire).
Citește întâi: `studiu/2026-12-28_mai-mare/REZUMAT.md`, `echipa-25/e25-revizie-motor/MAI-MARE.md` (§3, §5, §7 — rândurile de cod care refuză azi formele mari), `integrare/cyber-gpu/C-215/studiu_C-215_mai_mare_cyber-gpu.md`.
**Pași:**
1. `PREDICTIE.md`: ce crezi că cere fiecare schimbare și ce se poate strica.
2. Diff pentru lista formelor din OS (`shell/antrenare_mini.rs`, testul `recipe_arch_513_self_test`): 20 și 24 de straturi × 768 primite **doar pe un rând-probă** (cel care scrie doar `punct-proba.ck`); pe orice alt rând refuzul de azi rămâne, cu același text. Proba pe procesor a logicii (copie, ca la `e25-revizie-os/reparatii-5/`).
3. Lotul 3 × 8 (3 ferestre × 8 adunări) pe drumul rețetei: e primit azi de `--lot-513` și de poartă? Dacă nu, diff + probă.
4. Mărirea: azi știe doar 12 → 16 (`gpu_i14.rs`). Scrie ce ar cere 16 → 24 (sau 24 de la zero pe bucăți) — în cuvinte și, dacă e mic, ca diff.
5. Lista QEMU pe care sesiunea OS ar trebui s-o ruleze înainte de cererea de probă, și rândul de listă al probei (4.000 de pași, 24 × 768, 3 × 8, `antrenare punct-513` la ambele capete).
**Livrabilul:** `echipa-25/e25-drum24/` — `DRUM-24.md` (constatările, cu fișier și rând, „sigur” / „probabil”), `diff/`, proba și ieșirea ei. `PREDARE → cyber-universe` și `PREDARE → e25-revizie-motor` (să citească diff-ul) în stare. Granița: forma mare **doar ca probă**; pornirea unei antrenări adevărate peste 16 straturi e „da”-ul lui Adrian.
