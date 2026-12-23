GATA
# e25-note — starea (2026-12-23 18:28, Europe/Bucharest)

**Pasul:** pașii 1–4 (sesiunea 1) și pașii 5–7 din nota centrului de la 17:31 (sesiunea 2) sunt făcuți.

## Ce e predat și unde (`echipa-25/e25-note/`)
- `note_ec1/` — crate Rust no_std + alloc, fără dependențe (se construiește și pentru `x86_64-unknown-none`). Nou: N3
  (`n3.rs`), N5 / R1 (`n5.rs`, cu lista de cuvinte și excepțiile), raportul JSON și fișierul celor 20 (`raport.rs`),
  scrierea ca Python (`pyfmt.rs`: `repr`, `round`, `json.dumps`), generatorul lui Python (`aleator.rs`: MT19937 + `sample`).
- `vectori/fa_raport.py` + `vectori/raport.json` — rulează `examen_ec1.noteaza` adevărat (doar modelul, rețeaua și ceasul
  înlocuite) pe 5 dosare de probă: 200 de perechi N3, 600 R1, 400 N2 + N4. `cargo test`: raportul și cele 20 **identice la
  octet** la toate 5, din prima; alegerea celor 20 dă aceiași identificatori ca fișierul real `20_raspunsuri_S218_kc1.md`.
  Proba de mutație prinde greșelile (una scăpa: am întărit vectorii, nu crate-ul). Vectorii se refac identic la octet.
- `REGULI-NOTARE.md` §10–§14 (N3, N5, fișierele de rezultat), `CINCI-NOTE.md` (pasul 7), `LEGARE.md`, `PREDICTIE.md`,
  `PROVENIENTA.md` la zi. Totul e SIMULARE pe procesor / citire de cod; nimic pe placă.

PREDARE → cyber-universe: `note_ec1/` (N1–N5, `raport_json`, `tabel_20`, `alege_20`, `cale_douazeci`) + `LEGARE.md`
„Adăugat la pașii 5–6”; se verifică cu `cargo test` în `note_ec1/` (15 teste, toate verzi).
PREDARE → kronos: `REGULI-NOTARE.md` §10–§13 de confirmat (citit din `bed0c4e`) și `CINCI-NOTE.md` (diferențele Windows ↔ OS
la cele cinci note); se verifică rulând `vectori/fa_raport.py <clona Kronos> <iesire>` cu Python 3.12.10 (aceeași ieșire
ca `vectori/raport.json`) și `cargo test`.

## Ce urmează
- Nimic de la mine; aștept centrul.

## Blocaje
- Aștept centrul: N5 (R1) citește lista de cuvinte și excepțiile (`date/conversatie/cuvinte_ro.txt`,
  `exceptii_ortografie.txt`), care nu sunt în `MANIFEST.json`-ul EC-1 (detalii: `REGULI-NOTARE.md` §13). N5 nu are prag la
  K-C1, deci nu schimbă verdictul; pentru OS fișierele trebuie aduse cu sumele lor.
- Aștept centrul: la cele cinci note, OS-ul nu compară sumele celor 3 validări cu sumele fixe din `examen_romana` și nu
  are martorul europarl (`CINCI-NOTE.md` §5–§6); nimic reparat.
