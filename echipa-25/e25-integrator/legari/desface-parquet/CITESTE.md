# Legarea `desface-parquet`: `desface context … --parquet <fișier>` (runda nouă, punctul 3) — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** Baza: `main` la **`4022d32b`**, cu cele opt legări de dinainte aplicate întâi, în ordinea
din `stare/e25-integrator.md` (pachet, cec3, intrari, schimb, note-ec1, desfacere, verifica-pachet, note-r4); **aceasta vine a noua**.
Singură peste `desfacere` nu se aplică (rândurile de lângă ale lui `note-r4` din `user/Cargo.toml` și `tests/scenarios.txt`).
Din rădăcina depozitului: `git apply legare.diff` (are fișiere binare: cele cinci `.parquet` mici de probă; `git apply` le ia singur).
- **`user/Cargo.lock` și `office/kgb-proba/Cargo.lock` nu sunt în diferență** (ca la `desfacere`): prima construire adaugă `pachet_kronos`
  la `cyber_user`, fără descărcări.

## Ce face
`run desface context <dosarul EXAMEN> <ieșire> --parquet <test/000_00000.parquet>`: C2 / C3 cu **textele adevărate**, direct din fișierul
parquet FineWeb-2, fără `--texte` și fără Python. `--texte` rămâne cum era; cele două nu merg împreună.
1. Suma fișierului întreg (SHA-256, citit în bucăți) trebuie să fie `sha256_parquet` din `c2_documente.json` — la examenul adevărat
   aceeași cu `alege_fineweb.SHA256_PARQUET` (`60401c34…`). Altfel refuz (cod 3), înainte de orice citire.
2. Citește **câte un grup de rânduri** (46 × 1.000 la fișierul adevărat), doar coloanele `id` și `text`: întâi `id`-urile; textul
   unui grup se desface numai dacă are un rând cerut. Rândurile `(id, text)` găsite merg în crate-ul `desface_examene`, exact ca la
   `--texte`: normalizarea și suma fiecărui document le verifică tot el.
3. Pe ecran doar: `desface: parquet: <rânduri> randuri in <grupuri> grupuri, suma <…>; <n> din <m> documente gasite`. Niciun text.

**De ce nu doar `pachet_kronos::parquet::coloana_text`:** fișierul FineWeb-2 are **toate coloanele arhivate zstd** (codul 6), iar
cititorul `pachet_kronos` (commit `52e381e5f`) știe doar nimic / Snappy și ia fișierul întreg în memorie (75 MB + ~160 MB de text).
Legarea ia din `pachet_kronos::parquet` Thrift-ul, `rle_hibrid` și `snappy`; plimbarea paginilor (dicționar, date v1 / v2, PLAIN /
RLE_DICTIONARY, nivelurile de definiție) e scrisă aici, în `user/src/desface_parquet.rs`, după specificația publică; zstd îl desface
**codul OS-ului** `pagina/src/zstd.rs` (al Navigatorului, RFC 8878), inclus cu `#[path]`, nu copiat. Când `e25-pachete` pune zstd
în cititorul lor (runda a paisprezecea, (2)), plimbarea de aici poate trece pe al lor; azi nu există.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `user/src/desface_parquet.rs` (nou) | citirea pe grupuri: coada `PAR1`, schema (frunzele de la primul nivel), bucățile `id` / `text`, paginile, zstd / Snappy |
| `user/src/bin/desface.rs` | steagul `--parquet`; suma fișierului; `#[path]` spre `desface_parquet.rs` și `pagina/src/zstd.rs` |
| `user/Cargo.toml` | `pachet_kronos = ../pachet_kronos` (aceeași copie ca a nucleului, din legarea `pachet`) |
| proba | trăsătura `test-desface-parquet`, `kernel/src/tests/desface_parquet.rs`, un rând în `kernel/src/main.rs` și `tests/mod.rs`, scenariul `desface-parquet`, `tools/after-desface-parquet.sh`, `tests/disk/desface-parquet/`, `tests/desface-parquet/SUME.txt` |

**Nu schimbă:** nucleul (în afară de probă), crate-ul `desface_examene`, `pachet_kronos`, `pagina`, mesajele vechi ale lui `desface`
(scenariul `desface` trece neschimbat), lista albă a modului automat (`run desface` tot nu e pe ea: hotărârea centrului din 13:32).
Nimic din acces, criptare sau antrenare.

**Ce refuză (cod 3, fișierele `.part` șterse):** altă sumă; altă arhivare (gzip, brotli, lz4 — **pyarrow le citește**, noi nu);
coloane repetate / imbricate; alt tip decât BYTE_ARRAY; un document cerut fără text (Python cade acolo cu `AttributeError`); un `id`
sau un text care nu e UTF-8. Un `id` lipsă = rând necerut (ca la Python). `--parquet` la alt examen sau cu `--texte`: cod 2.
Python citește toate coloanele; noi doar două: o coloană stricată în afara lor nu ne oprește.

