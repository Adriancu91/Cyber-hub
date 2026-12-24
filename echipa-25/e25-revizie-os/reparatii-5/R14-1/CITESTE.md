# R14-1 — `--nefinit-unde` primește punctul de dinainte de K5 (nota centrului 24 dec 21:08)

Față de OS `main` = **`b04649d1`** (zona e aceeași ca în `be9219b`). Nimic aplicat în depozitul OS. Scrise de `e25-revizie-os`; probate pe
procesor (`test/`, `cargo run --release` → `IESIRE.txt`) și cu `cargo check`. Nu înlocuiesc QEMU. De ce: `../../PUNCT-FARA-AMPRENTA.md`.

## Două forme (alegi una)
- `reparatie.diff`: singură, pe `b04649d1` (mută citirea lui `nf_where` înaintea căutării punctului — aceeași formulă, mutată, nu dublată).
- `reparatie-peste-R10-1.diff`: după `../R10-1/reparatie.diff` (R10-1 face deja mutarea). **Recomandat:** R10-1 + aceasta, împreună.
  Amândouă: `git apply --check` trece (pe `b04649d1`, respectiv pe `b04649d1` + R10-1).

## Ce schimbă (`kernel/src/drivers/gpu_i14.rs`)
- `ckpt_513_find(…, before_k5_ok)`: cu `before_k5_ok` = `nf_where`, un punct **fără amprentă**, **la mijlocul rulării** (fără `oprit`),
  a cărui semnătură e **exact** cea de azi fără amprentă, e primit. Tot ce urmează rămâne: startul (P6-554), pasul, bugetul, mărimile,
  cele cinci zone (K2). `Resume513.before_k5` spune că s-a primit așa.
- Un rând în raport: „punctul de pe disc e fara amprenta datelor … PRIMIT DOAR pentru --nefinit-unde (R14-1 …); amprenta datelor de acum:
  ferestre.bin <64> index.json <64>” — centrul pune `ferestre.bin` lângă `a9e175fd…` (S230).
- `ckpt_513_guard_self_test`: punctul vechi primit cu `true`, refuzat ca azi cu `false`, al altui rând refuzat și cu `true`, punctul cu
  amprentă primit obișnuit.

## Ce NU schimbă
Orice rulare fără `--nefinit-unde` (K5 strict, ca azi); punctul cu amprentă; capătul fazei pe bucăți; punctul oprit la buget; alt rând;
alte date (punct cu amprentă diferită). Matematica pasului, lansările. Nimic nu se scrie în punct (sub `nf_where` toate scrierile stau
sub `ckpt_at`, fals — r. 20253–20298 pe `b04649d1`).

## Verificat aici
- `cargo check --release` al nucleului: 0 erori, 45 de avertismente (= baza); cu `--features qemu-test,test-gpu-sim`: 0 erori, 108 (= baza).
  Ambele forme.
- `test/` (logica semnăturii din `ckpt_513_find`, peste `ckpt_guard` real din Cyber-GPU `1951888`): 8 cazuri; azi cazul A (punctul
  88.000 + Q-25 + `--nefinit-unde`) e refuzat „fara amprenta”, reparat PRIMIT; celelalte 7 la fel azi și reparat. Biblioteca se ia
  dintr-o copie locală (`git worktree add --detach ../gpu-1951888 1951888` lângă dosarul hub-ului; calea e în `test/Cargo.toml`).

## Proba în QEMU (de făcut de sesiunea OS)
`tools/test.sh` cu scenariul care rulează `ckpt_513_guard_self_test` (K2 / K5) + `kronos-gpu-antrenare-513-nefinit` neschimbat; dacă se
poate, un pas nou în acesta din urmă: punctul scris fără amprentă (semnătura fără coada K5), același rând cu `--nefinit-unde` → rândul
R14-1 + „REIAU de la punctul…”, „puncte de control scrise in aceasta rulare: 0”, `punct.ck` cu același sha256 înainte și după.
