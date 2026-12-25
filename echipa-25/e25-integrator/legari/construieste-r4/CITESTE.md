# Legarea `construieste_r4`: programul `construieste-r4` (tăierea itemilor R4 din PDF-uri, fără Python) — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** Baza: `main` la **`be9219b7`**, **după** celelalte unsprezece legări (`aplica-toate.sh`, ordinea din
`../LEGARI-TOATE.md`; ca `note-examene`, atinge lista `HIDDEN`, `user/Cargo.toml`, rândul de probă din `main.rs` / `tests/mod.rs`, `tests/scenarios.txt`;
și are nevoie de `user/note_r4/` din legarea 8). Din rădăcina depozitului: `git apply <hub>/echipa-25/e25-integrator/legari/construieste-r4/legare.diff`.
Verigile 3 + 4 din `e25-note/NOTARE-IN-OS.md` (ordinea lor: „(c) verigile 3 + 4 împreună — `run construieste-r4 --dest D`”).
- `user/Cargo.lock` nu e în diferență (ca la celelalte): prima construire adaugă singură `construieste_r4` și `pdf_text_r4`, fără descărcări.

## Comanda (aceleași opțiuni ca `examene/r4/program/construieste.py`)
```
run construieste-r4 --dest D [--extractor propriu] [--al-doilea propriu]
```
- `D` = dosarul făcut de `aduce.py`: `MANIFEST_R4_SURSE.json` + PDF-urile din `fisiere/`. Scrie în `D`, la octet ca Python: `text/<sha256>.txt`,
  `itemi_r4.jsonl`, `previzualizare.txt`, `raport_construire.json`, `MANIFEST.json`, `SHA256SUMS`; pe ecran ce scrie `main()` (perechile, itemii pe
  parte, „fără pereche”, `SHA256SUMS`). Apoi `run note-r4 scurgeri --dest D …` și `run note-r4 noteaza --dest D …` (legarea 8) merg pe același dosar.
- Codul de ieșire: 0 = gata; 1 = refuz (`REFUZ: … nu are suma din manifest`) sau excepție Python (numele ei), ca Python; 3 = o limită a crate-ului
  (`nesuportat: …`: `--extractor pdftotext / pypdf / auto` și `--al-doilea pdftotext / pypdf` sunt programe străine; `--al-doilea propriu` cu grupuri
  diferite cere `difflib`; vezi `e25-note/CONSTRUIESTE-R4.md` §„Limitele”); 2 = cerere greșită; 4 = discul.
- **Mai strict decât Python:** nu se scrie nimic dacă rularea nu merge până la capăt (Python poate scrie câteva `text/…` înaintea unui refuz); fiecare
  fișier se scrie ca `<nume>.part`, se recitește, apoi se redenumește; `SHA256SUMS` ultimul.
- **Regulile sunt toate în crate-uri** (fără `src/bin/`; din `Cargo.toml` am scos doar `[[bin]]` și `[profile.test]`, care n-au rost într-o
  dependență): `user/construieste_r4/` = hub `echipa-25/e25-note/construieste_r4/` la **`e456b74b`** (suma `Cargo.toml` + `src/` fără `src/bin/`,
  ca la `pachet/aduce.sh`, socotită pe hub: `61bb1631af2ebbc8…`), `user/pdf_text_r4/` = hub `pdf_text_r4/` la **`a00a4b36`** (`61fe188f94e76a3e…`).
  Programul `user/src/bin/construieste-r4.rs` (~170 de rânduri) doar dă discul (`construieste(citeste, cititor_propriu, …)`) și scrie ce întoarce.
- Textele subiectelor se scriu doar în `D` (`text/`, `itemi_r4.jsonl`, `previzualizare.txt`): **pe disc / stick, niciodată în hub**. Pe ecran nu
  apare niciun text de examen: doar numărători și sume.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `user/construieste_r4/`, `user/pdf_text_r4/` (noi) + câte un `README.md` | crate-urile (~157 KB + ~95 KB de surse) |
| `user/src/bin/construieste-r4.rs` (nou) | programul |
| `user/Cargo.toml`, `user/src/programe.rs` | dependența; `construieste-r4` în `HIDDEN` (8 → 9) |
| proba | trăsătura `test-construieste-r4`, `kernel/src/tests/construieste_r4.rs` (+ un rând în `main.rs` și în `tests/mod.rs`), scenariul `construieste-r4`, `tools/after-construieste-r4.sh`, `tests/disk/construieste-r4/` (28 de cazuri, 335 KB), `tests/construieste-r4/asteptat.json` (sumele, ecranul și codul dat de Python) |

**Nu schimbă:** nucleul (în afară de probă), `user/src/pdf.rs` (cititorul PDF al OS-ului, cu alte reguli: `e25-note/LEGARE-PDF.md`), `note-r4`, lista albă
a modului automat, nimic din acces, criptare, rețea sau antrenare. `aduce.py` (veriga 2, cere rețea) rămâne în afară.

