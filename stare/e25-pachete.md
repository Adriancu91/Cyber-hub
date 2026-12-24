GATA
# Stare: e25-pachete (pachetul de antrenare Kronos și lanțul din fața lui, fără Python și fără Windows)
**Actualizat:** 2026-12-24 10:27 (ora României) · a zecea sesiune (nota centrului 24 dec 08:53, runda a zecea). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–9: pachetul (FORMAT.md §1–§14), lanțul W2 (§15–§21), `rex` (§22), C2 (§23–§24), C3 (§25–§26), `WIKI-NOU.md` + `wiki_nou` (§27), `FERESTRE-NOI.md`.
- **Runda a zecea (azi), toate trei, scrise de noi, `no_std + alloc`, fără dependențe:**
  - (1) **desfacerea wikitext-ului** (`pachet_kronos::wikitext`, regulile în **`WIKITEXT.md`**): 36 de cazuri scrise de mână trec;
    pe cele 153 de articole ale probei niciun rest de semne; **stilul față de W2: 83,8 % din rândurile W2 regăsite întocmai,
    89,0 % aproape, lungimea 1,055** (91 de articole comune; o parte din diferență e text schimbat din 2023, nu stil).
  - (2) **bz2** (`pachet_kronos::bz2`, bloc cu bloc, CRC verificat): identic la octet cu `bzcat` pe 14 vectori + 3 fluxuri
    Wikipedia; stricăturile refuzate. **Cititorul XML** (`pachet_kronos::xml_wiki`): aceleași 271 de pagini ca ElementTree.
  - (3) **capătul**: `cargo run --release --bin wiki_nou -- --arhiva <x.xml.bz2> …` (arhivă → bucată + manifest, suma
    arhivei verificată) și `--bin desface` (arhivă → `articole.jsonl`); manifestul identic la octet cu drumul în doi pași.
- `cargo test`: 84 verzi + 2 doar la cerere. `PREDICTIE.md` scrisă înainte de probe (rezultatele dedesubt, cu așteptările mele greșite notate).

PREDARE → kronos: `WIKITEXT.md` (regulile desfacerii; de hotărât dacă forma e bună pentru antrenare) + `WIKI-NOU.md` §7 (comanda întreagă pe arhiva de pe TUF); verificare: `cd echipa-25/e25-pachete/pachet_kronos && cargo test --release --test wikitext --test capat`.
PREDARE → cyber-universe: `bz2`, `xml_wiki`, `wikitext` se pot lega în OS (bibliotecă fără `std`); verificare: `cargo test --release --test bz2 --test xml_wiki`.
(Predările vechi rămân: lanțul W2 + pachetul, C2 + C3, `wiki_nou`, vezi `README.md`.)

## Ce urmează
- Nimic deschis din rundele 1–10. Dacă centrul vrea: rularea pe arhiva întreagă se face pe TUF (aici n-o aduc: 760 MiB; socoteala: ~2 minute).
- Neportat și notat: C1, C4, tipul „personaj”, `construieste_examen`.

## Blocaje
- Aștept centrul: Î3, Î4, Î8, Î14, Î16 (la Kronos), confirmările lui Kronos la Î6 / Î9, Î18, Î20; Î11 la Adrian — detaliile în LANT-DATE.md §5 și WIKI-NOU.md §6.
