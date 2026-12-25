# Legarea `note_examene`: programul `note-examene` (notele celor patru examene noi fără Python) — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** Baza: `main` la **`be9219b7`**, **după** celelalte zece legări (`aplica-toate.sh`, în ordinea din
`../LEGARI-TOATE.md`; atinge aceleași locuri ca `note-r4`: lista `HIDDEN` din `user/src/programe.rs`, `user/Cargo.toml`, rândul de probă din
`main.rs` / `tests/mod.rs`, `tests/scenarios.txt`). Din rădăcina depozitului: `git apply <hub>/echipa-25/e25-integrator/legari/note-examene/legare.diff`.
Veriga 9 din `e25-note/NOTARE-IN-OS.md` (ordinea lor, `PREDARE → e25-integrator`: „(b) `note_examene` ca `run note-examene`”).
- `user/Cargo.lock` nu e în diferență (ca la `note-r4`): prima construire adaugă singură `note_examene`, fără descărcări. La fel se schimbă la
  construire `office/kgb-proba/Cargo.lock` (cu toate legările `user/`): nu e al legărilor, nu-l puneți în commit dacă nu vreți.

## Comanda (aceleași opțiuni ca `examene/<examen>/program/noteaza.py`)
```
run note-examene rationament|planificare|cod --examen E --itemi D --raspunsuri biti.jsonl [--excluse s.json] --iesire nota.json
run note-examene context --examen E --itemi D --raspunsuri biti.jsonl [--excluse s.json] [--iesire nota.json] [--doar-c1]
```
- `E` = dosarul `EXAMEN/` al examenului (cu `MANIFEST.json`), `D` = dosarul cu fișierul desfăcut (`itemi_rat.jsonl`, `itemi_plan.jsonl`,
  `itemi_cod.jsonl`; la context `itemi_c1.jsonl` + `itemi_c2.jsonl`, făcute de `run desface …`, legarea 6 / 9).
- Ce scrie (`--iesire`) și ce arată pe ecran = la octet ce scriu și arată programele Python. Un refuz (`REFUZ: …`) cu codul lui Python: **1** la
  raționament / planificare / cod (`SystemExit`), **2** la context; o excepție Python: numele ei, cod 1. În plus: 2 = cerere greșită (ca `argparse`),
  4 = discul. `--iesire` se scrie ca `<nume>.part`, se recitește, apoi se redenumește: o rulare tăiată nu lasă o jumătate de fișier.
- **Regulile notării sunt toate în crate** (`user/note_examene/` = hub `echipa-25/e25-note/note_examene/` la commit-ul **`d15dfb3c`**, doar
  `Cargo.toml` + `src/`; suma dosarului, socotită ca la `pachet/aduce.sh`: `0fe26781d3c83eab…`). Citirea fișierelor ca Python (`json.loads`,
  `citeste_jsonl`, SHA-256, `str(Path)`) e a crate-ului `note_r4` (legarea 8). Programul `user/src/bin/note-examene.rs` (~390 de rânduri) doar
  face pașii fiecărui `main()` în ordinea lui Python și trece rândurile JSON în `Item` / `Raspuns`.
- **Contextul, partea nouă:** crate-ul e din 23 dec, iar `examene/context/program/noteaza.py` s-a schimbat pe 24 dec 15:26 (hub `4c48bf63`): fără
  `itemi_c2.jsonl` (sau fără niciun item C2 / C3 în el) refuză, afară de `--doar-c1`, care pune la capătul notei `nenotate` cu motivul. Asta e
  `incarca` / `main`, nu regula de notare: e în program, crate-ul rămâne neatins. Python are la context un `--examen` implicit (dosarul de lângă
  program); în OS nu există așa ceva, deci aici trebuie dat.
- **Niciun text de examen** în diferență și pe ecran: cazurile probei sunt făcute din vectorii `e25-note` (doar structura: id-uri, lungimi, biți
  inventați), cu răspunsuri inventate de lungimea cerută (`proba/fa_cazuri.py`). Pe ecran apar doar nota și, la un refuz, id-uri, sume, nume de fișiere.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `user/note_examene/` (nou) + `README.md` | crate-ul (~45 KB de surse) |
| `user/src/bin/note-examene.rs` (nou) | programul |
| `user/Cargo.toml`, `user/src/programe.rs` | dependența; `note-examene` în lista celor care nu apar în meniu / lansator (`HIDDEN` 7 → 8) |
| proba | trăsătura `test-note-examene`, `kernel/src/tests/note_examene.rs` (+ un rând în `main.rs` și în `tests/mod.rs`), scenariul `note-examene`, `tools/after-note-examene.sh`, `tests/disk/note-examene/` (60 de cazuri, 640 KB), `tests/note-examene/asteptat.json` (ce a dat Python) |

**Nu schimbă:** nucleul (în afară de probă), `kronos`, `desface`, `note-r4`, lista albă a modului automat (`run note-examene` nu e pe ea; ca la
`desface` / `note-r4`, intră cu lanțul examenului întreg, hotărârea centrului 13:32), nimic din acces, criptare sau antrenare.

## Unde e mai strict decât Python (doar pe rânduri stricate, pe care `construieste.py` / `desface` nu le scriu)
- Un câmp pe care Python îl citește la fiecare rând (`id`, `grup`, `conditie`, `raspuns`; `examen` la raționament și context) trebuie să existe și
  să fie text, altfel oprire (`KeyError` / `TypeError`) **înaintea** notării — Python s-ar fi putut opri întâi la alt rând, cu alt refuz.
