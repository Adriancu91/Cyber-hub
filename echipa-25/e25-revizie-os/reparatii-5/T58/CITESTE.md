# T58 — „fără `acc`”: programul nou și tabelul lui lipsesc din lista de memorie a trimiterilor (trecerea 58, 2026-12-29)

**Baza:** OS `wip/P6-663-b` `0f48d037` (= P6-663 + diagnosticul `0746ffeb` + T57). `reparatie.diff` se aplică și pe `0746ffeb`, `e20a35f7` și `wip/P6-663` `2842f3d6` (`git apply --check`). Un singur fișier: `kernel/src/drivers/gpu_i14.rs`, +4 rânduri (2 de cod, 2 de comentariu).

## Ce am găsit (RO58-1 · blocaj · sigur pe cod, probabil cauza opririi din SIMULARE)
În `train_513_resident`, lista `maps` (r. 18524–18630 pe `0f48d037`) e lista de memorie pe care o primește fiecare trimitere (`run_records(…, &maps, …)`). P6-663 face două lucruri noi în VRAM:
- programul `colsum_tab_add` (`tab_add_map`, r. 17377–17405: `map_vram` + `put_bytes(… r.code)`);
- pagina tabelului pe care îl citește (`nog_zone`, r. 18405–18415).

Niciunul nu e pus în `maps` (urmărit de două ori: singurele folosiri ale lui `tab_add_map` sunt r. 17377, 18405, 20169; ale lui `nog_zone` r. 18405, 20176, 20260). Programul vecin `colsum_tab` e pus (`maps.extend(cst_map); maps.extend(cst_zone);`, r. 18537–18538).

Aceeași greșeală a mai fost de două ori în OS, cu exact același mesaj: P6-231 (`attn_back_tile_tc16`) și P6-275 (`mm_tc_v9n_*`): „SIM: program necunoscut la adresa din QMD” = programul nu era în lista de memorie; pe placă ar fi fost o eroare de pagină. Diagnosticul sesiunii OS spune la fel: listele 1 … 3 au **un program în plus** față de micro-lotul 0 — acela e `colsum_tab_add`.

Ce se întâmplă azi: martorul cu `acc` trece (nu folosește programul), rândul cu `--adunare-fara-acc` se oprește înainte de pasul 1, nimic trimis. Pe placă: dacă ar fi ajuns acolo, prima listă 1 … n−1 ar fi căzut cu eroare de pagină la lansarea lui `colsum_tab_add` (blocaj; nicio scriere pe disc, pasul 1 nu se termină). După ce programul e găsit, următoarea oprire ar fi venit din tabelul lui (`nog_zone`), tot nemapat.

## Ce schimbă
Două rânduri, imediat după `maps.extend(cst_zone);`: `maps.extend(tab_add_map); maps.extend(nog_zone);`.

## Ce NU schimbă
Fără `--adunare-fara-acc` ambele sunt `None` și `extend` nu adaugă nimic: rândurile de azi (martorul, nopțile, probele) au exact aceeași listă `maps` (sigur). Nu schimbă programele, listele, semnătura punctului, poarta, nimic pe disc.

## Proba pe procesor (citire de cod, nu SIMULARE)
`t58.py` caută în `train_513_resident` toate variabilele `let X: Option<…Mapping…>` și verifică că fiecare ajunge în `maps.extend(…)` / `maps.push(…)`. Ieșirea în `IESIRE.txt`:
- `main` `76e92796`: 34 declarate, 0 lipsă;
- `wip/P6-663-b` azi: 36 declarate, **2 lipsă: `tab_add_map`, `nog_zone`**;
- cu reparația: 36, 0 lipsă. `cargo check --features test-gpu-sim` și `cargo check` trec (aceleași avertismente ca fără reparație).

Proba nu rulează nucleul: că asta e **singura** cauză a opririi o arată doar QEMU.

## Ce rămâne de probat în QEMU (sesiunea OS)
1. `--lungi kronos-gpu-antrenare-513-fara-acc`: rândul fără `acc` face pasul 1 și dă `fara acc fata de martorul cu acc … ACELEASI NUMERE`. Dacă se oprește iar, mesajul nou spune ce urmează (diagnosticul `-513-fara-acc-diag` merge mai departe la fel).
2. `boot` (testele de pornire ale listei: neschimbate).
