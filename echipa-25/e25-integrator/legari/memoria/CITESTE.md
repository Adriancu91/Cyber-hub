# Legarea `memoria`: `kronos --memoria <tabel>` (runda nouă, punctul 4) — **PREGĂTITĂ, NELEGATĂ**

**Nu se aplică fără hotărârea lui Adrian** (nota centrului 13:32, (4): „legarea adevărată e hotărârea lui Adrian; diff-ul stă gata,
ca împerecherea Telecomenzii”). Nimic nu e aplicat în depozitul OS.
Baza: `main` la **`4022d32b`** cu cele nouă legări de dinainte (ultima `desface-parquet`); **aceasta vine a zecea**
(rândurile de lângă din `user/Cargo.toml`, `tests/scenarios.txt`, `kernel/Cargo.toml` sunt ale lor). `git apply legare.diff`
(are binare: cele patru tabele mici de probă). `user/Cargo.lock` / `office/kgb-proba/Cargo.lock` nu sunt în diferență: prima construire
adaugă `numarari`, fără descărcări.

## Ce face
`run kronos [optiuni] <text> --memoria <tabel> [--memoria-lambda L] [--memoria-alfa A]`: la fiecare simbol nou, alegerea greedy se face pe
p(y) = (1 − λ) · softmax(logiți)(y) + λ · p_tabel(y | ultimele K simboluri), cel mai mare p (primul la egalitate). λ implicit 0,4 și α 4
(ale probelor e25-memoria, `cod/simG_gen.py`); λ ∈ [0, 1], α > 0. Netezirea și coborârea la context mai scurt sunt ale crate-ului
`numarari` (neatins); amestecul e `numarari::amesteca`.
- **Oprit implicit.** Fără `--memoria` nu rulează nimic nou: aceeași ramură `kgr::argmax(&logits)` ca înainte (o singură potrivire
  `match` în jurul ei), deci aceleași simboluri, la bit.
- Tabelul: `MEMNUMv1` sau `MEMNUMv2` (cu bitul `masa`), deschis cu `deschide_verificat` (suma SHA-256 din antet + structura), citit
  întreg într-o zonă proprie (`read_all` al lui `kronos`, ca modelul); vocabularul lui trebuie să fie al modelului.
- **Doar la continuarea simplă** (și `--intreaba`, `--repetitie`): refuzat cu examenele, notele, `--note-ec1`, `--gpu`, `--conversatie`,
  `--fereastra`, `--rezuma`, `--vectori`, `--control`, `--codeaza`. `--memoria-lambda` / `--memoria-alfa` fără `--memoria`: refuzat.
- Pe ecran, la fiecare rulare cu ea: `memoria PORNITA (--memoria, pregatita, nelegata): …` și la capăt câte simboluri au ieșit altfel
  decat greedy-ul modelului.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `user/numarari/` (nou) | crate-ul `echipa-25/e25-memoria/numarari` din hub commit `a3d09e1ed` (`Cargo.toml` + `src/`, fără `legatura/`, `examples/`), **neschimbat**; suma: `(echo Cargo.toml; find src -type f \| LC_ALL=C sort) \| xargs sha256sum \| sha256sum` = `37ec186a…` |
| `user/src/kronos_memoria.rs` (nou) | deschiderea tabelului, softmax-ul în f64 (`mate::exp`, al calculatorului), amestecul, alegerea |
| `user/src/bin/kronos.rs` | cele trei steaguri, refuzurile, deschiderea după model, alegerea în bucla de generare, două rânduri pe ecran |
| `user/Cargo.toml` | `numarari = user/numarari` |
| proba | trăsătura `test-kronos-memoria`, `kernel/src/tests/kronos_memoria.rs`, un rând în `kernel/src/main.rs` și `tests/mod.rs`, scenariul `kronos-memoria`, `tests/disk/kronos-memoria/memoria/*.tab` |

**Nu schimbă:** nucleul (în afară de probă), `kgr.rs`, antrenarea, notele, `--gpu`, lista albă a modului automat. Nimic din acces sau criptare.

