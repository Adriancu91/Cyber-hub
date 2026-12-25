# Legarea `desface_examene`: programul `desface` (pasul 4) — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** Baza: `main` la **`d6a92c8`**; se aplică și pe `4022d32b` (acolo doar aplicată și compilată; QEMU pe `d6a92c8`). Din rădăcina depozitului: `git apply legare.diff`.
Merge singură sau cu celelalte legări, în orice ordine (probat: întâi ea și la sfârșit ea, cu toate celelalte cinci).

- `git apply` spune „trailing whitespace” la datele de probă: sunt rânduri `\r\n` puse dinadins; nu le repara (`--whitespace=fix` le strică sumele).
- **Cele două `Cargo.lock` (`user/`, `office/kgb-proba/`) nu sunt în diferență**: s-ar bate cu ale lui `note-ec1`. Prima construire le
  completează singură (o intrare, `desface_examene`, fără descărcări); intră în commit-ul vostru.

## Comanda
`run desface <rationament|planificare|context|cod> <dosarul EXAMEN> <dosarul de iesire> [--texte <id-text.jsonl>]`

Din dosarul `examene/<examen>/EXAMEN/` al hub-ului, adus pe stick / disc, face fișierele desfăcute pe care le notează `note_examene`
(`itemi_rat.jsonl`, `itemi_plan.jsonl`, `itemi_c1.jsonl`, `itemi_cod.jsonl` + `generare_cod.jsonl`), identice la octet cu `construieste.py`.
`--texte` (doar context): rânduri `{"id", "text"}` scoase din parquet-ul FineWeb-2, pentru `itemi_c2.jsonl`; fiecare document e verificat la suma lui.

- **Un fișier își primește numele doar dacă e bun:** se scrie ca `<nume>.part`, suma / rândurile / octeții se compară cu `MANIFEST.json`, se
  recitește de pe disc, abia apoi se redenumește. La orice refuz `.part` se șterge (Python lasă fișierul greșit pe disc).
- **Refuză înainte de lucru:** manifest lipsă sau fără fișierul cerut, fișier care există deja, loc prea puțin pe disc, ieșirea în `/usb/raport` sau
  `/disk/raport` (de acolo `trimite` urcă tot în hub).
- **Pe ecran doar nume, numere și sume.** Un refuz al lui Python citează începutul unui enunț; aici citatul e tăiat.
- Codurile de ieșire: 0 gata, 2 cerere greșită, 3 examenul nu e bun, 4 discul.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `user/desface_examene/` | crate-ul `echipa-25/e25-note/desface_examene/`: `src/` neschimbat, fără `src/bin/` și fără `[[bin]]` din `Cargo.toml`; plus `CITESTE.md` |
| `user/src/bin/desface.rs` (nou) | programul: discul, verificările, scrierea |
| `user/Cargo.toml` | dependența |
| `user/src/programe.rs` | `desface` în lista celor care nu apar în meniu și în lansator |
| proba | trăsătura `test-desface`, `kernel/src/tests/desface.rs`, un rând în `kernel/src/main.rs` și `tests/mod.rs`, scenariul `desface`, `tools/after-desface.sh`, `tests/disk/desface/`, `tests/desface/` |

**Nu schimbă:** nucleul (în afară de probă), `kronos`, nimic din acces, criptare sau antrenare.
**Lista albă a modului automat:** `run desface` nu e pe ea (azi doar `kronos` și `kronos-calcul`), deci dintr-un `teste.txt` e refuzat. N-am atins-o: hotărăște
sesiunea OS. Până atunci merge din terminal.

## Ce am verificat aici (SIMULARE pe procesor, în cloud; nimic pe placă, nimic pe workstation)
| Proba | Rezultat |
|---|---|
| `git apply --check` pe copie curată; ambele ordini cu celelalte legări | da |
| `cargo check --release` cu toate șase aplicate: nucleul (trei feluri), programele | 0 erori; avertismente 44 / 116 / 108 și 12, ca baza |
| testele crate-ului, în hub (4 probe de aur + 266 de vectori) | trec |
| QEMU `desface`: patru examene inventate, cu și fără `--texte`; nouă refuzuri | trece; cele 6 fișiere = `construieste.py` neschimbat (Python 3.12), refuzurile nu lasă nimic pe disc, `fsck` curat |
| două stricături făcute dinadins (citatul netăiat; `.part` lăsat pe disc) | amândouă prinse de scenariu |
| QEMU cu **examenele adevărate** (disc de 300 MB, doar aici, nu în scenariu) | toate cinci fișierele cu sumele din `MANIFEST.json`, comparate și din afara OS-ului cu ale programului de pe Linux |
| durata și memoria în QEMU fără accelerare | cod 0,5 s · raționament 2,5 s · planificare 45 s · context C1 (113 MB) 14 s; cel mult 20 MiB |
| același, pe un disc de 100 MB | C1 refuzat dinainte (59 MiB liberi, cere 109); cu manifest fără `octeti`, discul se umple pe drum: refuzat, `.part` șters |
| QEMU pe o copie curată cu **toate cele șase legări**: `boot`, `lansator`, `desface`, `kronos-note-ec1`, `antrenare-pachet`, `antrenare-pachet-refa` | 6 / 6 |

