# Legarea crate-ului `note_examene` la OS (pentru sesiunea `cyber-universe`)

Scris de `e25-note`, 23 dec 2026 (runda a treia, pasul 10). Crate-ul e în `echipa-25/e25-note/note_examene/`
(no_std + alloc, fără dependențe; se construiește și pentru `x86_64-unknown-none`). Sesiunea OS îl copiază în depozitul ei
(de exemplu `user/note_examene/`, cu `PROVENIENTA.md` alături); nimeni din echipă nu scrie în depozitul OS.
Regulile, cu rândurile din programele Python: `REGULI-EXAMENE.md`. Totul de aici e SIMULARE pe procesor / citire de cod.

## Ce face crate-ul (gata, identic la octet pe vectori)
| examen | funcția | intrare | ieșire |
|---|---|---|---|
| RAT-1 | `rationament::nota_json(&itemi, &biti, &excluse, &antet)` | `itemi_rat.jsonl` | `nota.json` (sortat, cu `"_"`) |
| PLAN-1 | `planificare::nota_json(…)` | `itemi_plan.jsonl` | la fel |
| context | `context::nota_json(&itemi, &biti, &excluse)` | `itemi_c1.jsonl`, apoi `itemi_c2.jsonl` (dacă există) | `nota.json` (nesortat, fără antet) |
| COD-1 | `cod::nota_json(…)` | `itemi_cod.jsonl` | la fel ca RAT-1 (fără pass@1) |

- `Item` = câmpurile `id`, `grup`, `examen`, `conditie`, `corect` (lipsă → `false`), `start` (lipsă → `false`), `varianta`
  (lipsă → 0) și `octeti = raspuns.len()` (lungimea UTF-8 a câmpului `raspuns`). Itemii se dau **în ordinea din fișier**.
- `indexeaza(raspunsuri)` face dicționarul `biti` (id dublu → refuz, ca Python). `Raspuns` = `id`, `biti: f64`, `octeti: i64`.
- `excluse` = lista `"excluse"` din fișierul de scurgeri (sau goală); `Antet` = `MANIFEST.json["nume"]`,
  `["desfacute"][<fișier>]["sha256"]`, numele fișierului de biți (`excluse` îl pune crate-ul).
- `Err(Eroare::Refuz(m))`: `m` e exact mesajul programului („REFUZ: …”); `Err(Eroare::Python(n))`: Python s-ar opri cu
  excepția `n` (nu se întâmplă cu itemii adevărați; atunci nu se scrie nicio notă).

## Ce rămâne la OS
1. **Sumele SHA-256** înainte de notare: fișierul desfăcut = suma din `MANIFEST.json` → `desfacute` (refuz altfel); la context
   și toate fișierele din `EXAMEN/` (`fisiere`).
2. **Fișierele desfăcute** le face azi `construieste.py` (Python, din `EXAMEN/` din hub; la context C2/C3 cer și fișierul de
   test FineWeb-2 de 75 MB). Variantă fără Python în OS: le face o dată oricine (orice mașină), iar OS-ul le primește și le
   verifică la suma din manifest — suma le leagă, deci nu contează unde s-au făcut. (Construirea lor în Rust ar fi un pas nou;
   nu e în runda a treia.)
3. **Biții**: pentru fiecare rând, suma biților răspunsului după prompt (`−log₂ p` pe simbolurile răspunsului), cu
   `nati(fereastra, n)` din trăsătura `Model` a lui `note_ec1` (vezi `LEGARE.md`), și `octeti` = lungimea UTF-8 a
   răspunsului. Rândurile cu același `grup` și aceeași condiție au același prompt (se poate calcula o singură dată).
   **Neclar (la Blocaje):** cum se despart simbolurile promptului de ale răspunsului (codificate împreună sau separat) și
   cum se taie din stânga peste context nu scrie în programele examenelor, ci e treaba uneltei Kronos care dă biții; în
   depozitul Kronos (`5ae9247`) n-am găsit încă unealta asta pentru examenele noi. Până se fixează, OS-ul face la fel ca la N1.
4. O comandă, de exemplu `kronos --model … --note-examen <rationament|planificare|context|cod> <dosar>`, care scrie
   `nota.json` exact cum îl dă crate-ul (textul are deja „\n” la sfârșit).
5. Proba de potrivire pe un model mic: același `biti.jsonl` dat programului Python și crate-ului → `nota.json` identic
   (`cmp`); biții înșiși vor diferi puțin între Windows și OS (adunarea în `float32` la Windows, `LEGARE.md`).

## Cum se verifică
- `cargo test` în `note_examene/`: rădăcina pătrată (200.000 de valori față de `std`) și cele 4 × 132 de probe din
  `vectori/examen_<examen>.json` (toate identice).
- Vectorii se refac identic la octet: `python3.12 -I vectori/fa_vectori_examene.py <hub>/examene vectori/` (Python 3.12.10).
- Proba pe structura reală (local, nimic în hub): `construieste.py` al fiecărui examen în `<d>/itemi/<examen>/`, apoi
  `python3.12 -I vectori/fa_real.py <hub>/examene <d>/itemi <d>/real` și `NOTE_EXAMENE_REAL=<d>/real cargo test --release`.
