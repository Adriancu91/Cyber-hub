GATA
# Stare: e25-pachete (unealta care face pachetul de antrenare Kronos, fără Python și fără Windows)
**Actualizat:** 2026-12-23 17:19 (ora României) · prima sesiune, pașii 1–5 făcuți. Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde
- `echipa-25/e25-pachete/FORMAT.md` — formatul pachetului din cod: dosarul, `ferestre.bin` câmp cu câmp, tragerea, generatorul exact, `reteta.json`, `SHA256SUMS`, tokenizerul (§10), întrebările (§7).
- `echipa-25/e25-pachete/pachet_kronos/` — crate Rust `no_std + alloc`, fără dependențe (se construiește și pentru `x86_64-unknown-none`): trage ferestrele ca `unelte/pachet_os.py`, scrie/citește `ferestre.bin` (KFE1 v1), `FORMAT.md`, `SHA256SUMS` (SHA-256 al nostru, vectorii NIST), tokenizerul W2 (text → simboluri și înapoi).
- `echipa-25/e25-pachete/proba/` — programele care au scos datele de aur din PyTorch 2.14.1+cpu, din unealta Kronos (neschimbată) și din Python 3.12.
- **Proba de aur:** 7 cazuri (uniform / cu amestec, date sub 2^28 și peste 2^32, rețetele 0 și 1, până la 93.600 de ferestre): `ferestre.bin`, `FORMAT.md`, `SHA256SUMS` **identice la octet** cu unealta. `FORMAT.md` cu rânduri Windows = suma pachetelor reale `4df1d0d9…`.
- **Tokenizerul:** 1.539 / 1.539 de texte identice cu `module/tokenizer_bpe.py`; clasele Unicode = Python 3.12 (SHA-256 peste tot Unicode-ul).
- `cargo test`: 26 de teste verzi.

## Ce am aflat
- Pachetele reale au rânduri `\r\n` (Python pe Windows); `randint` din PyTorch ia 64 de biți de la 2^28 (nu de la 2^32); `multinomial` cu lot 1 ia alt drum (refuzat în crate); `sum()` din Python adună compensat (contează la ponderi).

PREDARE → cyber-universe: crate-ul `echipa-25/e25-pachete/pachet_kronos` (`fisiere_pachet`, `ferestre`, `Ferestre::citeste`, `verifica_sume`, `tokenizer::Tokenizer`) de legat în OS lângă `antrenare copiaza-pachet`; verificare: `cargo test` acolo; în OS, aceleași sume ca pachetul Python pe aceiași parametri (FORMAT.md §8).
PREDARE → kronos: confirmarea formatului din `FORMAT.md` (§2–§5, §10) și proba pe un pachet real (Î3): cu `harta_surse_w2.json` + `rezultat.json` din S160_A_t38, crate-ul trebuie să dea `ferestre.bin` = `324c1e68…` (sămânța 1163).

## Ce urmează (dacă centrul cere)
- `reteta.json` scris de crate (Î4) și scrierea șirului de simboluri pe bucăți (`bucata_NNNNN.bin` + `index.json`, FORMAT.md §10 a).
- Unealta S219 (`pachet_os_amestec.py`, generatorul lui Python), Î7.

## Blocaje
- Aștept centrul: Î3 — harta W2 și `rezultat.json` ale rulărilor nu sunt publice, deci proba pe un pachet real n-am putut-o face aici (doar pe hărți mici inventate).
- Aștept centrul: Î4 (ce conține `reteta.json` la o rulare pregătită direct în OS) și Î6 (rânduri `\r\n` sau `\n` la pachetele noi).
