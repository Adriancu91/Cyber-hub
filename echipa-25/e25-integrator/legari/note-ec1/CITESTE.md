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
`kronos-note-ec1` are două cazuri în plus (raport gol la pornire; cele 20 ale altei rulări). Rămân ale sesiunii OS / Kronos: EC1-4, EC1-5 (EC1-3: mai jos).

## Rularea oprită se reia (EC1-3, 25 dec, baza `49ad1288` + reparațiile revizorului)
**De ce:** raportul se scrie abia la capăt, iar notarea poate ține ore pe procesor. Ceasul listei sau o pană de curent pierdea tot, și N1.

**Ce face acum:** lângă raport stă un jurnal, `<raport>.<8 hex>-<n>.partial`: fiecare rezultat al motorului (simbolul ales sau suma N1), 16 octeți, scris
pe disc la 30 de secunde și la capătul fiecărei note. A doua rulare **cu aceeași comandă** ia rezultatele de acolo și calculează doar ce lipsește.
- Regulile notelor (crate-ul `note_ec1`) și forma raportului: neschimbate. Doar textul `dispozitiv` spune „reluata: N rezultate …”; secundele sunt ale ultimei rulări.
- Jurnalul e bun doar pentru aceleași sume (model, manifest, lista de cuvinte) și același fel de rulare (`--examen-verifica` sau nu); altfel nu e văzut.
- Fiecare rezultat are o sumă de control peste întrebare și răspuns. La primul care nu se potrivește, de acolo se calculează din nou.
- Fiecare rulare scrie fișierul ei; pe cele vechi nu le schimbă. După raport se șterg toate. Dacă discul se umple, notele merg mai departe fără jurnal.
- Raportul se scrie ca `.part` și primește numele abia întreg: înainte, o pană chiar atunci lăsa un raport tăiat, pe care rularea următoare îl refuza ca „există deja”.
- **Jurnalul conține răspunsuri** (ca numere de simboluri): rămâne pe stick / disc, ca raportul; nu se urcă în hub.

**Ce NU face:** nu împinge ceasul listei (`ceas`, cel mult 120 min) și nu repune singur rândul în listă. Dacă ceasul taie notarea, puneți **același rând** în lista
următoare. De versiunea
motorului știe acum (R20-1, mai jos): după un OS cu alte programe, notarea pornește de la capăt, nu amestecă.

| Proba (QEMU, fără KVM) | Rezultat |
|---|---|
| `kronos-note-ec1`: program omorât după N1, apoi din nou la mijlocul lui N2; un octet stricat în al doilea jurnal; un `.part` tăiat pus dinadins; apoi lăsat până la capăt | **trece** (27 de verificări, 637 s). Reluarea a luat N1 în 0,0 s, a oprit la rezultatul stricat (al 19-lea din 958), raportul = unealta Kronos la literă, N1 abatere 2,46e-7; niciun `.partial` / `.part` rămas; cadrele memoriei înapoi; `fsck` curat |
| aceleași note, rulările neîntrerupte | ca înainte |
| martorul: proba nouă cu programul vechi | **pică**: `PANIC: note-ec1: a ajuns la capat fara 1 fisiere de jurnal` |

Proba nouă a trecut de două ori (a doua oară pe diferența finală), martorul a picat de două ori. Cât costă jurnalul: nedecis, cel mult câteva procente (+4 % în medie, sub
împrăștierea rulărilor din QEMU); cifrele în predicție.

Neprobat: o pană adevărată de curent (în QEMU programul e omorât, discul nu), un disc plin, durata pe workstation. Scenariul are acum `timeout=1200`.
Predicția: `PREDICTIE-EC1-3.md`. **Pentru `e25-revizie-os`:** de recitit `user/src/ec1_reluare.rs` și cele câteva rânduri din `ec1.rs`.

## Motorul în cheia jurnalului, cele 20 scrise întregi (R20-1, R20-2, 25 dec, tura a opta)
Diferența din dosar conține acum și reparația `e25-revizie-os/reparatii-5/R20-1/`: **nu se mai aplică separat** (s-ar bate).
- **R20-1:** `user/build.rs` face o amprentă a surselor programelor și a lui `Cargo.lock`, iar jurnalul o are în cheie. Reluarea pe un OS cu altă amprentă
  calculează tot din nou. Preț: orice schimbare într-un program din `user/src/` strică reluarea, nu doar una a motorului.
- **R20-2:** la „exista deja”, rândul spune că `<raport>.*.partial`, dacă au rămas, nu mai folosesc și se pot șterge. Nu le șterge singur. **După R20-1 pot rămâne mai des**:
  jurnalul altui motor nu mai e văzut, deci nici șters. Conțin răspunsuri: nu se urcă în hub.
