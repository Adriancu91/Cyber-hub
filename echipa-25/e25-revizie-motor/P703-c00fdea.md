# `c00fdea` (`cand-908i`) — P6-701 (R74-1), P6-703 (RO72-1) și proba C7 față de predicția mea

Sesiunea 75, 30 dec 2026 20:30, doar citire de cod (OS `c00fdea`, față de `7cfb89d` = `cand-908g`). Nimic rulat pe placă sau în QEMU. Predicția pentru primul rând nou, scrisă înainte: `PREDICTIE-P703-c00fdea.md`.

## §1. Proba `7cfb89d` (C7) față de `PREDICTIE-C7-7cfb89d.md`: 7 / 7
C7-0 … C7-5 toate cum am scris (sumele RP-1 la fel ca la `b976dc1`, 200 / 200, liber 1.280, `punct.ck` 117.064 cu aceeași sumă la capete, `punct-proba.ck` neatins, fără `NU A RULAT`), iar pasul a fost 347,995 ms (prezis 348 ± 3,5). Riscul pe care îl vedeam (stația / stickul) nu s-a arătat. Sursa: `rezultate/2026-12-30-workstation-c7/REZULTAT.md`.

## §2. Ce s-a schimbat de la `7cfb89d` la `c00fdea` pe drumul plăcii: nimic — sigur
`git diff 7cfb89d c00fdea` nu atinge `kernel/src/drivers/`, `nvidia_ga104/` sau `pachet_kronos/` (urmărit de două ori: lista de fișiere și diff-ul pe acele dosare, gol). Schimbările de nucleu sunt în `shell/auto.rs`, `shell/reluare.rs`, `shell/antrenare_verifica_pachet.rs`, `shell/antrenare_model513.rs` (alegerea rândurilor, refuzuri, un rând de text) și în ferestre / navigator. Deci pașii, sumele și memoria rândurilor de placă sunt cele probate azi la C7.

## §3. Cererea `c00fdea`: scrie, mută sau șterge ceva nou în `/disk/antrenare/`? Nu — sigur
- `antrenare verifica-pachet` folosește doar `fs::kind`, `fs::list`, `fs::on_stick`, `fs::read`, `fs::read_all`, `fs::size` (toate apelurile din fișier, numărate); regulile stau în `pachet_kronos::noapte::verifica`, care primește octeții în memorie și nu are acces la disc. Niciun `write` / `create` / `remove` / `rename`.
- Ce scrie lista nopții 1 rămâne ce scria pe `d65c717` (copia în `deoparte/`, acordul lui `punct-nou`, punctele nopții) — citit în `NOAPTE1-d65c717.md` §2. P6-703 doar **oprește** lucruri: `auto.rs` r. 419–427 (r. 421) pune `LIST_REFUSED` dacă textul rândului nu conține `: BUN: …`; atunci r. 328–336 (rândurile cu `--start-pachet` / `--ferestre-pachet`) scriu `NU A RULAT … nimic trimis`, iar `antrenare_model513.rs` r. 637–640 refuză acordul.
- `LIST_REFUSED` se șterge la începutul fiecărei liste (`auto.rs` r. 271), deci un refuz nu trece la lista următoare (sigur).

## §4. P6-701 repară R74-1 cum am propus — sigur
- Antetul `== [k/N] <rând> ==` se scrie în raport înaintea lui `in lucru (inceput):` (`auto.rs` r. 292 și 307), cu `k` = locul în `plan.commands`, aceeași listă pe care o primește `reluare::decide` (`auto.rs` r. 184). La o reluare, bucla pornește de la același loc și scrie același antet (r. 272, `skip(first_row)` păstrează numărul).
- `reluare::cut_row` ia antetul dinaintea **ultimului** `in lucru (inceput)`; `decide` îl folosește doar dacă rândul de pe acel loc are exact textul tăiat, altfel cade pe vechea regulă (primul cu același text). Deci: tăiat în al doilea din cele două rânduri identice → reia al doilea; tăiat a doua oară după reluare → tot al doilea; tăiat în primul → primul. Testele de pornire din `reluare.rs` acoperă toate trei.

## §5. P6-703 și reluarea: o întrebare pe care am verificat-o — nu e o gaură (sigur)
**Întrebarea:** RO73-2 (`e25-revizie-os`) a văzut că un rând oprit pentru pachet primește totuși `in lucru (inceput)` (r. 307 vine înaintea verificării de la r. 328). Dacă după un pachet refuzat curentul cade în rândurile scurte de la capăt (`punct-513`, `model-pe-stick`), reluarea ar putea lua drept „tăiat” al doilea rând al nopții. Iar la reluare `LIST_REFUSED` e șters și rândul `verifica-pachet` sărit. Ar porni atunci noaptea pe pachetul greșit?
**Răspunsul: nu.** `decide` cere semnătura punctelor scrisă de rândul tăiat (rândul `pe parcurs … #513: semnatura punctelor de control: …`, `row_signature`). Un rând oprit pentru pachet n-a ajuns la driver, deci n-a scris-o → `Err("randul a fost taiat inainte de primul pas …")` și lista nu se reia. În plus, o listă ajunsă la capăt (și ESUAT) e închisă (`close_list`, redenumită `teste-facut-…`) și nu se mai pornește. Urmărit de două ori (`reluare.rs` r. 74–84 și 155–158; `auto.rs` r. 307 → 328).
**Ce rămâne de știut:** după o pană în timpul nopții (pachet BUN), reluarea sare peste `verifica-pachet` și nu verifică pachetul din nou. E corect cât timp nimeni nu schimbă pachetul între pană și repornire (stația oprită); îl trec doar ca „de știut” (probabil fără urmări).

## §6. De citit la prima listă pe `cand-908i`
1. În primul minut sau două: `antrenare verifica-pachet: /disk/antrenare/pachet: BUN: pachetul se poate folosi pentru noapte`. Dacă e REFUZ, motivul stă pe rândurile de deasupra (`REFUZ  …`); lista nu pornește noaptea, iar punctul 117.064 rămâne neatins.
2. `antrenare punct-513` de la început și de la sfârșit: aceeași sumă `20a67755…1c8c`.
3. După orice pană: `== RELUARE 1 din N: …`, urmat de antetul **aceluiași** rând care a fost tăiat (`[5/8]` sau `[6/8]` în lista de 8 rânduri din `LISTA-NOPTII.md` §8), fără „REFUZAT” la al doilea rând al nopții.

Sunt de acord cu RO73-1 (`e25-revizie-os`): rândul să fie primul și în proba de 200 de pași pe pachetul nou, ca BUN să se vadă pe pachetul adevărat înaintea nopții.
