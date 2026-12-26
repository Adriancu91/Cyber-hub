# PROBA-R8P-bc5d60d — răspunsul la nota centrului din 26 dec 04:05 (proba R8P, „triunghiul”)

**Data:** 2026-12-26 05:30 (ora României) · sesiunea 37 · doar citire de cod, în cloud, fără placă. Nimic nu e „pe placă”.
**Cod citit:** OS `bc5d60d5` (= `64eeb302` + documente), față de `dec23d74`. Cod schimbat: `ciclu.rs` (cuvântul `--p-impaturit`), `gpu_tur.rs` (un comutator), `gpu_i10.rs` (cele 3 programe în SIMULARE), `mod.rs` (`gpu p-impaturit-sim`, doar în build-ul de test), `gpu_i14.rs` (+145 de rânduri), Cyber-GPU fixat la `b6f38fa`. Predicția mea, scrisă înainte: `PREDICTIE-R8P-bc5d60d.md`.

## Răspunsul scurt
1. **Nu.** Niciunul dintre cele două rânduri nu scrie, nu mută și nu șterge nimic în `/disk/antrenare/punct-513/`, **nici măcar `punct-proba.ck`**. Fără `--punct-513` punctele de control sunt oprite de tot. **Sigur** (drumul urmărit de două ori).
2. **Nou pentru placă:** cele 3 programe împăturite și noua așezare a lui P. Dovada la bit e rândul RP-1 al celor două rânduri: aceleași sume.
3. **Lista:** `ore-max 2` · `antrenare punct-513` · martorul · rândul R8P · `antrenare punct-513`, fără `punct-nou`.

## §1. Nimic scris în `punct-513/` (sigur)
- **Prima încuietoare:** fără `--punct-513`, intervalul punctelor e 0 (`shell/ciclu.rs:4182`, `ckpt_513.unwrap_or(0)`). Apoi `gpu_i14.rs:18327-18336`: interval 0 → `ckpt_on = false`. Tot ce atinge dosarul stă sub `ckpt_on`:
  - `create_dirs`, căutarea punctului și paza cu acordul (`18409-18468`; singura redenumire de acord e în `ckpt_513_guard`, `23006-23033`);
  - scrierea punctului și a modelului (`ckpt_at` cere `ckpt_on`, `18779`; punctul și modelul în blocul de la `20893`, modelul la `20924`).
- **A doua încuietoare:** `--rata-pe-pas` refuză orice rând cu puncte de control (`18393-18398`). Cele două rânduri sunt deci, prin construcție, rânduri fără punct.
- **Codul nou nu atinge discul:** în diff-ul `dec23d7..bc5d60d` nu apare niciun `fs::`, `write_file`, `rename` sau `remove` (numărat: 0). Ce e nou lucrează doar în memoria plăcii: o hartă VRAM pentru fiecare program și rescrierea QMD-urilor din listă (`gpu_i14.rs`, blocurile P6-622 de la `17565` și `19723`).
- **Un refuz** (`R-8 REFUZAT …`, `NU A RULAT, nimic mapat`) iese cu `return` înaintea oricărei scrieri. Același lucru la oprirea de ceas: fără punct, nu e nimic de scris (rândul de urgență spune `(fara --punct-513: niciun punct de control)`, `21245`).
- Ce se scrie totuși: doar raportul și rândurile „pe parcurs”, în dosarul de rapoarte, nu în `/disk/antrenare` (ca în `PUNCT-88000.md`).

## §2. Ce e nou pentru placă și ce se citește ca dovadă
**Nou (sigur, din cod):**
- **3 programe noi, nerulate până acum pe placă:** `attn_fwd_tc_fold` (cu 128 de registre în QMD), `attn_back_tile0_tc_v5_fold` și `attn_back_tile_tc16_v4_fold`. Înainte de încărcare, SHA-256 se verifică de două ori, față de bibliotecă și față de începutul din notă (`b12b875d` / `4f5eb6b8` / `924589fc`). Orice nepotrivire înseamnă „nimic trimis”.
- **P așezat altfel:** fiecare strat ține doar triunghiul (36 din 64 de plăci de 64 × 64 la T = 512), deci 42.467.328 B în loc de 75.497.472 B. Pe 12 straturi se câștigă 396.361.728 B = **378,0 MiB** (am refăcut socoteala și se potrivește cu cererea).
- **`finish_folded` se cheamă pe fiecare listă finală:** la `--adunare-loturi-4`, asta înseamnă 3 lanțuri A + lanțul final pe pas (`19805`, `19876`), deci 4 liste pe pas. La 200 de pași dau **800 de liste** (sigur pentru „4 pe pas”, dacă rulează toți cei 200 de pași). Cuvântul „rescrise 12/12/12” vine doar din prima listă.
- **Pornirea nu e refuzată** (sigur): `--baza` aduce `--atentie-tc16 --atentie-v4 --atentie-ds --pas-atentie-fwd-tc` (`ciclu.rs:205`), iar `-v5` se adaugă singur lângă `--pas-q8` + `--atentie-ds` (`ciclu.rs:2896-2907`). Rândul nu are niciunul dintre `-v6` / `-h16` / `-f1` / `-pmax2` / `--mareste-16`. Forma rândului e chiar cea din testul de sine (`ciclu.rs`, P6-622: `… --zone-comune --greutati-o-data --p-impaturit --rata-pe-pas`).
- **Ce n-a văzut QEMU:** forma mare (T = 512, B = 6, H = 12, 12 straturi). QEMU a rulat T = 128, 2 straturi și 2 micro-loturi. Un refuz al bibliotecii pe forma mare e cel mai probabil eșec (probabil), dar e curat.

