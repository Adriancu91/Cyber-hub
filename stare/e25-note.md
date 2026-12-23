GATA
# e25-note — starea (2026-12-23 19:28, Europe/Bucharest)

**Pasul:** pașii 1–7 (sesiunile 1–2) și runda a treia, pașii 8–10 din nota centrului de la 18:39 (sesiunea 3), făcuți.

## Ce e predat și unde (`echipa-25/e25-note/`)
- `note_examene/` — crate Rust nou, no_std + alloc, fără dependențe (se construiește și pentru `x86_64-unknown-none`):
  notarea RAT-1 (`rationament.rs`), PLAN-1 (`planificare.rs`), context lung (`context.rs`), COD-1 (`cod.rs`: doar
  `bpb_solutie` și alegerea, fără rularea testelor); rădăcina pătrată fără `std` (`radical.rs`), scrierea JSON ca Python.
- `vectori/fa_vectori_examene.py` + `vectori/examen_{rationament,planificare,context,cod}.json` — `main()` adevărat al fiecărui
  `noteaza.py` pe 4 × 132 de probe (note, refuzuri, excepții); `cargo test`: **identic la octet la toate**, din prima.
  Plus `vectori/fa_real.py`: aceeași probă pe structura reală a celor patru fișiere desfăcute, local (nimic din ele în hub): identic.
  Proba de mutație: 23 din 25 de greșeli prinse; cele 2 rămase sunt echivalente (`PREDICTIE.md`).
- `REGULI-EXAMENE.md` (pasul 8: regula fiecărei note, cu fișierul și rândul), `LEGARE-EXAMENE.md` (pasul 10),
  `PREDICTIE.md`, `PROVENIENTA.md` la zi. Rămân valabile `note_ec1/`, `REGULI-NOTARE.md`, `CINCI-NOTE.md`, `LEGARE.md`.
  Totul e SIMULARE pe procesor / citire de cod; nimic pe placă.

PREDARE → cyber-universe: `note_examene/` + `LEGARE-EXAMENE.md`; se verifică cu `cargo test` în `note_examene/` (5 teste
verzi; 4 teste pe structura reală sar dacă `NOTE_EXAMENE_REAL` nu e dat).
PREDARE → kronos: `REGULI-EXAMENE.md` de confirmat (citit din hub `320d710b6`, sumele celor 4 `noteaza.py` în fișier); se
verifică refăcând vectorii cu `python3.12 -I vectori/fa_vectori_examene.py <hub>/examene vectori/` (Python 3.12.10, aceeași ieșire).

## Ce urmează
- Nimic de la mine; aștept centrul. (Un pas posibil, dacă se cere: `construieste.py` în Rust, ca OS-ul să facă și fișierele desfăcute.)

## Blocaje
- Aștept centrul: regula exactă a biților la examenele noi (cum se despart simbolurile promptului de ale răspunsului, cum se taie
  din stânga peste context) nu e în programele examenelor, ci în unealta Kronos care dă biții; în Kronos `5ae9247` n-am găsit-o
  (`LEGARE-EXAMENE.md`, punctul 3). Notarea nu depinde de ea.
- Aștept centrul (de știut, nu o greșeală): la context, dacă `itemi_c2.jsonl` lipsește, C2/C3 ies goale fără refuz
  (`REGULI-EXAMENE.md` §9).
- Rămân de la runda a doua (duse de centru la Kronos / OS): N5 cu lista de cuvinte în afara manifestului; sumele celor
  3 validări și martorul europarl la cele cinci note.
