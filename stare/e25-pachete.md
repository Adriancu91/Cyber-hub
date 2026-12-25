GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-25 21:30 (ora României) · a douăzeci și șaptea sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18, notele 09:47, 10:06, 11:55, 13:03 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`,
  `verifica_noapte`, `aduna_pachet`, Parquet/zstd, cititoarele bibliotecii, `anonimizeaza`, `--plin` v4, `fraze_noi`, formulele,
  `proba_w2`, `w2_plin`, `PENTRU-KRONOS-PLIN.md`, `--cod pastrat` (`COD.md`).
- **Nota 17:17 — `plin v5`** (`SEMNE.md` §6, `src/plin_piese.rs`): casetele de succesiune / tabelele deschise de șabloane
  puse la loc, țara din `{{flagicon}}`, `|-` / `|}` scoase; arhiva: 7.710 articole schimbate, marcaj 151.097 → 90 de rânduri,
  803 refuzuri; `8fb5e950…`; `RULARE-TUF.md` §M (v4 → v5; v4 la `18951c02b`); `PENTRU-KRONOS-PLIN.md` §6 (workstation: doar `cargo`).
- **Nota 19:41 — `fraze_noi` v2** (`RAMASE.md` §9, `src/fraze.rs` `doar_valori`): fraza în care doar s-a pus o valoare
  (≤ 10 cuvinte) sau s-a schimbat albul → lista `<felie>.valori.tsv` (valoarea + 5 cuvinte, semnele pentru program), nu la
  citit. MĂSURAT pe intrări refăcute aici: în afara W2 **38,6 % → 18,6 %** (rămân aproape doar rânduri de tabel noi);
  felii W2 învățate 43,2 % → 35,1 % (reviziile 2023 → 2026). 104–107 % ale Laboratorului nu le refac: desfacerea de azi =
  `c76ae37` la octet; noul `procent_fraze_vechi_regasite_intocmai` din sumar arată dacă feliile lor au altă formă.
- `cargo test --release --offline`: **251 verzi** + 4 doar la cerere (`tests/fraze.rs`: 12, dintre ele 5 noi `v2_*`).

PREDARE → laborator-tuf: `RULARE-TUF.md` §M — `desface --plin` (v5) + `fraze_noi --nou articole_plin_v5.jsonl --vechi <felii v4>`; verificare `cargo test --release --offline --test plin` (41) și suma `8fb5e950…` pe arhiva 20261201.
PREDARE → laborator-tuf: `RULARE-TUF.md` §N — `fraze_noi` v2 pe aceleași felii ca la 19:02; verificare `cargo test --release --offline --test fraze` (12) și cifra nouă în sumar (`procent_de_citit_din_schimbate`, `procent_fraze_vechi_regasite_intocmai`).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 (v5 există; A′ și B cu aceeași versiune) și §6 (ce cere workstation-ul).

## Ce urmează (propunere)
- Cifra Laboratorului cu binarul nou; dacă rămâne mare și „fraze regăsite” e mic, a doua rulare din §N (textele vechi din desfacere).
- Șabloanele-rând (`ElementRAN` 25.789 de locuri, `Echipă de fotbal jucător` 20.007, `TwoLegResult`, handbal …): aceeași
  `expandeaza` le poate pune; ar închide cele 803 refuzuri și ~75.000 de rânduri de tabel pierdute azi. Doar dacă cere centrul.
- `COD.md` C1–C3: nu acum (nota 17:17).

## Blocaje
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