## Ce am verificat aici (SIMULARE pe procesor, în cloud, QEMU fără accelerare, 2 nuclee; nimic pe placă)
| Proba | Rezultat |
|---|---|
| `aplica-toate.sh --fara-qemu --cu-memoria` pe o clonă curată de `be9219b7` (13 legări, ea a douăsprezecea, `memoria` peste ea) | `TOATE TREC`: avertismentele nucleului 45 / 116 / 108 = baza; `user/` 0 erori; arborele = cel probat în QEMU (`diff -r`, în afară de `memoria`) |
| QEMU pe copia cu cele douăsprezece: `lansator`, `note-r4`, `note-examene` | trec (lista `HIDDEN` cu 9 nume) |
| `cargo check --bin construieste-r4` | 0 erori, 0 avertismente |
| QEMU `construieste-r4`: 28 de cazuri — 24 de „examene” inventate de generatorul `e25-note` (felul B: PDF-uri scrise de program, citite cu `pdftext.py` adevărat), plus un PDF cu un octet schimbat, fără manifest, două cu `--al-doilea propriu` | **28 / 28**: sumele SHA-256 ale tuturor fișierelor scrise, ecranul și codul de ieșire = `construieste.py` adevărat (Python 3.12, `main()` neschimbat); refuzurile n-au scris nimic, niciun `.part`; `fsck` curat; cadrele memoriei înapoi |
| prima rulare | 25 de „ecran diferit” — greșeala era a comparatorului meu (ștergea și rândul gol de la capăt, pe care îl scrie `print(open(SHA256SUMS).read())`); reparat comparatorul, nu programul; rulat din nou întreg: trece |
| două greșeli puse dinadins în ce se așteaptă (o sumă, un mesaj de refuz) | amândouă prinse |

## Ce mai trebuie probat
1. Sesiunea OS: `tools/test.sh construieste-r4 note-r4 lansator` (nu e în `tests/durate-ci.txt`; aici ~1 minut de QEMU după construire).
2. **Pe PDF-urile adevărate** (doar pe disc / stick): `MANIFEST_R4_SURSE.json` + `fisiere/` aduse o dată pe o mașină cu rețea, apoi `run construieste-r4
   --dest D`; `MANIFEST.json` și `SHA256SUMS` trebuie să fie cele de pe Windows (aceleași sume = același examen). Aici nu s-a văzut cât durează pe
   PDF-uri mari (zeci de pagini, câțiva MB): ce s-a probat sunt PDF-uri mici, inventate. `heap_mare` = 8 MiB (crește la nevoie, ca la celelalte).
3. O excepție Python în cititorul PDF dă `nesuportat` (cod 3), nu mesajul lui Python: dacă se întâmplă pe un PDF adevărat, se vede pe ecran.

## Pentru `e25-revizie-os` (al doilea cititor)
De citit: `user/src/bin/construieste-r4.rs`: că o eroare a discului la citire nu e luată drept „fișier lipsă” (doar `E_NOT_FOUND`); că nu se scrie
nimic la un refuz; că `write_file` nu lasă `.part`; că opțiunile refuzate de `argparse` (alte valori) dau 2. Proba independentă: `proba/fa_cazuri.py`
refăcut (cu generatorul `e25-note`, sămânța 2424, 40 B) trebuie să dea aceleași fișiere.

## Adusă la zi, 24 dec, seara (baza `b04649d1`)
- **CR-1 (`e25-revizie-os`):** `.part` nu mai rămâne când recitirea dă eroare sau când numele e un dosar (cod 4). Altfel decât a propus revizorul: dacă fișierul vechi s-a șters
  și redenumirea pică, `.part` **rămâne**, fiindcă e singura copie întreagă, iar mesajul îi spune numele (redenumirea OS-ului nu scrie peste un nume existent).
- **CR-3:** `--dest ""` = refuz (cod 2), nu rădăcina discului. La Python, `""` e dosarul curent; programele OS-ului nu au așa ceva.
- **CR-2, de știut:** mai strict decât `argparse`: `--dest=D`, prescurtările (`--de D`) și `-h` sunt refuzate cu 2; se scrie `--dest D`.
- Scenariul are trei rulări în plus: `SHA256SUMS` un dosar → 4, fără `.part`; aceeași comandă după aceea → aceleași fișiere; `--dest` gol → 2.

## R15-1 și R16-2, 25 dec, noaptea: acum în `legare.diff`
Fișierul vechi nu se mai șterge înainte: așteaptă ca `<nume>.vechi` până când cel nou și-a luat numele, deci după orice oprire rămâne o copie întreagă.
Fără fișier vechi, `.part` rămâne la o redenumire picată, iar mesajul îi spune numele. S-a schimbat doar programul din `user/src/bin/`.
**R17-1:** rularea următoare șterge întâi acel `.part`; dacă îl vreți păstrat, mutați-l înainte.
**Cere R16-1 în nucleu** (`e25-revizie-os/reparatii-5/R16-1/`), pus înainte. Probat pe Linux, peste un disc simulat; **neprobat în QEMU**: `../reparatii/R15-1/CITESTE.md`.

**25 dec, 01:20 (a cincea tură):** forma cu R15-1 + R16-2, pe `49ad1288` + cele 8 reparații ale revizorului + toate 13 legările: `tools/test.sh construieste-r4` **trece** în QEMU aici (cloud, fără KVM). Vezi `../LEGARI-TOATE.md`, „a cincea tură”.
