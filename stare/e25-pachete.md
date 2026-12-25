GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-25 19:50 (ora României) · a douăzeci și șasea sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18, notele 09:47, 10:06, 11:55, 13:03 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`,
  `verifica_noapte`, `aduna_pachet`, Parquet/zstd, cititoarele bibliotecii, `anonimizeaza`, `--plin` v4, `fraze_noi`, formulele,
  `proba_w2`, `w2_plin`, `PENTRU-KRONOS-PLIN.md`, `--cod pastrat` (`COD.md`).
- **Nota 17:17 — `plin v5`** (`SEMNE.md` §6, `src/plin_piese.rs`, date `src/plin_date.rs` din `proba/plin_date.py`):
  casetele de succesiune și tabelele deschise de șabloane puse la loc și desfăcute („Predecesor: X | Funcția, anii | Succesor: Y”),
  `{{flagicon}}` singur în celulă → țara (fără dublare), `{{Drapel}}` → numele, `|-` / `|}` singure scoase.
  MĂSURAT pe arhivă: 7.710 articole schimbate (1,40 %), marcaj rămas în text 151.097 → 90 de rânduri, `[…]` +0,006 %,
  15.279 de piese în 4.058 articole, 803 articole refuzate (rămân ca v4), 17.210 steaguri → țară; `desface --plin` → `8fb5e950…`.
  Din lista M-61 (152 de titluri) v5 mai schimbă 5 (v4 schimbase 112); restul e scris așa în sursă sau ține de șabloane-rând.
- `RULARE-TUF.md` §M: comanda v4 → v5 cu `fraze_noi` (doar frazele schimbate); v4 rămâne la commitul `18951c02b`.
- `PENTRU-KRONOS-PLIN.md` §6: pe workstation doar `cargo` (Rust stabil, probat 1.100.1), fără rețea, din clona hub-ului
  (crate-ul singur nu se construiește: cere și `e25-memoria/numarari`); construire ~40 s, `desface --plin` ~4 min, `w2_plin` ~10 min.
- `cargo test --release --offline`: **246 verzi** + 4 doar la cerere (`tests/plin.rs`: 41, dintre ele 10 noi `v5_*`).

PREDARE → laborator-tuf: `RULARE-TUF.md` §M — `desface --plin` (v5) + `fraze_noi --nou articole_plin_v5.jsonl --vechi <felii v4>`; verificare `cargo test --release --offline --test plin` (41) și suma `8fb5e950…` pe arhiva 20261201.
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 (v5 există; A′ și B cu aceeași versiune) și §6 (ce cere workstation-ul).

## Ce urmează (propunere)
- Șabloanele-rând (`ElementRAN` 25.789 de locuri, `Echipă de fotbal jucător` 20.007, `TwoLegResult`, handbal …): aceeași
  `expandeaza` le poate pune; ar închide cele 803 refuzuri și ~75.000 de rânduri de tabel pierdute azi. Doar dacă cere centrul.
- `COD.md` C1–C3: nu acum (nota 17:17).

## Blocaje
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
