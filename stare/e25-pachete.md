GATA
# Stare: e25-pachete (pachetul de antrenare Kronos și lanțul din fața lui, fără Python și fără Windows)
**Actualizat:** 2026-12-24 08:26 (ora României) · a noua sesiune (nota centrului 24 dec 07:30, runda nouă). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–8: pachetul (FORMAT.md §1–§14), lanțul W2 (§15–§21), `rex` (§22), C2 (§23–§24), C3 fără examene (§25).
- **Runda a noua (azi):**
  - (1) `antrenare_info.json` al lui C3 (`formulari::antrenare_info` + verificarea finală pe fișierul scris; FORMAT.md §26):
    cele 3 fișiere identice la octet din prima cu unealta Kronos neschimbată; verificarea finală dă aceleași 11 numărători
    pe un fișier cu scurgeri. C1 (examenele vechi + setul „ascuns”, Î11) și C4 (cod care nu e în Git, Î10) nu se pot porta.
  - (2) **`WIKI-NOU.md`**: verigile de la arhiva de pe TUF (`rowiki-20261201`, 796.568.860 o., SHA-1 public `da1369ff…`) la
    bucata gata de amestec; ce acoperă crate-ul; ce lipsește (bz2, cititorul XML, **desfacerea wikitext-ului**, Î17);
    `pachet_kronos::wiki_nou` + programul `cargo run --release --bin wiki_nou` (articole desfăcute → antrenare / validare /
    manifest cu numărători, simboluri, sume). Proba: 153 de articole din arhiva de azi (CC BY-SA 4.0) + 8 cazuri scrise de noi,
    manifest identic la octet cu regula scrisă în Python peste funcțiile Kronos neschimbate. Estimare aspră: ~73 k articole noi.
  - (3) `FERESTRE-NOI.md`: a doua noapte pe ferestre noi = altă `--samanta` la `pachet_os` (azi 1163) și la amestecul S219
    (azi 2219); verificarea (`tests/ferestre_noi.rs`): 0 ferestre la același indice; acoperirea comună a două nopți ~44 %.
- `cargo test`: 74 verzi + 1 doar la cerere. `PREDICTIE.md` scrisă înainte de fiecare probă (2 stricări din 8 nu pică: notate).

PREDARE → kronos: `WIKI-NOU.md` (regula bucății noi, §3; întrebările Î17–Î20) și programul `wiki_nou` (verificare: `cd echipa-25/e25-pachete/pachet_kronos && cargo test --release --test wiki_nou`); `FERESTRE-NOI.md` (hotărârea semințelor); de confirmat FORMAT.md §26–§27.
PREDARE → cyber-universe: `wiki_nou` merge fără Python (biblioteca `no_std + alloc`); lipsesc în OS dezarhivarea bz2, cititorul XML și desfacerea wikitext-ului (WIKI-NOU.md §2).
(Predările vechi rămân: lanțul W2 + pachetul și C2 + C3, vezi `README.md`; proba bucăților interzise și a lui C3 cu examenele adevărate sunt ale lui Kronos.)

## Ce urmează
- După răspunsul la Î17: veriga 4 (desfacerea wikitext-ului) scrisă de noi, dacă Kronos o vrea în Rust; apoi bz2 + XML.
- Neportat și notat: C1, C4, tipul „personaj”, `construieste_examen`.

## Blocaje
- Aștept centrul: Î3, Î4, Î6, Î8 (pachetul), Î9–Î14 (lanțul; Î11 la Adrian), Î17–Î20 (Wikipedia nouă) — detaliile în LANT-DATE.md §5 și WIKI-NOU.md §6.
