# Diff-urile e25-drum24 — pentru sesiunea OS (C-216)

Nimic aplicat în depozitul OS. Baza: `main` `e34476c`. Se aplică **în ordinea 01 → 02 → 03** (`git apply`, verificat aici la rând; 02 și 03 stau peste 01). Constatările: `../DRUM-24.md`.

| Diff | Ce schimbă | Ce NU schimbă | Verificat aici | Proba în QEMU care mai trebuie |
|---|---|---|---|---|
| `01-forma-proba.diff` | `shell/antrenare_mini.rs`: 20 și 24 de straturi primite doar cu `probe` (`RECIPE_LAYERS_513_PROBE`); test nou `recipe_arch_513_probe_self_test`. `drivers/gpu_i14.rs`: `probe_row` (aceeași expresie ca la r. 18519) dat lui `package_arch_513`; rândul testului nou | pe un rând care nu e probă: răspunsul și textul refuzului, la literă; testul vechi și rândul lui; 12 și 16 | `../proba` A1–A6, B1–B2; `cargo check` | `kronos-gpu-antrenare-513-start` (rândul vechi neschimbat + rândul nou de adăugat) |
| `02-lotul-probei-nu-coboara.diff` | `gpu_i14.rs`: la o formă de probă din rețetă (20 / 24), `--lot-513` care nu încape oprește rândul (`NU INCAPE la forma de proba … NU A RULAT`) | coborârea la lotul vechi pentru 12 și 16; T55-1 | `../proba` C1 (cifrele); `cargo check` | pe placă doar (forma din rețetă nu există în SIMULARE); `-513-lot`, `-513-lot-marit` neschimbate |
| `03-mareste-24-doar-proba.diff` | `shell/ciclu.rs`: cuvântul `--mareste-24` în locul lui `--mareste-16`, doar ≤ 26.000 de pași; motivul refuzului; teste de pornire. `drivers/gpu_tur.rs`: `TRAIN_513_GROW24`. `shell/mod.rs`: `gpu mareste24-sim`. `gpu_i14.rs`: `grow_to_513`, mărirea 12 / 16 → 24 doar în probă, textele, rândul DP fără DP-4 la `--mareste-24` | `--mareste-16`: gramatica, ținta, textele, rândul DP; rândurile nopții și PF-4 (PRIMIT, același text I9) | `../VERIFICA-RAND-propus.txt` față de `-azi.txt` (unealta OS-ului pe codul propus); `../proba` D, E, F; `cargo check` cu și fără `test-gpu-sim` (0 erori, 45 / 108 avertismente, ca înainte) | `boot` (testele de pornire noi); scenariul nou `-513-mareste-24` (`../DRUM-24.md` §5 p. 6); `-513-mareste`, `--lungi -513-bucati-mareste`, `-513-mareste-impaturit` |

Se pot lua și pe rând: 01 singur (drumul P, cu un pachet de 24 de straturi de la Kronos), 01 + 02, sau toate trei (drumul M, fără pachet nou). 03 folosește `probe_row` din 01.
Nevăzut: QEMU n-a rulat aici. În 03, citirea textului I9 înapoi și punerea comutatorului (`ciclu.rs`, lângă `TRAIN_513_GROW16`) sunt doar citite și compilate.
Granița: forma mare doar ca probă. Pornirea unei antrenări adevărate peste 16 straturi rămâne „da”-ul lui Adrian; diff-urile nu deschid niciun drum spre `punct.ck` sau spre un model.
