# Predicția pentru `aduna-pachet` (scrisă înainte de orice compilare sau probă, 24 dec 2026, 17:25)

**Ce fac:** comanda OS-ului `antrenare aduna-pachet <vechi> <nou> <iesire> [--minute M] [--forma LxE] [--start SHA]
[--ferestre SHA] [--pasi N] [--vocabular V]` = `aduna_pachet` al `e25-pachete` (FORMAT.md §37), cu judecata din
`pachet_kronos::aduna::planifica` + `noapte::verifica`, neschimbate. Ca să existe `aduna`, crate-ul `pachet_kronos` trece la
commit-ul hub-ului `3a3d9249d` (runda 14 a `e25-pachete`); de aceea `verifica-pachet` se aduce și el la zi (aceleași opțiuni noi
ca `verifica_noapte`, rândurile `ATENTIE`, vocabularul plăcii 16.384 implicit, ca pe Linux).

**Fișiere atinse (predicție):** 4 — `kernel/src/shell/antrenare_aduna_pachet.rs` (nou), `antrenare_verifica_pachet.rs`
(ajutoarele făcute comune + opțiunile noi), `shell/mod.rs` (rândul + folosirea), `tests/scenarios.txt` (scenariul nou
`aduna-pachet`; la `verifica-pachet` doar `--vocabular 64` acolo unde pachetele de probă au vocabularul 64). Plus datele de
probă `tests/disk/aduna-pachet/` (un dosar vechi + câteva dosare „noi”, mici).

**Ce cred că iese:**
- `cargo check`: 1–3 runde de erori mici la primul build (nume din `noapte` / `aduna`, împrumuturi), apoi 0 erori și aceleași
  avertismente ca baza (44 / 116 / 108) — 80 %.
- Crate-ul nou se construiește pentru `x86_64-unknown-none` fără schimbare (e `no_std + alloc`) — 85 %.
- Scenariul vechi `verifica-pachet` pică o dată cu crate-ul nou fără `--vocabular 64` (vocabularul plăcii implicit) — 70 %;
  cu `--vocabular 64` trece cu aceleași rânduri ca `verifica_noapte` de azi pe Linux — 75 %. Poate apărea un `ATENTIE` nou
  (forma ≠ 12 × 768 la pachetele de probă 2 × 16) — 60 %.
- `antrenare-pachet-refa` și `desface-parquet` trec și cu crate-ul nou (parquet.rs s-a schimbat, dar API-ul folosit nu) — 80 %.
- `aduna-pachet` în QEMU: o pereche bună dă un dosar identic la octet cu cel scris de `aduna_pachet` pe Linux din aceleași
  intrări, iar fiecare stricătură probată refuză **fără să scrie nimic**, cu aceleași rânduri `bun` / `REFUZ` ca pe Linux
  (fără diacritice) — 70 % din prima, 90 % după o reparație.
- Diferențe față de Linux, făcute dinadins: ieșirea nu poate fi `/disk/antrenare/pachet` (dosarul nopții: acolo pune doar
  `copiaza-pachet`); `SHA256SUMS` se scrie **ultimul** (o copie tăiată nu arată niciodată ca un pachet).
