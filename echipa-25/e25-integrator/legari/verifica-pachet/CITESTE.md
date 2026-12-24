# Legarea `verifica_noapte` în OS: comanda `antrenare verifica-pachet` — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** Baza: `main` la **`4022d32b`**, **după** legarea `../pachet/` (ea aduce crate-ul `pachet_kronos` în nucleu).
Din rădăcina depozitului OS:
```
sh <hub>/echipa-25/e25-integrator/legari/pachet/aduce.sh <hub> .      # crate-ul, din commit-ul scris în pachet/SUMA.txt
git apply <hub>/echipa-25/e25-integrator/legari/pachet/legare.diff
git apply <hub>/echipa-25/e25-integrator/legari/verifica-pachet/legare.diff
```
- **`pachet/SUMA.txt` e adus la zi (24 dec, 14:05):** commit-ul hub-ului **`52e381e5f`** (suma `ff2a2d8e…`), ultimul al crate-ului (`e25-pachete` e GATA); el are
  `pachet_kronos::noapte`. Cu el, `antrenare-pachet-refa` și `antrenare-pachet` (ce era) rulate din nou în QEMU: trec.

**De la 24 dec 17:40:** legarea `../aduna-pachet/` (a zecea) aduce comanda la zi cu crate-ul nou (`--start`, `--ferestre`, `--pasi`,
`--vocabular`, rândurile `ATENTIE`, vocabularul plăcii implicit) și reface pachetele de probă; vezi `../aduna-pachet/CITESTE.md`.

## Comanda
`antrenare verifica-pachet [nume | dosar] [--minute M] [--forma LxE]` — doar citire, pe procesor:
- fără argument: `/disk/antrenare/pachet` (pachetul pe care îl citește noaptea, unde îl pune `copiaza-pachet`);
- un nume: `/usb/antrenare/pachete/<nume>` (ca `copiaza-pachet <nume>`, cu `/usb2` când OS-ul a pornit de pe discul propriu);
- o cale `/…`: orice dosar. `--minute 304 --forma 12x768` (sau `16x768`) = ce așteaptă noaptea; rețeta trebuie să le aibă.

Judecata e toată în `pachet_kronos::noapte::verifica` (FORMAT.md §34 al `e25-pachete`), neschimbată: (1) `SHA256SUMS` acoperă **toate**
fișierele dosarului și nimic în plus, fiecare sumă = cea socotită, fără subdosare; (2) `index.json` ↔ `ferestre.bin` (nicio fereastră în afara
șirului); (3) `reteta.json` (comanda pe care o citește OS-ul = cea din `argumente`, fazele, antetul KFE1, `pe_grupe`, sumele); (4) startul (KGR1
`kronos_gpt` F32, cheile OS-ului, forma = rețeta, mărimea = antet + 4 × parametri, 0 NaN). Fișierul nou din nucleu doar **citește**: sumele SHA-256
pe bucăți de 1 MiB (startul de ~392 MB nu stă niciodată întreg în memorie), numerele nefinite ale startului din mers, antetul startului în bucăți
care cresc până se citește (cel mult 64 MiB, ca programul de pe Linux). Pe ecran: un rând `bun` pe verificare, un rând `REFUZ` pe problemă, apoi
`BUN: pachetul se poate folosi pentru noapte` sau `REFUZAT: <n> motive`. Textele bibliotecii sunt scrise fără diacritice (fontul consolei), altfel neschimbate.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `kernel/src/shell/antrenare_verifica_pachet.rs` (nou) | comanda: citește dosarul, socotește sumele, cheamă `noapte::verifica` |
| `kernel/src/shell/mod.rs` | `pub mod`, rândul din `antrenare`, rândul din `folosire` |
| proba | scenariul `verifica-pachet` (`test-shell`), `tests/disk/verifica-pachet/` (un pachet bun 2 × 16 și trei stricate, plus același bun în `antrenare/pachet`; 230 KB) |

**Nu schimbă:** `antrenare pachet`, `copiaza-pachet`, antrenarea, placa, accesul, lista albă a modului automat (`antrenare verifica-pachet` e o comandă a
consolei, ca `antrenare pachet`; dacă o vreți într-un `teste.txt` înaintea nopții, hotărâți voi / centrul ce intră pe listă).

## Ce am verificat aici (SIMULARE pe procesor, în cloud; nimic pe placă, nimic cu un pachet adevărat)
| Proba | Rezultat |
|---|---|
| `aduce.sh` (crate-ul nou) + `pachet/legare.diff` + `git apply --check` pe `4022d32b`; apoi toate opt legările una după alta, din copie curată | da |
| crate-ul nou pentru `x86_64-unknown-none` | se construiește fără nicio schimbare |
| `cargo check --release` al nucleului (fără trăsături / `qemu-test` / `qemu-test,test-gpu-sim`), singur și cu toate opt legările | 0 erori; avertismente 44 / 116 / 108, ca baza |
| QEMU `verifica-pachet` (nou): pachetul bun, trei stricate, așteptările nopții, fără argument, un nume care nu e pe stick, `--forma` greșită | trece (20 de verificări) |
| aceleași dosare cu `verifica_noapte` pe Linux (programul `e25-pachete`, neschimbat) | **39 / 39 de rânduri `bun` / `REFUZ` identice** cu cele din QEMU (citite fără diacritice) |
| stricăturile: un octet în `ferestre.bin` (sumele lăsate) / o fereastră ieșită din șir (sumele refăcute) / un NaN în start (sumele refăcute) | 4 / 1 / 1 motive, aceleași ca pe Linux; `--minute 304 --forma 12x768` pe cel bun: 2 motive |
| QEMU `antrenare-pachet-refa`, `antrenare-pachet` (ce era), cu crate-ul nou | trec |
| un start de **mărimea adevărată** (12 × 768, vocabular 16.384: 97.651.200 de numere, 390.614.016 octeți; făcut aici, doar aici, pe un disc de 700 MB) | `BUN`, rândurile = Linux (5 / 5); **14,9 s** pentru tot dosarul în QEMU fără accelerare; memoria: nemăsurată, din cod ~2 MiB + fișierele mici |
| toate opt legările împreună, din copie curată, QEMU `verifica-pachet`, `note-r4`, `antrenare-pachet-refa`, `desface` | 4 / 4 trec |
## Ce mai trebuie probat
1. Sesiunea OS: `tools/test.sh verifica-pachet antrenare-pachet-refa antrenare-pachet`.
2. **Pe pachetul adevărat al nopții brațului B** (25 → 26 dec), înainte de noapte, pe workstation: `antrenare verifica-pachet <nume> --minute 304 --forma 16x768`
   (sau `12x768`, cum cere noaptea). Timpul pe 392–506 MB pe procesorul workstation-ului: necunoscut aici (mai jos, cel din QEMU fără accelerare).
3. Scenariul nu e în `tests/durate-ci.txt` (aici: ~1 minut de QEMU).

## Pentru `e25-revizie-os` (al doilea cititor)
De citit: `antrenare_verifica_pachet.rs` (~230 de rânduri): că numele / calea / implicitul duc unde scrie mai sus; că un fișier scurt la citire oprește
(nu dă o sumă greșită); că antetul startului se citește la fel ca `verifica_noapte` (aceeași limită de 64 MiB); că nimic nu se scrie.
Proba independentă: `proba/fa_pachete/` face pachetele; `verifica_noapte` al `e25-pachete` pe aceleași dosare trebuie să dea aceleași rânduri.