- **Găsit de proba nouă, reparat:** o pană chiar cât se scria fișierul celor 20 îl lăsa rupt sau gol; rularea reluată îl lua drept „al altei rulări”, îl păstra așa, iar
  raportul nu mai numea cele 20. Acum și ele se scriu ca `.part` și primesc numele abia întregi, ca raportul (`write_whole`).

**Proba** (`proba/test_reluare/`, `bash ruleaza.sh <dosar gol>`, ~2 minute, doar Linux): `ec1.rs`, `ec1_date.rs`, `ec1_reluare.rs` și `note_ec1` luate din `legare.diff`,
neschimbate, peste un disc în memorie care pierde curentul la o schimbare aleasă și un motor inventat. SIMULARE pe procesor; din OS nu rulează nimic.

| Proba | Rezultat |
|---|---|
| tăiat la fiecare din cele 640 de schimbări pe disc (cu `--examen-verifica`: la fiecare a cincea), de câte 6 ori; unele tăiate de mai multe ori, unele cu un bit întors în jurnal | **4.608 / 4.608** rapoarte și fișiere ale celor 20 = rularea neîntreruptă. Înainte de `write_whole`: 4.574 / 4.596 |
| 633 de discuri tăiate, reluate cu același motor | 633 / 633, 630 cu rezultate din jurnal |
| aceleași, cu alt motor și aceeași amprentă (= cheia veche; martorul) | doar 3 / 633 sunt notele motorului nou: **pică**, cum trebuie |
| aceleași, cu alt motor și altă amprentă (R20-1) | 633 / 633 notele motorului nou, 0 din jurnalul vechi. La 4, cele 20 erau scrise deja de motorul vechi: păstrate, raportul nu le numește |
| tăiat după ce raportul avea nume | 36 de cazuri: raportul întreg, a doua rulare iese cu 2; la 29 rămăseseră `.partial` |
| amprenta din `user/build.rs`, pe un dosar mic | se schimbă la un rând nou în `kgr.rs`, la un fișier nou și la altă versiune a unei dependențe; revine la fel când sursa revine |

**Neprobat pe forma de acum:** `git apply` pe OS, `cargo check` al `user/` și QEMU — tura asta nu a folosit depozitul OS. R20-1 singur are `cargo check` la `e25-revizie-os`;
R20-2 și `write_whole` au fost compilate doar pe Linux, peste înlocuitori. **De făcut de sesiunea OS:** `tools/test.sh kronos-note-ec1`. Predicția: `PREDICTIE-R20.md`.

## Cele 20 goale după o redenumire tăiată (R21-1, 25 dec, tura a noua)
Pe FAT-ul OS-ului o redenumire tăiată poate lăsa numele nou **cu 0 octeți** (găsit de `e25-revizie-os`, trecerea 21). La cele 20, rularea următoare îl lua drept „ale altei rulări” și îl
lăsa gol pentru totdeauna. Reparația lui (`reparatii-5/R21-1/reparatie.diff`, 5 rânduri în `ec1.rs`) e acum în legare, neschimbată: **nu se mai aplică separat**.

Proba `test_reluare` are acum un disc ca un FAT (două nume pot arăta spre aceleași date, datele eliberate sunt luate de fișierul următor) și doi pași noi în `ruleaza.sh`:
| Proba (SIMULARE, Linux) | cu R21-1 | fără R21-1 (martorul) |
|---|---|---|
| 1b: tăiat la fiecare schimbare, redenumirile în cele patru stări ale FAT-ului, cu R16-1 | raport + cele 20 bune: 4.608 / 4.608 | la revizor: 4.607 / 4.608 |
| 1c: cele două redenumiri tăiate în fiecare stare, apoi încă o tăiere oriunde, un fișier străin între rulări, cu R16-1 | **288 / 288** | 222 / 260, cele 20 goale la 38 |
| 1c, cu `remove` ca azi (fără R16-1) | 268 / 288: datele unui fișier stricate la 20 | 206 / 260 |
| 1, 2–5 (ce era dinainte) | la fel ca în tura a opta | — |

- **R16-1 e obligatoriu înainte** (rândul al treilea). `aplica-toate.sh` se oprește acum fără el.
- **Rămâne:** o tăiere când ambele nume sunt întregi lasă `<raport>.part` sau `<cele 20>.part` lângă fișierul bun (45 din 288; la 1b: 8 din 4.608). Nu le șterg: fără R16-1 ștergerea ar lua și datele
  fișierului bun. Nici de mână nu se șterg pe un OS fără R16-1. Conțin răspunsuri, ca raportul.
- **Neprobat:** aplicarea pe OS, `cargo check` și QEMU pe forma turei 9 (cu `reparatie.diff` pusă peste legare, revizorul a avut 0 erori la `cargo check`; textul din `ec1.rs` e același).