- `biti` = număr sau text numeric; `octeti` = întreg sau text întreg (un `12.0` Python îl ia, aici e `TypeError`). `corect` / `start` / `varianta`
  lipsă = fals / fals / 0 (regula crate-ului; Python ar da `KeyError` acolo unde le citește). `excluse` = listă de texte.
- Probabil identic și în aceste cazuri la ce contează (nu se dă notă unde Python nu dă); nu e probat, scris ca deosebire.

## Ce am verificat aici (SIMULARE pe procesor, în cloud, QEMU fără accelerare, 2 nuclee; nimic pe placă)
| Proba | Rezultat |
|---|---|
| `git apply --check` pe `be9219b7` + cele zece legări; apoi `memoria` peste ea | da / da |
| `cargo check --bin note-examene` (programele) | 0 erori, 0 avertismente |
| QEMU `note-examene`: 60 de cazuri (13 raționament, 13 planificare, 13 cod, 21 context; 30 cu notă, 19 refuzuri / excepții cu cod 1, 11 refuzuri cu cod 2) | **60 / 60** la prima rulare: codul de ieșire, fișierul scris (la octet) și ecranul = Python 3.12 (`noteaza.py` adevărat din hub, neschimbat); refuzurile n-au lăsat fișier și nici `.part`; `fsck` curat; cadrele memoriei înapoi |
| context, regulile de la 15:26: `--doar-c1` cu notă (`nenotate`), `--doar-c1` cu răspunsuri C2 (refuz), fără `itemi_c2.jsonl`, `itemi_c1.jsonl` gol, `itemi_c2.jsonl` fără C2 / C3, suma unui fișier din `EXAMEN/`, suma unui desfăcut, fără `--iesire` | toate = Python |
| două greșeli puse dinadins în ce se așteaptă (un caracter în `nota.json`, un mesaj de refuz) | amândouă prinse de `after-note-examene.sh` |
| `proba/fa_cazuri.py` rulat a doua oară | aceleași fișiere, la octet |

`PREDICTIE.md`: scrisă înaintea primei construiri. Prezisesem o greșeală la calea din mesajul `lipsește …` al contextului: n-a fost.

## Ce mai trebuie probat
1. Sesiunea OS: `tools/test.sh note-examene note-r4 desface lansator` (aici ~1 minut de QEMU după construire; nu e în `tests/durate-ci.txt`).
2. **Pe examenele adevărate** (doar pe disc / stick, niciodată în hub): `run desface <examen> …` → biții modelului (azi din unealta Kronos de pe
   Windows: veriga 6 nu e în OS) → `run note-examene <examen> …`. Raportul care urcă singur în hub: doar cifrele din `nota.json`.
3. Examenul de cod: aici e doar alegerea și `bpb_solutie`; rularea testelor pe codul modelului nu e (veriga 10).

## Pentru `e25-revizie-os` (al doilea cititor)
De citit: `user/src/bin/note-examene.rs`: că `mark_sorted` face pașii lui `main()` (manifestul, suma, itemii, răspunsurile cu id dublu, scurgerile,
notarea, scrierea, ecranul) în ordinea lui Python; că `mark_context` face `main` + `incarca` de după 15:26 (scurgerile întâi, apoi sumele, c1, c2,
răspunsurile, verificările crate-ului); că `write_out` nu lasă `.part`. Proba independentă: `proba/fa_cazuri.py` refăcut trebuie să dea aceleași fișiere.

## Pentru `e25-note`
Crate-ul `note_examene` nu are încă partea din 24 dec 15:26 a contextului (`incarca` / `--doar-c1`); programul o face. Dacă o aduceți în crate,
legarea se mută pe ea fără schimbări de notă. Suma `noteaza.py` al contextului din `REGULI-EXAMENE.md` e cea dinainte (acum `5ed29a53…`).

## Adusă la zi, 24 dec, seara (baza `b04649d1`)
**NE-1 (`e25-revizie-os`):** `.part` nu mai rămâne când recitirea dă eroare sau când numele cerut e un dosar (cod 4). Dacă nota veche s-a șters și redenumirea pică, `.part`
**rămâne** dinadins (e singura copie întreagă), iar mesajul îi spune numele. Un caz în plus în scenariu (`--iesire` un dosar).

## R15-1 și R16-2, 25 dec, noaptea: acum în `legare.diff`
Fișierul vechi nu se mai șterge înainte: așteaptă ca `<nume>.vechi` până când cel nou și-a luat numele, deci după orice oprire rămâne o copie întreagă.
Fără fișier vechi, `.part` rămâne la o redenumire picată, iar mesajul îi spune numele. S-a schimbat doar programul din `user/src/bin/`.
**R17-1:** rularea următoare șterge întâi acel `.part`; dacă îl vreți păstrat, mutați-l înainte.
**Cere R16-1 în nucleu** (`e25-revizie-os/reparatii-5/R16-1/`), pus înainte. Probat pe Linux, peste un disc simulat; **neprobat în QEMU**: `../reparatii/R15-1/CITESTE.md`.

**25 dec, 01:20 (a cincea tură):** forma cu R15-1 + R16-2, pe `49ad1288` + cele 8 reparații ale revizorului + toate 13 legările: `tools/test.sh note-examene` **trece** în QEMU aici (cloud, fără KVM). Vezi `../LEGARI-TOATE.md`, „a cincea tură”.
