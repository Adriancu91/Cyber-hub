# Legarea `aduna_pachet` în OS: comanda `antrenare aduna-pachet` — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** Baza: `main` la **`8b2923cc`**, cu cele nouă legări de dinainte aplicate întâi (ultima
`desface-parquet`); **aceasta e a zecea**, înaintea lui `memoria` (care rămâne nelegată). Cel mai simplu: `bash
<hub>/echipa-25/e25-integrator/legari/aplica-toate.sh <hub> <clona OS>` (vezi `../LEGARI-TOATE.md`).

**Atenție, crate-ul `pachet_kronos` s-a schimbat:** `../pachet/SUMA.txt` arată acum commit-ul hub-ului **`3a3d9249d`** (suma
`86ec16de…`; runda 14 a `e25-pachete`: `aduna`, `zstd`, parquet DELTA / GZIP, `verifica_noapte` la zi). Înainte era `52e381e5f`.
`aduce.sh` îl ia pe cel nou; toate legările se aplică și trec cu el (mai jos).

## Comanda
`antrenare aduna-pachet <vechi> <nou> <iesire> [--minute M] [--forma LxE] [--start SHA] [--ferestre SHA] [--pasi N] [--vocabular V]`
- fiecare dosar: o cale `/…` sau un nume = `/usb/antrenare/pachete/<nume>` (ca `copiaza-pachet <nume>`, `/usb2` când OS-ul a pornit
  de pe discul propriu); deci `antrenare aduna-pachet S230_A2_v1_t304 S232_nou S232_B` scrie pe stick, lângă celelalte, iar după
  aceea `antrenare copiaza-pachet S232_B` îl pune pe discul propriu;
- implicit `--forma 16x768` (brațul B) și vocabularul plăcii 16.384, ca programul de pe Linux.

Judecata e toată în `pachet_kronos::aduna::planifica` + `noapte::verifica` (FORMAT.md §37 și §34 ale `e25-pachete`), neschimbate:
`SHA256SUMS` cel nou decide ce intră; rețeta, startul și sumele trebuie să vină din dosarul nou; fără subdosare și fără fișiere
nelistate în dosarul nou; fiecare fișier ales are suma cerută; un dosar vechi stricat e prins de sumele lui. Apoi pachetul „închipuit”
(fiecare fișier citit de unde vine) e judecat întreg **înainte de a scrie ceva**. La orice refuz: `N-am scris nimic.`
Copia: fiecare fișier ca `<nume>.incomplet` (niciodată peste ceva), suma socotită din octeții scriși, recitit de pe disc și socotit
încă o dată, abia apoi numele adevărat; la capăt dosarul scris e judecat încă o dată, de pe disc, și trebuie să aibă exact fișierele
alese, la octet. Nimic nu se șterge.

**Deosebiri de programul de pe Linux, făcute dinadins:** (1) `SHA256SUMS` se scrie **ultimul** (Linux scrie în ordinea numelor): o copie
tăiată nu arată niciodată ca un pachet; dosarul care iese e același, la octet; (2) ieșirea nu poate fi dosarul nopții
`/disk/antrenare/pachet` (acolo scrie doar `copiaza-pachet`, cu protocolul lui); (3) înainte de copiere se cere loc pe volumul ieșirii
(toți octeții + 1 MiB). Textele bibliotecii, fără diacritice (fontul consolei).

**`antrenare verifica-pachet` adus la zi în aceeași legare** (cu crate-ul nou): aceleași opțiuni noi ca `verifica_noapte`
(`--start`, `--ferestre`, `--pasi`, `--vocabular`; implicit vocabularul plăcii, `0` = nu se cere), rândurile `ATENTIE` (pachetul rămâne
bun) și un rând de numărare a lor; citirea și judecata stau acum în funcții comune (`read_folder`, `judge`, `lines`, `option`), pe care
le folosește și `aduna-pachet`. Pachetele de probă ale scenariului `verifica-pachet` sunt făcute din nou (`../verifica-pachet/proba/fa_pachete`,
amestecul fără spații: OS-ul refuză acum comanda cu spații, regula `noapte::comanda_os`), iar scenariul cere `--vocabular 64` acolo unde
pachetele mici au vocabularul 64.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `kernel/src/shell/antrenare_aduna_pachet.rs` (nou, ~250 de rânduri) | comanda |
| `kernel/src/shell/antrenare_verifica_pachet.rs` | ajutoarele comune, opțiunile noi, `ATENTIE` |
| `kernel/src/shell/mod.rs` | `pub mod`, rândul din `antrenare`, rândul din `folosire` |
| proba | scenariul `aduna-pachet` (`test-shell`), `tools/after-aduna-pachet.sh`, `tests/aduna-pachet/SUME.txt`, `tests/disk/aduna-pachet/` (420 KB), `tests/disk/verifica-pachet/` refăcut |

