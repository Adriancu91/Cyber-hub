# R40-1 — proba `fab92af` (`--din-deoparte 88000`) va fi REFUZATĂ pe placă: faza se citește din `punct.ck`, nu din copie

**Pe ce se aplică:** OS `main` `18126e15` (P6-635; P6-634 = `fab92afd`). `git apply reparatie.diff` din rădăcina depozitului OS.
`git apply --check` trece; `cargo check --release`: 0 erori, 45 de avertismente (cât baza); cu `--features test-gpu-sim`: 0 erori.

**Drumul (urmărit de două ori, citire de cod — sigur):**
1. Rândul cererii are `--faza-bucati`, deci `patch_row` e adevărat și faza o hotărăște `row_phase_513` (`gpu_i14.rs` r. 15418 → 23533).
2. `row_phase_513` citește antetul din `ckpt_513_place` = **`punct.ck`**. P6-634 a schimbat doar fișierul căutat de `ckpt_513_find` (r. 18527), nu și pe acesta.
3. Pe disc, `punct.ck` e acum punctul nopții 2: pasul 117.064, `oprita: buget` (`rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md` p. 7).
   `reluare::row_phase` (r. 90) dă pentru el „rulare terminată” → faza pe **BUCĂȚI** (`patch_k = 4`, `after_k = 0`, r. 15419–15422).
4. Semnătura rândului se termină deci în `; bucati 4` (+ amprenta K5). Copia `deoparte/punct-513-pas88000.ck` (scrisă de `cand-801k`, fără amprentă)
   e din faza a doua: `; dupa bucati 4`. În `ckpt_513_find` (r. 23676) nu se potrivește nici direct, nici prin R14-1 (`before_k5`, r. 23688: baza fără amprentă ≠ semnătura copiei).
5. Ramura `Err(why) if nf_where` (r. 18567): **„REFUZAT inainte de primul pas … nimic trimis, punctul si acordul neatinse”.**

**Ce se întâmplă:** proba se oprește înainte de primul pas; nimic scris, nimic mutat (sigur). Se pierde doar pornirea plăcii (~5 min) și proba GC-1…GC-5 nu se face.
**Gravitate:** blocaj (proba nu rulează). Nu e pierdere de date.
**De ce n-a prins QEMU:** scenariul `kronos-gpu-antrenare-513-din-deoparte` (`tests/lungi.txt`) nu are `--faza-bucati`, iar în el `punct.ck` e un punct obișnuit.
**Ocolire fără cod:** nu există. Fără `--faza-bucati`, pachetul S230 refuză rândul („reteta 1 are faza pe bucati”); faza ar fi oricum alta decât a copiei.

**Ce schimbă reparația (6 rânduri):** în `row_phase_513`, când rândul e lung, are `--nefinit-unde` și `--din-deoparte N`, antetul se citește din aceeași copie
pe care o va relua (`aside_path`). Copia 88.000 nu e terminată și e pe simboluri → faza a doua, semnătura `dupa bucati 4` → PRIMIT DOAR pentru `--nefinit-unde`, REIAU după 88.000.
**Ce NU schimbă:** rândurile fără `--din-deoparte` (și orice rând care scrie) citesc faza din `punct.ck` ca azi; `recover` rămâne oprit pentru `--nefinit-unde`;
nicio scriere nouă; `dir` (acordul) rămâne `punct-513/`. Dacă pe disc ar exista un acord `punct-nou` care numește copia, faza ar ieși „bucăți” și rândul ar fi refuzat curat (probabil; azi nu există un asemenea acord).

**Testul pe procesor:** `test_r40_1.py` (model scris de noi al lui `row_phase`, al alegerii fișierului și al potrivirii din `ckpt_513_find`).
Pe codul de azi: „REFUZAT … faza aleasă: BUCATI”; cu reparația: „REIAU … după pasul 88000, faza pe SIMBOLURI”; fără `--din-deoparte` / fără `--nefinit-unde` nimic schimbat. Ieșirea: `IESIRE.txt`.
**Unealta `proba`:** pe `18126e15` refuză acum rândul cu motivul R40-1; pe `18126e15` + reparația (commit local `64fc9cf5`) dă GATA (`IESIRE-proba.txt`).

**În QEMU mai trebuie (sesiunea OS):** scenariul `…-din-deoparte` cu `--faza-bucati` (punct de fază a doua pus deoparte, apoi un `punct.ck` terminat la buget peste el):
`--nefinit-unde --din-deoparte N` trebuie să dea `faza pe SIMBOLURI`, `PRIMIT DOAR pentru --nefinit-unde`, `REIAU … dupa pasul N`, `puncte de control scrise in aceasta rulare: 0`.
