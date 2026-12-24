# Predicție: `antrenare verifica-pachet` (runda nouă, punctul 1) — scrisă la 13:58, 24 dec 2026, înainte de cod

Baza: OS `main` la `4022d32b` + `legari/pachet/` (crate-ul `pachet_kronos` în nucleu). Biblioteca: `pachet_kronos::noapte`
(`verifica_noapte` al `e25-pachete`, FORMAT.md §34), adusă de `aduce.sh` din commit-ul hub-ului **`52e381e5f`** (ultimul al
crate-ului, `e25-pachete` e GATA) în locul lui `8812d8c0`.

**Ce ating:** un fișier nou `kernel/src/shell/antrenare_verifica_pachet.rs` (citește dosarul, socotește sumele pe bucăți și
numerele nefinite ale startului, cheamă `noapte::verifica`), două rânduri în `kernel/src/shell/mod.rs`, scenariul în
`tests/scenarios.txt` și datele lui în `tests/disk/verifica-pachet/` (un pachet bun 2 × 32 + trei stricate, fiecare altfel).
Plus `SUMA.txt` al legării `pachet/` (commit-ul nou și suma lui). Nimic din antrenare, placă, acces sau lista albă.

| # | Ce cred | Cât de sigur |
|---|---|---|
| V1 | Crate-ul nou (cu `noapte`) se construiește pentru `x86_64-unknown-none` fără nicio schimbare | 85 % |
| V2 | Pachetul bun: `BUN` în QEMU, cu aceleași rânduri `bun` ca `verifica_noapte` pe Linux (la literă) | 80 % |
| V3 | Cele trei stricate (un octet în `ferestre.bin`; o fereastră ieșită din șir cu sumele refăcute; startul cu un NaN, sumele refăcute) refuzate, fiecare cu rândul lui, la fel ca pe Linux | 85 % |
| V4 | `--forma 16x768` / `--minute 304` pe pachetul bun (2 × 32, 60 min): refuzat | 90 % |
| V5 | Avertismentele nucleului rămân 44 / 116 / 108 | 75 % |
| V6 | `antrenare-pachet-refa` și `antrenare-pachet` trec și cu crate-ul nou | 85 % |
| V7 | Pe un start de mărimea celui adevărat (392 MB, făcut aici) comanda merge în QEMU fără accelerare, sub 10 minute, cu memoria sub 80 MiB | 50 % |

## Ce a ieșit (24 dec 2026, 14:47; rândurile de sus neschimbate)
| # | Rezultatul | Verdict |
|---|---|---|
| V1 | se construiește fără nicio schimbare | DA |
| V2 | `BUN`; rândurile `bun` = `verifica_noapte` pe Linux, la literă după diacritice (39 / 39 pe toate rulările) | DA |
| V3 | cele trei stricate refuzate, aceleași rânduri ca pe Linux (octetul schimbat dă 4 motive: suma, două `pe_grupe`, `sha256` din rețetă) | DA |
| V4 | `--minute 304 --forma 12x768`: refuzat, 2 motive | DA |
| V5 | 44 / 116 / 108 | DA |
| V6 | `antrenare-pachet-refa` și `antrenare-pachet` trec (prima rulare a lui `antrenare-pachet` a picat la construire din vina mea: programul `note-r4` în lucru era în aceeași copie; reluată curat: trece) | DA |
| V7 | 390 MB: 14,9 s în QEMU fără accelerare (sub 10 minute); memoria n-am măsurat-o (din cod: ~2 MiB + fișierele mici) | DA la timp, NEMĂSURAT la memorie |
| — | prima mea așteptare din scenariu era scrisă greșit (un rând al startului așteptat altfel decât îl scrie biblioteca): scenariul a picat o dată, am îndreptat așteptarea, nu comanda | — |