**Dovada în raport, în ordine:**
1. Rândul `R-8 (--p-impaturit, P6-622 …): 12 zone P impaturite pe placi 64 x 64 (42467328 B in loc de 75497472 B pe strat, B 6 H 12 T 512) = -378,0 MiB` (CALCUL, din plan).
2. Rândul `--p-impaturit (P6-622 …): attn_fwd_tc_fold (128 registre, … B) … SHA-256 verificate`.
3. La capăt: `p-impaturit: DA, -396361728 octeti, rescrise 12/12/12 (… 800 liste finale, liber dupa arena N MiB …)`. N trebuie să fie cu ~378 mai mare decât la martor (MĂSURAT).
4. **Dovada la bit:** rândul RP-1 al rândului R8P are **aceleași două sume** (pierderi + norme, greutățile de la capăt) ca martorul. Dacă alt program în afară de cele trei ar citi P în vechea așezare, sumele ar ieși diferite, deci RP-1 prinde și asta (probabil: `finish_folded` cercetează tabelele `-wq/-wqa/-cst/-csw/-pmax`, dar n-am citit biblioteca rând cu rând).
5. Informativ: martorul e rândul O din 25 dec. Dacă dă iar `49ac83a913f43a5e` / `33b6bf2d358577d0`, e o dovadă în plus că pasul nu s-a mișcat de la `3c7a01a` (PR-5, probabil).

## §3. Lista
`ore-max 2` · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --zone-comune --greutati-o-data --rata-pe-pas` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --zone-comune --greutati-o-data --p-impaturit --rata-pe-pas` · `antrenare punct-513`.
- Fără `antrenare punct-nou`, `model-513`, `roteste` sau `copiaza-pachet` (`PUNCT-88000.md`).
- Fără `--ferestre-pachet` (S230 are faza pe bucăți și ar refuza, ca la DP pe 24 dec) și fără `--faza-bucati` (P ar rămâne întreg). Loturile sunt sintetice, ca la proba din 25 dec 11:14. Sigur.
- Durata: ~6 min pe rând, plus ~15 s pentru fiecare citire de punct. Proba din 25 dec, cu 4 rânduri de același fel, a ținut 1.365 s, deci `ore-max 2` nu taie nimic. Sigur.
- Dacă rulează pe `b044821` (P6-623) în loc de `bc5d60d`, `antrenare punct-513` scrie în plus rândul `acordul: …`. Doar citește, deci rămâne neatins (probabil; n-am urmărit `b044821` de două ori).

## §4. Raportul probei (26 dec 05:58–06:11, `cand-834j`) față de `PREDICTIE-R8P-bc5d60d.md` — sesiunea 38, 08:32
Toate șase predicțiile au ținut. **PR-1 DA:** sha256 `e01eb2b4…` la ambele citiri (`rezultate/2026-12-26-workstation-r8p/REZULTAT.md`). **PR-2 DA:** 0 rânduri `punctele de control (--punct-513` / `REIAU` / `modelul de la capatul rularii` în `ciclu-auto-20261226-0604.txt` și `…-0610.txt`. **PR-3 DA:** 200 / 200 la amândouă. **PR-4 DA:** rândurile `R-8 … -378,0 MiB`, `SHA-256 verificate (b12b875d..., 4f5eb6b8..., 924589fc...)`, `rescrise 12/12/12 (… 800 liste finale …)`. **PR-5 DA:** martorul are aceleași sume ca rândul O (`49ac83a913f43a5e` / `33b6bf2d358577d0`). **PR-6 DA:** 2.024 / 2.402 MiB liberi.
