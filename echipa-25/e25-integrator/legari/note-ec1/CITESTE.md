# Legarea notelor EC-1 (N1–N5) în OS — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** `legare.diff` e gata de aplicat; sesiunea OS hotărăște.

- **Baza:** `Adriancu91/cyber-universe` `main` la **`bb77acc6`**. Se aplică din rădăcina depozitului: `git apply legare.diff`.
- **Comanda nouă:** `kronos --model <model.kgr> --note-ec1 <dosar> [--iesire <raport.json>]` (în `teste.txt`: `run kronos --model … --note-ec1 …`).
  Dă N1–N5 pe procesor, scrie raportul JSON în forma uneltei Kronos și fișierul celor 20 de răspunsuri.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `user/note_ec1/` | crate-ul `echipa-25/e25-note/note_ec1/`, **sursele neschimbate** (fără teste: vectorii, 1,1 MB, rămân în hub) |
| `user/src/ec1.rs` | comanda: sumele, ordinea notelor, puntea spre `kgr.rs` / `bpe.rs`, scrierea fișierelor |
| `user/src/ec1_date.rs` | citirea fișierelor de examen cu `cyber_json`; tăierea listei de cuvinte (mai jos) |
| `user/src/bin/kronos.rs` | +26 de rânduri: cele două argumente și chemarea |
| `user/Cargo.toml`, `user/Cargo.lock`, `office/kgb-proba/Cargo.lock` | dependența nouă |
| proba | scenariul `kronos-note-ec1`, `kernel/src/tests/note_ec1.rs`, `tools/after-kronos-note-ec1.sh`, date fără sens în `tests/disk/note-ec1/` și `tests/note-ec1/` |

**Nu schimbă:** motorul, tokenizerul, `--examen`, `--note-kronos`, niciun fișier al antrenării, nimic din acces sau criptare.

## Ce trebuie să fie în `<dosar>`
Aceleași căi ca în proiectul Kronos: `docs/conversatie/ec1/MANIFEST.json`, cele 6 fișiere numite în el și
`date/conversatie/cuvinte_ro.txt` (lista N5, care nu e în manifest). **Textele de examen nu sunt în hub și nici în diferență.**

## Cum se poartă
- **Refuză înainte de lucru:** un fișier lipsă sau cu altă sumă; altă listă de cuvinte decât cea publicată de Kronos (`9527ff0c…`);
  `exceptii_ortografie.txt` prezent (la Kronos n-a existat niciodată, N5 n-ar mai fi comparabil); raportul există deja; locul nu se poate scrie.
  O listă de probă merge doar cu `cuvinte_ro.txt.sha256` lângă ea, iar rândul din jurnal o spune.
- **La capăt** verifică din nou sumele și suma modelului, ca unealta.
- **Pe ecran și în jurnal apar doar cifre**, niciodată întrebări, chei sau răspunsuri. **Raportul JSON și cele 20 le conțin**: rămân pe
  stick / disc, nu se urcă în hub.
- **Ce urcă singur în hub (nota centrului, 24 dec 09:34):** un raport care pleacă de la sine în `rezultate/os-automat/` (`trimite`, lista automată)
  poartă **doar cifrele**: N1–N5, numărătorile, sumele SHA-256 (modelului, fișierelor de examen, raportului). **Fără întrebări și fără răspunsuri.**
  Raportul JSON întreg și cele 20 rămân doar pe stick / disc, unde le ia Kronos. De aceea: `--iesire` / `<dosar>` **nu** în `/usb/raport/`
  (de acolo `trimite` urcă tot); diferența de acum nu scrie nimic acolo singură.
- Numele modelului în raport = numele fișierului `.kgr` (unealta din Windows pune numărul experimentului).
- Cheile și valorile se refolosesc de la un simbol la altul; cu `--examen-verifica` fiecare simbol pornește de la gol, exact ca unealta (mai lent).

