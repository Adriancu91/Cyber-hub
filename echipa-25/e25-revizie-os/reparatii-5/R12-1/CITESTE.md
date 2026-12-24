# R12-1 — `tools/verifica-rand.py` nu mai rulează deloc după P6-608 (`--scara-513`)

Față de OS `main` = **`638d03c3`** (P6-608; `b04649d1` după el schimbă doar documente, diferența se aplică și acolo). Nimic aplicat în
depozitul OS. Scris de `e25-revizie-os`, din codul citit; probat pe procesor. Nu înlocuiește QEMU.

## Ce se întâmplă azi (sigur: rulat de două ori, pe `be9219b7` și pe `638d03c3`)
`ciclu.rs` cheamă acum biblioteca Cyber-GPU (`nvidia_ga104::nefinit::probe_scale`) în `board_command_form` (rândul 307) și în
`board_refusal_hint` (rândul 1218). `verifica-rand.py` copiază aceste funcții într-un program mic pentru calculator, fără bibliotecă:
copia nu se mai compilează, unealta iese cu codul 2 pentru **orice** rând, nu doar pentru cele cu `--scara-513`.
Urmări: pașii CI care cheamă `tools/verifica-rand.py` (`.github/workflows/ci.yml:295-309`) pică, deci candidatul nu iese verde;
centrul nu-și mai poate verifica rândurile (nici cu unealta `proba`, care folosește `verifica-rand.py` al versiunii de pe stick).
Pe `be9219b7` același rând e PRIMIT cu codul 0. Gravitate: **blocaj** (nicio probă nouă nu trece de verificare), nu pierdere de date.

## Ce schimbă `reparatie.diff`
- `kernel/src/shell/ciclu.rs`: o funcție mică `scale_513_ok(x)` = „putere a lui 2 între 1.024 și 16.384”, aceeași regulă ca `probe_scale`,
  folosită în cele două locuri în locul bibliotecii; în `self_test` o verificare că `scale_513_ok(x)` = `probe_scale(x)` pentru x = 0 … 70.000
  (dacă biblioteca își schimbă regula, `boot` pică în QEMU, nu tace).
- `tools/verifica-rand.py`: copiază și `scale_513_ok`.

## Ce NU schimbă
Rularea pe placă (în `gpu_i14.rs` S trece tot prin `probe_scale` și `check_scale_pair`), textul I9, rândurile primite și refuzate,
motivele. Nimic din punctele de control.

## Verificat aici
- `git apply --check` pe `638d03c3` și pe `b04649d1`: trece.
- `cargo check --release` al nucleului reparat: 0 erori, 45 de avertismente (= baza).
- `verifica-rand.py` reparat: rândul vechi din CI și rândul probei (b) PRIMITE; `--scara-513 12000` și `--scara-513` fără `--nefinit-unde`
  REFUZATE cu motivul (`IESIRE.txt`).
- `test/` (`cargo run --release`, biblioteca la `1951888`): pe 0 … 1.000.000, `probe_scale` primește exact 1024, 2048, 4096, 8192, 16384,
  iar `scale_513_ok` dă la fel peste tot (0 diferențe).

## Proba în QEMU (de făcut de sesiunea OS)
`tools/test.sh boot kronos-gpu-antrenare-513-scara` (trebuie să treacă neschimbat, acum și cu verificarea nouă din `self_test`), apoi
pașii CI cu `tools/verifica-rand.py`.