## Ce am verificat aici (SIMULARE pe procesor, în cloud; modelul mic cu greutăți la întâmplare, NU Kronos)
| Proba | Rezultat |
|---|---|
| `git apply --check` pe copie curată a lui `4022d32b`, după cele nouă legări | da (și binarele; fișierele = cele probate, la octet) |
| `cargo check --release` al programelor | 0 erori, **12 avertismente, ca baza** |
| QEMU `kronos-memoria`, model `mic_q8_0.kgr` (vocabular 16.384), text `100,101,102`, 8 simboluri | fără steag `[8803, 3604, 3604, 3604, 8069, 13843, 3604, 3604]`; **λ = 0: aceleași** (0 din 8 schimbate); λ = 1 cu v1 și cu v2: `[103 … 110]` = argmax-ul tabelului singur calculat **pe Linux** cu același crate (`proba/fa_tabele`); λ = 0,4 de două ori: la fel de ambele dăți; 6 refuzuri (suma, vocabularul 96, fișier lipsă, λ fără tabel, λ = 1,5, cu `--note-ec1`), cod 2; cadrele toate înapoi |
| QEMU pe copia cu toate zece: `kronos-memoria`, `kronos-kgr`, `kronos-note-ec1`, `desface-parquet`, `boot` | **5 / 5** (`kronos-kgr` 118 verificări, `kronos-memoria` 25, neschimbate cele vechi) |

**Ce NU arată proba (cinstit):** pe modelul mic cu greutăți la întâmplare softmax-ul e aproape plat, deci la λ = 0,4 câștigă tabelul la
fiecare pas, ca la λ = 1. Amestecul e verificat la capete (0 și 1) și la repetare, nu pe un caz „la mijloc” cu un oracol. Nimic aici nu
spune cât ajută sau strică memoria pe Kronos: SIM-G (`e25-memoria/simG/REZULTAT.md`) a găsit că **la argmax memoria duce la recitarea
textului de învățare**, iar `kronos` alege doar greedy. Asta e o întrebare pentru Kronos / Adrian înainte de legare.

## Ce mai trebuie înainte de legare (nu de mine)
1. Hotărârea lui Adrian (și λ, α, tabelul: e25-memoria propune `s2,t` sau `s3,t`, `numara_pachet --taiat` al `e25-pachete`).
2. Memoria: tabelul se citește **întreg** (`read_all`, zone `mem_map`): tabelul tăiat al lui S225 e ≤ 10,7 GB (SOCOTIT de e25-pachete);
   pe workstation de văzut dacă încape în RAM lângă model. Neprobat aici (tabelul de probă are 99 KB).
3. Viteza: la fiecare simbol, distribuția tabelului pe tot vocabularul (V numere f64) + softmax-ul în f64; în QEMU, pe vocabularul
   16.384, 8 simboluri în ~190–320 ms față de 90 ms fără (informativ). Pe Kronos, de măsurat.
4. Proba sesiunii OS: `tools/test.sh kronos-memoria kronos-kgr kronos-note-ec1`.

## Pentru `e25-revizie-os` (al doilea cititor)
De citit: `user/src/kronos_memoria.rs` (`pick`: softmax, contextul = ultimele K din textul dat + generat, alegerea, numărătoarea
„altfel decât greedy”) și în `kronos.rs` ramura `None => kgr::argmax(&logits)` (că fără steag nu se schimbă nimic). Testul: `tools/test.sh kronos-memoria`.

## Cum se reface proba
`cargo run --release -- <clona OS>/tests/disk/kronos-memoria/memoria` în `proba/fa_tabele/` (dependența: `e25-memoria/numarari` din același hub):
scrie cele patru tabele (din simboluri inventate: șirul 100…131 de 6 ori între bucăți pseudo-aleatoare; v1 K 4; v2 K 3 cu tăierile
„singur de la 2” + trepte; v96 pe vocabularul 96; `stricat` = v1 cu un bit schimbat) și tipărește oracolul pentru λ = 1. Niciun text.

Predicția, scrisă înainte: `PREDICTIE.md`.