Predicția, scrisă înainte: `PREDICTIE.md`.

## Ce mai trebuie probat de sesiunea OS / Laborator
1. `tools/test.sh desface lansator` pe `main`-ul în care intră. Scenariul nu e în `tests/durate-ci.txt` (aici sub un minut de QEMU).
2. O dată pe workstation, cu `examene/` din hub pe stick: cele patru comenzi, ieșirea pe `/disk` (147 MB în total). Durata acolo: necunoscută.

## Ce lipsește (doar notat)
- **C2 / C3 cu textele adevărate: neprobat.** Parquet-ul FineWeb-2 nu e în hub, iar OS-ul nu are cititor parquet; `--texte` cere textele deja scoase. Aici: doar texte inventate.
- Rularea testelor autorilor la cod (e rulare de Python, nu desfacere).
- **Notarea** (`note_examene`, `LEGARE-EXAMENE.md`) nu e legată: nu e în sarcina mea, iar acolo e deschisă întrebarea cum se despart simbolurile promptului de ale răspunsului.

## Cum se reface proba
`python3.12 -I proba/fa_proba.py <clona hub-ului> <clona OS-ului>` face examenele inventate (din `e25-note/vectori/desfacere.json`) și sumele de referință, rulând
programele Kronos neschimbate.

## Adusă la zi, 24 dec, seara (baza `b04649d1`)
**DS-1 (`e25-revizie-os`, `reparatii-5/DS-1/`) e acum în legare; nu se mai aplică separat.** **DS-2:** fișierele `.part` rămase de la o rulare tăiată se șterg înaintea
verificării locului. Scenariul `desface` are trei cazuri în plus (două căi scrise altfel spre dosarul rapoartelor; discul umplut de un `.part`). Rămâne DS-3 (doar un mesaj).

## O redenumire tăiată (R21-1 la `desface`, 25 dec, tura a noua)
**Defect găsit aici, reparat în `legare.diff`** (`user/src/bin/desface.rs`): după o pană chiar la redenumire, fișierul bun putea rămâne cu 0 octeți sau, la examenele cu două fișiere, doar unul
din două avea nume. Rularea următoare refuza de fiecare dată cu „exista deja”, ca și cum totul ar fi gata. Acum:
- un fișier **gol** sub numele bun (când manifestul cere mai mult de 0 octeți) se șterge și se face din nou;
- dacă un fișier există și altul lipsește, tot refuză (nu scrie peste nimic), dar spune: `… exista deja, iar … lipseste: nu scriu peste el; daca e dintr-o rulare oprita, sterge-l si ruleaza din nou`.
  Același mesaj apare și dacă ați făcut întâi doar C1 și apoi cereți C2 în același dosar. Când toate există, mesajul e cel vechi.

`bash proba/test_taiere/ruleaza.sh <hub> <dosar nou>` (~30 s, doar Linux): programul din `legare.diff` peste discul simulat al lui `reparatii/R15-1`, cu examenele inventate ale probei; tăiat la
fiecare schimbare (redenumirile și în stările din mijloc), a doua rulare tăiată la fel, un fișier străin, apoi până la capăt, ștergând doar ce cere mesajul.
| Cu R16-1 | codul vechi: blocat (refuză mereu, setul neîntreg) | codul nou |
|---|---|---|
| raționament, planificare, context fără texte (fiecare) | 8 din 74 | 0 din 84; toate fișierele = Python |
| cod, context cu texte (fiecare) | 52 din 223 | 0 din 242; la 43 a trebuit șters fișierul numit de mesaj |

- **Cere R16-1 în nucleu.** Cu `remove` ca azi, codul nou strică fișierul străin la 1 din 84, respectiv 2 din 242; codul vechi nu-l strica.
- Rămâne `.part` lângă fișierul bun dacă pana prinde ambele nume întregi (9 din 84, 14 din 242): nu se șterge singur.
- Scenariul QEMU `desface` are un caz nou (fișier gol sub numele bun; aceleași apeluri ca în cazul de deasupra lui). **Nerulat și necompilat pe OS.** De făcut: `tools/test.sh desface desface-parquet`.
- `desface-parquet/legare.diff` se aplică peste forma nouă (probat pe fișierul programului și pe probă).