## Ce am verificat aici (SIMULARE pe procesor, în cloud; nimic pe placă, nimic pe workstation)
| Proba | Rezultat |
|---|---|
| `git apply --check` pe copie curată a lui `4022d32b`, după cele opt legări | da (și binarele, la octet) |
| `cargo check --release` al programelor (`user/`) | 0 erori, **12 avertismente, ca baza**; `desface` fără niciunul |
| Linux, fișierul adevărat (75.137.198 octeți, `60401c34…`), citirea de aici + crate-ul din hub cu `--texte` | 60 / 60 documente în 0,9 s; `itemi_c2.jsonl` = `bb827e1b…` (1.038 rânduri) = `MANIFEST.json` = `construieste.py` cu pyarrow 27.0.0 |
| QEMU `desface-parquet` (fișiere mici inventate de `proba/fa_parquet.py`): zstd + v2 + dicționar (scrisesem v1: vezi la capăt), Snappy + v2 + PLAIN, 4 grupuri, un `id` și un text lipsă în rânduri necerute | trece din prima, 16 / 16; cele 4 fișiere = `construieste.py` neschimbat; 7 refuzuri, nimic lăsat pe disc, cadrele toate înapoi |
| QEMU cu **parquet-ul și examenul adevărate** (disc de 320 MB, doar aici, nu în scenariu, nu în hub) | `45783 randuri in 46 grupuri … 60 din 60`; `itemi_c2.jsonl` 1.038 rânduri, `bb827e1b…` = MANIFEST, scos de pe disc și comparat la octet cu al lui Python; C1 tot `02279a50…` |
| durata / memoria în QEMU fără accelerare (256 MiB) | parquet-ul (suma + citirea) ≈ 10 s; tot examenul context ≈ 24 s; cea mai mare zonă cerută 16 MiB |
| QEMU pe copia cu toate nouă legările: `desface-parquet`, `desface`, `lansator`, `boot` | 4 / 4 (scenariul vechi `desface` neschimbat, trece); nucleul fără trăsătura de probă: neatins (doar rânduri sub `cfg(feature)`) |

Predicția, scrisă înainte: `PREDICTIE.md` (a ieșit: din prima pe Linux și în QEMU; fereastra zstd nu a fost o problemă).

## Ce mai trebuie probat de sesiunea OS / Laborator
1. `tools/test.sh desface-parquet desface lansator` pe `main`-ul în care intră (aici ~1 min de QEMU; nu e în `tests/durate-ci.txt`).
2. O dată pe workstation, cu `examene/context/EXAMEN/` din hub și `test/000_00000.parquet` (75 MB, adresa și suma în
   `examene/context/MANIFEST_SURSE.json`) pe stick: `run desface context /usb/EXAMEN /disk/examene/context --parquet /usb/000_00000.parquet`.
   Așteptat: `60 din 60 documente gasite` și `DESFACUT`. Durata acolo: necunoscută.

## Pentru `e25-revizie-os` (al doilea cititor)
De citit: `user/src/desface_parquet.rs` (`values`: nivelurile de definiție față de valorile prezente, indicii din dicționar;
`documents`: potrivirea rândurilor `id` ↔ `text` în același grup) și `from_parquet` din `desface.rs` (suma înainte de citire,
erorile discului păstrate în afara cititorului). Testul: `tools/test.sh desface-parquet`.

## Cum se reface proba
`python -I proba/fa_parquet.py <clona hub-ului> <clona OS-ului cu legările aplicate>` (cu pyarrow 27.0.0) face cele cinci dosare din
`tests/disk/desface-parquet/dp/` și sumele lui `construieste.py` neschimbat (singura atingere: `alege_fineweb.SHA256_PARQUET` primește
suma fișierului de probă). Datele: cele patru rânduri inventate ale probei `desface` (`tests/disk/desface/desface/bun/texte.jsonl`) +
rânduri de umplutură inventate. Niciun text de examen adevărat.

## Adusă la zi, 24 dec, seara (baza `b04649d1`)
- **Îndreptare a unei greșeli de-ale mele:** mai sus scria că scenariul probează „zstd + v1”. **Nu era așa:** pyarrow 27 scrie pagini v2 dacă nu i se cere altceva, deci
  amândouă fișierele bune ale scenariului aveau pagini v2 (numărate acum cu `proba/pagini.py`). Paginile v1 erau probate doar de rulările cu fișierul FineWeb-2 adevărat
  (75.137.198 octeți, descărcat din nou azi: 92 de pagini v1 + 92 de dicționare pe `id` și `text`, niveluri RLE), pe Linux și în QEMU.
  Acum scenariul are și un caz `v1` adevărat, cu sumele lui `construieste.py`.
- **DP-1 (`e25-revizie-os`):** nivelurile codate altfel decât RLE într-o pagină v1 = refuz cu numele codării. Caz nou, `niveluri` (`proba/fa_niveluri.py`, după `fa_parquet.py`).
