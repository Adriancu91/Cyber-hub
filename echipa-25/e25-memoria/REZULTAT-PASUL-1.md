# Pasul 1 — tabelul de numărări în Rust: rezultatul

`e25-memoria`, 24 dec 2026. Totul e **SIMULARE pe procesorul containerului** (2 nuclee, 7 GB RAM), nu pe placă. Cifrele vin din rulări; fișierele brute: `rezultate/pasul1/identic.json` și `rezultate/pasul1/masuri.jsonl`. Predicția scrisă înainte: `PREDICTIE-PASUL-1.md`.

## Ce e predat
- **Crate-ul** `numarari/` — `no_std + alloc`, fără nicio dependență. `construieste` (șir de u16 → fișier), `Tabel::deschide` / `deschide_verificat` (citire fără copiere, verificarea structurii și a SHA-256), `prob`, `distributie`, `lungime`, `amesteca`. SHA-256 scris de noi după FIPS 180-4.
- **Formatul**: `FORMAT.md` (antet, tablouri, formula, SHA-256 al conținutului).
- **Oracolul** Python: `oracol/numarari_ref.py` (dicționare, fără trucuri) și compararea `oracol/compara.py`.
- **Unealta de probă** (cu std, doar pentru măsurători): `numarari/examples/unealta.rs`.

Cum se verifică: în `numarari/`, `cargo test --release` (la pasul 1 erau 5 teste; din SIM-T sunt 9, cu v2: vectorii publici SHA-256, identitatea cu o numărare naivă pe toate simbolurile și trei α, λ = 0 exact, fișiere stricate refuzate, șiruri scurte). Identitatea cu oracolul: `python3 oracol/compara.py <dosar_date> <unealta>` după `oracol/aduce_vocab.py` (sau `e25-sim-a/cod/aduce.py`).

## Identic cu oracolul la ultimul bit — DA, pe trei texte
| Text (Wikipedia RO, vocabular 4.096) | Simboluri | Fișier Rust = fișier Python | p pe poziții (3 α × 60.000) | Distribuția întreagă (100 × 4.096) |
|---|---|---|---|---|
| A: antrenare 0 … 1 M | 1.000.000 | identic (SHA-256 conținut `1e651108…`) | 0 biți diferiți | 0 diferite |
| B: antrenare 1,5 M … 2,5 M | 1.000.000 | identic (`9db4d4a3…`) | 0 biți diferiți | 0 diferite |
| C: toată proba | 161.610 | identic (`7cac071f…`) | 0 biți diferiți | 0 diferite |

Cererile sunt pe alt text decât cel numărat (de exemplu tabelul A întrebat pe probă). Cu λ = 0, amestecul dă exact prezicerea modelului (verificat în ambele).

## Măsurătorile (MĂSURATE, mediana a 7 repetări, mașina fără alte lucrări)
| Caz | Octeți tabel | Octeți / simbol | Construire | ns / căutare (simbol cu simbol) | Distribuția întreagă | Deschidere (fără / cu SHA) |
|---|---|---|---|---|---|---|
| V = 4.096, **1 M simboluri** | **41,8 MB** | 41,8 | 0,39 s | **1.008 ns** (min 933) | 33 µs | 18 / 200 ms |
| V = 16.384, **1 M simboluri** | **49,5 MB** | 49,5 | 0,49 s | **1.045 ns** (min 1.037) | 84 µs | 26 / 250 ms |
| V = 4.096, tot A (2,59 M) | 94,2 MB | 36,3 | 0,96 s | 1.320 ns | 26 µs | 53 / 450 ms |
| V = 16.384, tot A (2,06 M) | 93,4 MB | 45,5 | 0,89 s | 1.195 ns | 85 µs | 46 / 459 ms |

- „Căutare” = p al simbolului adevărat cu contextul de până la 4 simboluri dinainte, poziție după poziție prin toată proba (cum ar merge la generare): patru căutări binare în chei u64 + una în lista simbolurilor următoare.
- Zgomotul măsurătorii de timp e mare: aceeași căutare a dat 875 ns într-o rulare făcută cât pe celălalt nucleu mergea altceva, 1.008 ns pe mașina liberă. Citiți cifrele ca „~1 µs”, nu la zeci de ns.
- „Distribuția întreagă” = toate V probabilitățile (ce ar trebui pentru argmax peste amestec la generare), identice la bit cu căutările una câte una.

## Predicția mea față de ce a ieșit
| | Credeam | A ieșit |
|---|---|---|
| ns / căutare, 4.096 | 150 … 600 | **~1.000** (greșit: mai lent decât credeam) |
| distribuția, 4.096 | 10 … 40 µs | 33 µs (în interval) |
| octeți la 1 M, 16.384 | 35 … 45 MB, „ceva mai puțin” | **49,5 MB** (greșit: mai mult, nu mai puțin) |
| distribuția, 16.384 | ~4 × cea de la 4.096 | ~2,5 × |
| deschiderea | sub 50 ms | 18–26 ms |

## Ce nu spune pasul acesta
- Nimic despre cât **ajută** tabelul: asta e SIM-M1 (pasul 2).
- **Mărimea e problema, nu viteza.** ~40–50 octeți pe simbol numărat: pentru un text de 1 miliard de simboluri ar fi ~40–50 GB (PRESUPUS, prin înmulțire; n-am măsurat la acea mărime). Pentru textul mare trebuie un format mai strâns (de exemplu contextele lungi văzute o singură dată lăsate afară, sau numere pe 16 biți) — nu e făcut, ar fi o versiune 2 a formatului, cu propria probă.
- ~1 µs pe căutare e mic față de un pas al modelului mic (milisecunde), dar n-am măsurat pe placă și nici lângă Kronos.
- Formula netezirii (Dirichlet recursiv, un singur α) e aleasă de mine; nu e comparată cu alte netezitori.
