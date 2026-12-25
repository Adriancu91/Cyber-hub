# Legarea `note_r4`: programul `note-r4` (nota examenului R4 fără Python) — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** Baza: `main` la **`4022d32b`**, **după** `../desfacere/legare.diff` (amândouă ating lista `HIDDEN` din
`user/src/programe.rs` și `user/Cargo.toml`). Din rădăcina depozitului: `git apply <hub>/echipa-25/e25-integrator/legari/note-r4/legare.diff`.
Probat: se aplică și cu toate celelalte șapte legări (`pachet`, `cec3`, `intrari`, `schimb`, `note-ec1`, `desfacere`, `verifica-pachet`), în ordinea asta.
- `git apply` spune „trailing whitespace” la datele de probă: sunt dinadins (rândurile vectorilor); nu le repara.
- **`user/Cargo.lock` nu e în diferență** (s-ar bate cu `note-ec1` și `desfacere`): prima construire adaugă singură o intrare, `note_r4`, fără descărcări.

## Comanda (aceleași opțiuni ca programele Python din `examene/r4/program/`)
```
run note-r4 noteaza --dest D --raspunsuri biti.jsonl --excluse scurgeri_r4.json --iesire nota_r4.json
run note-r4 scurgeri --dest D --antrenare a.txt [b.jsonl c.parquet ...] [--data-surse AAAA-LL-ZZ] [--caractere N] --iesire scurgeri_r4.json
```
- Ce scrie (`--iesire`) și ce arată pe ecran = la octet ce scriu și arată `noteaza.py` / `scurgeri.py` (secundele de pe rândurile lui `scurgeri` sunt ale
  ceasului OS-ului). Un refuz (`REFUZ: …`) sau o excepție Python (numele ei) se scrie ca la Python, codul de ieșire 1. În plus: 2 = cerere greșită, 4 = discul.
- **Toate regulile sunt în crate** (`user/note_r4/` = hub `echipa-25/e25-note/note_r4/` la commit-ul **`a00a4b36`**, doar `Cargo.toml` + `src/` fără
  `src/bin/`; suma dosarului, socotită ca la `pachet/aduce.sh`: `a65a64dcc801eb91…`). Programul `user/src/bin/note-r4.rs` doar dă discul:
  `noteaza::principal` pe fișierele întregi (sunt mici); la `scurgeri`, fișierele de antrenare `.txt` / `.jsonl` **pe bucăți de 1 MiB** prin tăietorii
  crate-ului (`TaietorTxt`, `TaietorJsonl`), deci un fișier de câțiva GB nu stă întreg în memorie; `.parquet` întreg (Python îl mapează), cel mult 1 GiB.
  Pașii și rândurile de ecran sunt cei din `scurgeri::principal`, în aceeași ordine (și rândurile scrise înaintea unui refuz rămân, ca la Python).
- `--iesire` se scrie ca `<nume>.part`, se recitește de pe disc, apoi se redenumește peste nume (Python scrie pe loc): o rulare tăiată nu lasă o jumătate de fișier.
- **Niciun text de examen** în diferență: datele probei sunt cazurile inventate ale vectorilor `e25-note` (`vectori/r4_*_1.json`, scrise „date inventate”).

## Ce schimbă
| Fișier | Ce |
|---|---|
| `user/note_r4/` (nou) + `README.md` | crate-ul (348 KB de surse) |
| `user/src/bin/note-r4.rs` (nou) | programul |
| `user/Cargo.toml`, `user/src/programe.rs` | dependența; `note-r4` în lista celor care nu apar în meniu / lansator |
| proba | trăsătura `test-note-r4`, `kernel/src/tests/note_r4.rs` (+ un rând în `main.rs` și în `tests/mod.rs`), scenariul `note-r4`, `tools/after-note-r4.sh`, `tests/disk/note-r4/` (40 de cazuri, 255 KB), `tests/note-r4/asteptat.json` (ce a dat Python) |

**Nu schimbă:** nucleul (în afară de probă), `kronos`, `desface`, lista albă a modului automat (`run note-r4` nu e pe ea; ca la `desface`, intră când
hotărăsc sesiunea OS / centrul, cu lanțul examenului întreg), nimic din acces, criptare sau antrenare.

