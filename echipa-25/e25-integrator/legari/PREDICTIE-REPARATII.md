# Predicția rundei „reparațiile celui de-al doilea cititor” (24 dec 2026, scrisă înaintea primei schimbări și a oricărei probe)

Baza: OS `main` `b04649d1` (P6-608, Cyber-GPU `1951888`). Punctul (4) al notei 16:22: `main` s-a mișcat → refac ce se bate; și, ca sesiunea OS să
aplice **o singură dată**, pun în legări reparațiile mărunte din `e25-revizie-os/LEGARI-CITITE.md` în loc să rămână diferențe separate.

| Ce | Ce schimb | Ce cred că iese |
|---|---|---|
| LG-1 / LG-2 | `pachet/legare.diff` fără rândurile cu revizia Cyber-GPU în context (`Cargo.toml`: alt loc; `Cargo.lock`: îl adaugă `aduce.sh`) | se aplică și pe `be9219b7`, și pe `b04649d1`, și cu o revizie inventată; `cargo` nu mai schimbă `Cargo.lock` (95 %) |
| PK-2, DS-1, EC1-1, EC1-2 | reparațiile scrise de `e25-revizie-os`, în legarea de care țin | se aplică fără ciocnire (80 %; `desface.rs` e atins și de `desface-parquet`) |
| DS-2, NE-1, CR-1, CR-3, AP-1 | scrise de mine, după cuvintele revizorului | 2–10 rânduri fiecare; scenariile vechi trec neschimbate (90 %) |
| celelalte legări | nimic | se aplică pe `b04649d1` (deja văzut de revizor: 95 %) |

Fișiere atinse: ~8 de cod, plus cazuri noi în 2–3 scenarii. Ce cred că pică: o probă care ține la literă un mesaj schimbat (30 %);
avertismentele rămân ale bazei (95 %). Nu ating: `criptarea`, salutul, controlul Telecomenzii, lista albă.
T1-d (`telecomanda/schimb` cu `termina`): **nu** o leg în runda asta — schimbă ce are voie sesiunea după ieșirea din control; întreb centrul.

## Ce a ieșit (23:00)
- LG: DA pe toate trei; dar prima mutare a dependenței s-a bătut cu `cec3` (a doua, după `cyber_tls`, nu). `cargo` **schimbă** `kernel/Cargo.lock` la prima construire
  (l-am scos din diferență): aici am prezis greșit.
- Reparațiile revizorului: PK-2 și EC1-1 / 2 s-au aplicat; DS-1 nu (ciocnirea cu `desface-parquet`, cum mă temeam), pusă de mână, același cod.
- Scenariile vechi: DA, trec toate. Niciun mesaj ținut la literă nu a picat. Avertismentele: DA, ca baza.
- Neprezis: cazul „v1” al lui `desface-parquet` nu era v1.
