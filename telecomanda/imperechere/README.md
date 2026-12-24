# imperechere — un telefon nou, lista aparatelor, când se dă controlul; partea OS-ului

**Oprită:** nu se leagă în OS până nu spune Adrian „da” la întrebările din `../IMPERECHERE.md` §6 (le duce centrul).
**Ce face:** tot ce scrie în `../IMPERECHERE.md` §1–§4 și `../PROTOCOL.md` §13, în afară de fereastră, tastatură și fișier.
**De ce depinde:** de `../legari` (curățarea numelor). `no_std + alloc`, fără `unsafe`. HMAC-SHA256, octeții întâmplători și ceasurile le dă OS-ul.

| Fișierul | Ce |
|---|---|
| `src/code.rs` | `Code` (cele 12 semne) și `Key`; niciuna nu se poate tipări cu `{:?}` |
| `src/qr.rs` | `Qr`: `side()`, `dark(x, y)`; în jur trebuie 4 pătrățele albe (`QUIET`) |
| `src/pairing.rs` | `Pairing`: o împerechere, de la cod la Enter; `window()` dă textul ferestrei |
| `src/devices.rs` | `Devices`: lista (cel mult 8) și fișierul ei; `list()` = textul lui `telecomanda aparate` |
| `src/control.rs` | `may()`: se dă controlul acum? `Keeper`: când se încheie singur |

**Cum se folosește în OS** (exemplu întreg: `../simulator/src/perechi.rs` și sesiunea din `main.rs`):
1. La pornire: `Devices::read(fișierul)`. Dacă a lăsat rânduri pe dinafară, copia veche se păstrează înainte de prima scriere.
2. `telecomanda adauga` (**doar tastatura adevărată**): `Pairing::new(octeți întâmplători, hmac, acum)`; pe monitor `window()` și `square(adresa)`; la fiecare trecere `tick()`. Cel mult una deodată. Ține ~40 000 de blocuri SHA-256: nu în întrerupere.
3. La salut, după `AUTH`: cheia din fișier, `Devices::all()`, `Pairing::key()`; fiecare intră ca `key.hex()`. Nimeni: `GRESIT` și `missed()`.
4. Cu cheia de împerechere: `opened(…)` cu cheile celor două sensuri (`c2s`, `s2c`), `TXT IMPERECHERE`, apoi fiecare rând prin `row()`; nimic altceva.
5. Enter / C / Esc: `answer()`. Dacă dă un număr: `whole()` într-un fișier nou, apoi pus în locul celui vechi, apoi `saved(a mers?)`; textul primit se trimite. La capătul sesiunii: `left_by_phone()`.
6. Cu cheia unui aparat: `used()`; numele lui în `legari/`.
7. `control`: `may(cine, ce face OS-ul)`. Cât cineva are controlul: `Keeper::step()` o dată pe secundă, iar lista și coada nu pornesc nimic.

**Cum se verifică:** `cargo test --release` (9 probe: un milion de întâmplări în orice ordine, un milion de rânduri stricate, fișierul tăiat la fiecare octet, toate stările regulii); fără sistem: `cargo build --release --target x86_64-unknown-none`; cu pagina: `../simulator/proba_imperechere.py` și `proba_patrat.py`.