**Nu schimbă:** `copiaza-pachet`, `antrenare pachet`, `pachet-refa`, antrenarea, placa, accesul, lista albă a modului automat
(`antrenare aduna-pachet` e o comandă a consolei; dacă o vreți într-un `teste.txt`, hotărâți voi / centrul).

## Ce am verificat aici (SIMULARE pe procesor, în cloud; nimic pe placă, nimic cu un pachet adevărat)
| Proba | Rezultat |
|---|---|
| `git apply --check` + `git apply` pe `8b2923cc` după cele nouă; apoi și `memoria` peste ea | da / da |
| `cargo check --release` al nucleului (fără trăsături / `qemu-test` / `qemu-test,test-gpu-sim`) | 0 erori din prima; avertismente 44 / 116 / 108, ca baza |
| crate-ul nou (`3a3d9249d`) pentru `x86_64-unknown-none` | se construiește fără nicio schimbare |
| `aduna_pachet` pe Linux (programul `e25-pachete`, neschimbat) pe perechile din `proba/fa_perechi/` | perechea bună: cod 0, dosarul = pachetul întreg al lui B la octet; 8 refuzuri, fiecare `N-am scris nimic.` |
| QEMU `aduna-pachet` (nou, 14 comenzi): perechea bună, aceeași ieșire a doua oară, fără `--forma` (16 × 768 implicit), dosarul nou fără start / cu un fișier nelistat / cu un octet schimbat în rețetă / cu NaN în start, dosarul vechi stricat, ieșirea plină / în dosarul vechi / dosarul nopții, nume care nu sunt pe stick, argumente lipsă, apoi `verifica-pachet` pe ce a ieșit | **trece** (23 de verificări); `after-aduna-pachet.sh`: `/iesire` = `tests/aduna-pachet/SUME.txt` (6 fișiere, la octet), niciun refuz n-a scris ceva, dosarele de intrare neatinse, `fsck.fat` curat |
| rândurile din QEMU față de Linux (`proba/compara.py`) | **9 / 9 cazuri, 121 de rânduri identice** (`bun` / `ATENTIE` / `REFUZ` / planul; fără diacritice, căile înlocuite) |
| numărul de motive al fiecărui refuz | același ca pe Linux (2, 2, 1, 1, 1, 2, 1, 1) |
| QEMU `verifica-pachet` cu pachetele refăcute și `--vocabular 64` | **trece** (23 de verificări; `bun` cu `--minute 304 --forma 12x768`: 3 motive, ca `verifica_noapte`) |
| fără a zecea, `verifica-pachet` vechi + crate-ul nou | pică (prezis): pachetul de probă vechi avea amestecul cu spații |
| timpul copiei în QEMU (62 KB) | 125 ms; pe ~500 MB: nemăsurat aici |

## Ce mai trebuie probat
1. Sesiunea OS: `tools/test.sh aduna-pachet verifica-pachet antrenare-pachet-refa antrenare-pachet` (sau tot `aplica-toate.sh`).
2. **Pe dosarele adevărate ale nopții B**, pe workstation, înainte de noapte: `antrenare aduna-pachet S230_A2_v1_t304 <cele 3 ale lui
   Kronos> <nume nou> --minute 304 --forma 16x768 --start <sha S232> --ferestre a9e175fd` (comanda `PREDARE → cyber-universe` din
   `stare/e25-pachete.md`), apoi `antrenare copiaza-pachet <nume nou>`. Timpul pe ~500 MB: necunoscut aici.
3. Scenariul nu e în `tests/durate-ci.txt`.

## Pentru `e25-revizie-os` (al doilea cititor)
De citit: `antrenare_aduna_pachet.rs`: că `mixed` prinde ieșirea în / în jurul intrărilor și dosarul nopții; că nimic nu se scrie
înaintea celor două judecăți; că `copy` nu scrie niciodată peste un fișier; că `SHA256SUMS` e ultimul; că a doua judecată compară
exact fișierele alese. În `antrenare_verifica_pachet.rs`: că `option` dă aceleași valori ca `asteptari` al `noapte_comun`
(implicitul vocabularului, `0` = nu se cere, sumele de cel puțin 8 cifre hex). Proba independentă: `proba/fa_perechi/` face dosarele;
`aduna_pachet` al `e25-pachete` pe aceleași dosare trebuie să dea același pachet (sumele din `tests/aduna-pachet/SUME.txt`).

## Adusă la zi, 24 dec, seara (baza `b04649d1`)
- **AP-1 (`e25-revizie-os`):** când ieșirea are un `.incomplet`, refuzul spune „dintr-o copie taiata de dinainte: alege alt dosar”. Caz nou în scenariu (`/disk/aduna/taiat`).
- **VP-1:** `antrenare verifica-pachet /` înseamnă rădăcina, nu un nume gol (schimbarea stă aici, fiindcă legarea aceasta a mutat citirea dosarului în `folder_arg`). Fără caz în scenariu.