## Ce am verificat aici (SIMULARE pe procesor, în cloud, QEMU fără accelerare; nimic pe placă)
| Proba | Rezultat |
|---|---|
| `git apply --check` pe `4022d32b` + desfacere; apoi toate cele opt legări una după alta, din copie curată | da |
| `cargo check --release` cu toate opt: nucleul (fără trăsături / `qemu-test` / `qemu-test,test-gpu-sim` / `test-note-r4`), programele | 0 erori; nucleul 44 / 116 / 108 (/ 116), ca baza; programele: aceleași 7 programe cu avertismente ca baza, niciunul la `note-r4` |
| QEMU `note-r4`: 40 de cazuri ale vectorilor (15 `noteaza`, 15 `scurgeri` cu .txt / .jsonl, 10 cu .parquet; 28 bune, 12 refuzuri / excepții) | **40 / 40**: codul de ieșire, fișierul scris (la octet, căile de antrenare relative la dosarul cazului) și ecranul = Python; refuzurile n-au lăsat fișier și nici `.part`; `fsck` curat; cadrele memoriei înapoi |
| un caz în plus, doar aici: 3,5 MB .txt + 3,1 MB .jsonl (citite în 7 bucăți de 1 MiB), `--caractere 1000000`, cu scurgeri găsite | fișierul și ecranul = crate-ul pe Linux pe fișierele întregi; 2,8 s în QEMU |
| două greșeli puse dinadins în ce se așteaptă (un caracter în fișier, un mesaj de refuz) | amândouă prinse de `after-note-r4.sh` |
| toate opt legările împreună, din copie curată, QEMU `note-r4`, `verifica-pachet`, `antrenare-pachet-refa`, `desface` | 4 / 4 trec |

`PREDICTIE.md`: scrisă după prima rulare (spus acolo), înaintea cazului mare.

## Ce mai trebuie probat
1. Sesiunea OS: `tools/test.sh note-r4 desface lansator`. Scenariul nu e în `tests/durate-ci.txt` (aici ~1 minut de QEMU după construire).
2. **Pe examenul adevărat** (doar pe disc / stick, niciodată în hub): `desface` → `run note-r4 scurgeri` pe sursele de antrenare → `run note-r4 noteaza` pe biții
   modelului; pe workstation, cu fișierele de câțiva GB (aici: cel mult 6,6 MB). Raportul care urcă singur în hub: doar cifrele din `nota_r4.json`.
3. `.parquet`-urile mari (FineWeb-2) se citesc întregi: peste 1 GiB, programul refuză înainte de citire. Citirea pe grupuri de rânduri e o treabă viitoare (LEGARE-R4.md a lui `e25-note`).

## Pentru `e25-revizie-os` (al doilea cititor)
De citit: `user/src/bin/note-r4.rs` (~260 de rânduri): că `leaks` face exact pașii lui `scurgeri::principal` (ordinea erorilor: itemii, textele, amprentele,
fiecare fișier lipsă / stricat, data surselor; rândul de ecran după fiecare fișier); că `write_out` nu lasă `.part`; că o eroare a discului nu e luată drept
„fișier lipsă” (doar `E_NOT_FOUND` e lipsă). Proba independentă: `proba/fa_cazuri.py` refăcut din vectori trebuie să dea aceleași fișiere.

## Adusă la zi, 24 dec, seara (baza `b04649d1`)
Scrierea lui `--iesire` (ca la NE-1 / CR-1): `.part` nu mai rămâne nici când recitirea dă eroare, nici când numele cerut e un dosar (cod 4). Dacă nota veche s-a șters și
redenumirea pică, `.part` **rămâne** dinadins (e singura copie întreagă), iar mesajul îi spune numele. Un caz în plus în scenariu (`--iesire` un dosar). Rămân NR-1 și NR-2, mărunte.

## R15-1 și R16-2, 25 dec, noaptea: acum în `legare.diff`
Fișierul vechi nu se mai șterge înainte: așteaptă ca `<nume>.vechi` până când cel nou și-a luat numele, deci după orice oprire rămâne o copie întreagă.
Fără fișier vechi, `.part` rămâne la o redenumire picată, iar mesajul îi spune numele. S-a schimbat doar programul din `user/src/bin/`.
**R17-1:** rularea următoare șterge întâi acel `.part`; dacă îl vreți păstrat, mutați-l înainte.
**Cere R16-1 în nucleu** (`e25-revizie-os/reparatii-5/R16-1/`), pus înainte. Probat pe Linux, peste un disc simulat; **neprobat în QEMU**: `../reparatii/R15-1/CITESTE.md`.

**25 dec, 01:20 (a cincea tură):** forma cu R15-1 + R16-2, pe `49ad1288` + cele 8 reparații ale revizorului + toate 13 legările: `tools/test.sh note-r4` **trece** în QEMU aici (cloud, fără KVM). Vezi `../LEGARI-TOATE.md`, „a cincea tură”.