## De ce se taie lista de cuvinte
Lista adevărată are 615.020 de rânduri; ca mulțime în memorie nu încape în cei 32 MiB ai programului. **Am rulat și fără tăiere: programul
cade** (`memory allocation of 16777216 bytes … failed`). Se păstrează doar rândurile al căror cuvânt, fără diacritice, apare undeva în
răspunsuri: un rând în plus nu strică, unul în minus nu se poate. Regulile notei rămân toate în crate.

## Ce am verificat aici (SIMULARE pe procesor, în cloud; nimic pe placă, nimic pe workstation)
| Proba | Rezultat |
|---|---|
| `git apply --check` pe baza curată; copia aplicată = copia de lucru | da |
| `cargo check --release`: nucleul (fără trăsături / `qemu-test` / `qemu-test,test-gpu-sim`), programele | 0 erori; avertismente 44 / 116 / 108 și 12, ca baza |
| `cargo test` al crate-ului, în hub | 15 / 15 |
| QEMU `kronos-note-ec1` (imaginea construită cu `tools/test.sh`, 2 procesoare) | trece; N2, N3, N4, N5, fiecare răspuns și cele 20 = **la literă** ce scrie unealta Kronos neschimbată (Python 3.12, PyTorch pe procesor) pe același model mic; N1: abatere cel mult 2,5e-7 biți pe octet (prag 1e-5). La fel cu `--examen-verifica` |
| QEMU `kronos-kgr`, `kronos-kgr-1` (ce era înainte) | trec |
| QEMU cu o listă de 615.020 de rânduri făcută de program (9,5 MB) și tokenizerul modelului, doar aici, nu în scenariu | aceleași note ca unealta |
| Lista tăiată față de lista întreagă, 6.000 de note pe texte la întâmplare (`proba/test_lista/`) | toate egale |

Modelul mic e `tests/kronos/mic_q8_0.kgr` (greutăți la întâmplare), textele sunt silabe fără sens: proba spune că **potrivirea** e bună, nu cât
de bun e un model. Predicția, scrisă înainte: `PREDICTIE.md`.

## Ce mai trebuie probat de sesiunea OS / Laborator
1. `tools/test.sh kronos-note-ec1` pe `main`-ul în care intră.
2. **Pe un model adevărat, o dată:** același `.kgr` notat aici și de unealta din Windows (`kgr1_in_model_pt.py`, apoi `examen_ec1.py noteaza`):
   N2–N5 egale, N1 la ≤ 1e-5. Un model Q8_0 se compară doar cu el însuși desfăcut, nu cu modelul F32 din care vine.
3. **Durata pe workstation: necunoscută.** Sunt 1.500 de texte la N1 și până la ~80.000 de simboluri scrise la N2–N5. Prima dată fără
   `ceas` strâns; comanda scrie cât a ajuns la fiecare 100 de răspunsuri.
4. Scenariul nu e trecut în `tests/durate-ci.txt` (aici: ~3 minute de QEMU fără accelerare).

## Cum se reface proba
`proba/fa_proba.py <clona Kronos> <model.kgr> <ieșire>` (Python 3.12 + torch pe procesor) face dosarul fără sens și referința, rulând codul
Kronos neschimbat. Kronos citit la `e15cd018`.

## Adusă la zi, 24 dec, seara (baza `b04649d1`)
**EC1-1 și EC1-2 (`e25-revizie-os`, `reparatii-5/EC1-1-2/`) sunt acum în legare; nu se mai aplică separat.** Verificările de la capăt se fac înaintea scrierii celor
20; dacă fișierul celor 20 există și e altul, rămâne neatins și raportul nu-l numește; un raport gol rămas de la proba locului se șterge. Scenariul
`kronos-note-ec1` are două cazuri în plus (raport gol la pornire; cele 20 ale altei rulări). Rămân ale sesiunii OS / Kronos: EC1-3 (ceasul listei), EC1-4, EC1-5.
