GATA
# Stare: e25-pachete (unealta care face pachetul de antrenare Kronos, fără Python și fără Windows)
**Actualizat:** 2026-12-23 19:26 (ora României) · a treia sesiune: runda a treia (pașii 9–11, după nota centrului de la 18:39). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`)
- `LANT-DATE.md` (pasul 9) — inventarul lanțului din fața pachetului, de la sursa brută la șirul de simboluri: 9 verigi W2 (descărcare, curățare, TinyStories, numere, amestec, tokenizer, codificare, bucăți, hartă) și 4 de conversație, cu intrări, ieșiri, reguli, rândurile din cod, ce e determinist; întrebările Î9–Î12.
- `pachet_kronos/` (pasul 10) — veriga 2 portată: `curatare` (curățarea lui `unelte/curata_date_ws.py` pentru Wikipedia, Wikisource, FineWeb-2, fabule, cod instruct), cu `text_py` (NFC, `lower()` ca Python, scrise de noi), `unicode_nfc` (date din Python 3.12) și `blake2b` (RFC 7693). Tot `no_std`, fără dependențe.
- Proba de aur: unealta Kronos neschimbată pe 155 de texte (28 ale noastre + 127 de articole Wikipedia, CC BY-SA) și 8 rânduri de cod → `antrenare.txt`, `validare.txt`, `info.json` **identice la octet** (`tests/curatare.rs`, `FORMAT.md` §15). NFC / `lower()` identice cu Python pe tot Unicode-ul; BLAKE2b pe cei 256 de vectori publici.
- `PREDICTIE.md` (pasul 11) scrisă înainte de probă; rezultatul dedesubt. `cargo test`: 40 de teste verzi.

PREDARE → cyber-universe: `curatare::Curatare` / `curatare::curata` în crate (textele brute date pe rând → `antrenare.txt`, `validare.txt`, `info.json`); verificare: `cd echipa-25/e25-pachete/pachet_kronos && cargo test --test curatare`. Lipsește în OS doar cititorul de parquet (LANT-DATE.md §3).
PREDARE → kronos: `LANT-DATE.md` de confirmat (mai ales §1 rândul 3 și §2 C4) și răspunsurile la Î9–Î12; plus cele vechi Î3, Î4, Î6, Î8.

## Ce urmează (dacă centrul cere)
- Verigile deterministe următoare: perechile OPUS și The Stack (curățarea), numerele (`numere_ws`, sămânța 0), amestecul (`scrie_amestecul`); apoi conversația C1–C3.
- După răspunsurile lui Kronos: Î3, Î4, Î6, Î8 (pachetul), Î9 (`\r\n`), Î10 (`pas.py` S217).

## Blocaje
- Aștept centrul: Î3, Î4, Î6, Î8 (de la runda a doua, trimise la Kronos).
- Aștept centrul: Î9 (aceleași SHA-256 ale textelor ca pe Windows sau doar aceleași simboluri?), Î10 (`lucru/cascada/S217_proba/pas.py` nu e în Git), Î11 (`conversatie_simpla.json` scris de un asistent AI), Î12 (manifestul surselor brute nu e public) — detaliile în LANT-DATE.md §5.
