# Legarea lui `desface_examene` la OS (pentru sesiunea cyber-universe)

*e25-note, 23 dec 2026, runda a patra (nota centrului de la 19:50). SIMULARE pe procesor / citire de cod: nimic pe placă.*

## Ce face
`desface_examene/` = cele patru programe `examene/<examen>/program/construieste.py` (raționament, planificare, context, cod),
scrise de noi în Rust: din dosarul `EXAMEN/` al unui examen fac fișierele desfăcute pe care le notează `note_examene`
(`itemi_rat.jsonl`, `itemi_plan.jsonl`, `itemi_c1.jsonl` + `itemi_c2.jsonl`, `itemi_cod.jsonl` + `generare_cod.jsonl`),
**identice la octet** cu cele scrise de Python, cu aceleași refuzuri (`REFUZ: …`, același text) și același text pe ecran.
`no_std + alloc`, fără dependențe (doar `core` + `alloc`; programul `src/bin/desface.rs` folosește `std`, doar pentru disc).

## Cum se cheamă
- Biblioteca: `rationament::principal(disc, fara_verificare, scrie)`, `planificare::principal(…)`,
  `context::principal(disc, randuri_parquet, scrie)`, `cod::principal(disc, verifica, scrie)`.
  `disc: &dyn Disc` dă fișierele lui `EXAMEN/` după nume (`None` = lipsește); `scrie(nume, bucata)` primește octeții
  fișierelor desfăcute pe bucăți (C1 are 113 MB: nu se țin în memorie). Întoarce `Rezultat { ecran, fisiere, iesire }`:
  ce ar scrie Python pe ecran, (nume, sha256, rânduri, octeți) pentru fiecare fișier, și `Ok(cod)` sau eroarea.
- Programul: `cargo run --release --bin desface -- <examen> <dosarul EXAMEN> <dosarul de ieșire> [--fara-verificare]
  [--texte <fișier jsonl id/text>]`. Scrie fișierele și ce scrie Python pe ecran; codul de ieșire 0 / 3 (context) / 1 (refuz).
- Verificarea: în `desface_examene/`, `cargo test --release` (≈ 3 s). `tests/aur.rs` = proba de aur pe fișierele adevărate
  din hub (citește `../../../examene/`, sau dosarul din `DESFACE_EXAMENE`); `tests/vectori.rs` = vectorii.

## Ce NU e în crate (și de ce)
1. **Rularea testelor autorilor la cod** (`verifica_teste`: soluția omului trece, fiecare mutant pică) — e rulare de Python,
   nu desfacere. `cod::principal(…, verifica = true)` face restul: sumele fișierelor la început, sumele celor două fișiere
   desfăcute la sfârșit, „ok”; fără rândul „teste: …”. Cu `verifica = false` e exact `construieste.py --fara-teste`.
2. **Citirea fișierului parquet FineWeb-2** la C2/C3 (`alege_fineweb.citeste_parquet` + suma lui `SHA256_PARQUET`). Crate-ul
   primește rândurile (id, text) deja scoase din parquet; normalizarea textelor și suma fiecărui document le verifică el,
   cu același refuz. Cine citește parquet-ul trebuie să verifice suma fișierului. Partea C2/C3 e probată doar pe vectori
   (texte de probă), nu pe documentele adevărate: parquet-ul nu e în hub (`itemi_c2.jsonl` din MANIFEST are suma
   `bb827e1b…`; cine are parquet-ul poate face proba cu `desface context … --texte`).
3. Numerele cu virgulă nu apar în rândurile desfăcute; dacă un câmp trecut mai departe (`grup`, `examen`, `document`) ar fi
   un număr cu virgulă, crate-ul se oprește („nesuportat”) în loc să ghicească forma `repr(float)`.

## Diferențe de regulă găsite (doar de știut, nu greșeli)
- `context/construieste.py` nu verifică sumele fișierelor din `EXAMEN/` la intrare (celelalte trei da), doar sumele
  fișierelor desfăcute la ieșire (codul 3 dacă diferă). Crate-ul face la fel.
- `cod/construieste.py`: cu `--fara-teste` nu se verifică nicio sumă (nici la intrare, nici la ieșire).
