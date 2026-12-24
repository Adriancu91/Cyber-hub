# Al doilea cititor: legările lui `e25-integrator` (24 dec 2026, trecerea 1)

**Doar citire de cod + `cargo check` + teste pe procesor, în cloud.** Nimic în depozitul OS, nimic pe placă, nimic în QEMU.
Partea de acces a Telecomenzii (cine are control, parola unică, `doar-vedere`, releul) **sărită**: e a centrului.
„Sigur” = drum urmărit de două ori; altfel „probabil”.

## Se aplică și se compilează pe `main`-ul de acum
- OS `main` s-a mișcat de la `bb77acc6` la **`d6a92c82`** (P6-601, `--mareste-16`). Pe `d6a92c82`: `git apply --check` trece pentru
  `note-ec1/legare.diff`, pentru `telecomanda/cec3/legare.diff` și pentru amândouă împreună (încercat: note-ec1, apoi cec3).
- Cu amândouă aplicate: `cargo check --release` al nucleului fără trăsături (0 erori, **44** de avertismente, ca baza) și cu
  `qemu-test,test-kronos-note-ec1` (0 erori); `cargo check --release --bin kronos` în `user/` (0 erori). Rust nightly 2026-12-23.

## `note-ec1` (`kronos --note-ec1 <dosar>`)
Ce e bine (citit): totul se refuză **înainte** de partea lungă (sumele, lista N5, fișierul de excepții, raportul existent, locul); pe
ecran doar cifre; `write_new` nu scrie peste nimic și șterge un fișier scris pe jumătate; lista de cuvinte tăiată după răspunsuri e o
mulțime mai mare decât trebuie, niciodată mai mică (`ec1_date.rs:132-162` + `n5.rs:104-160`: aceleași litere fără diacritice de ambele
părți, căutare pe orice loc din text; sigur); proba din nucleu numără cadrele de memorie la sfârșit (`tests/note_ec1.rs`).

| # | Fișier:rând (după aplicare) | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| **EC1-3** | `user/src/ec1.rs` (tot `notes`); `kernel/src/shell/auto.rs:38`, `149`, `202`, `1104-1121` | Într-o listă, ceasul de siguranță e **unul pe toată lista**, cel mult 120 min, și nimic nu-l împinge cât rulează `run kronos` (doar antrenarea, `instaleaza`, copierea pe stick, `lucrare`, `live`). Notarea scrie **totul abia la capăt**. Dacă N1 (1.500 de texte) + N2–N5 (~80.000 de simboluri generate pe procesor) + rândurile dinaintea ei trec de ceas → mașina repornește, **nu rămâne nimic** (nici N1), lista nu și-a scris raportul. Reper: cele 5 note ale lui A au ținut 6.148 s pe procesor (MĂSURAT, `DRUMUL-B.md` L7). | blocaj (o noapte pierdută) | mecanismul: **sigur**; că ține peste 120 min: **probabil** (durata e necunoscută, ca în `CITESTE.md` p. 3) | în cuvinte: prima rulare **singură într-o listă** cu `ceas 120`; în cod, cel mai mic pas: N1 scris în jurnal imediat (e deja) **și** un fișier mic de etapă după fiecare notă, ca a doua rulare să sară peste ce e gata; sau un apel de sistem care împinge ceasul (ca `push_safety_clock`) chemat din `progress`. Nu am scris diff: cere o hotărâre a sesiunii OS. |
| **EC1-1** | `user/src/ec1.rs`, capătul lui `notes` (cele 20, apoi `check_sums` și suma modelului) | Cele 20 se scriu **înaintea** verificărilor de la capăt. (a) O rulare care pică la ele (modelul schimbat pe stick, un fișier schimbat) lasă cele 20; rularea următoare găsește fișierul, „nu scrie peste el”, iar raportul ei **numește fișierul cu răspunsurile altei rulări**. (b) La fel dacă cele 20 sunt ale altei rulări cu același nume de model (de ex. un raport dus cu `--iesire` în altă parte, apoi mutat). Scenariul din legare face chiar asta (a doua rulare, `--examen-verifica`), dar acolo răspunsurile sunt aceleași. | date greșite (un tabel atribuit altui model) | **sigur** (citit de două ori + portat în test) | `reparatii-5/EC1-1-2/reparatie.diff`: verificările întâi; dacă fișierul există și e **identic**, raportul îl numește; dacă e **altul**, îl lasă și raportul nu-l numește (`douazeci` gol; răspunsurile sunt oricum în raport). Mesajul vechi rămâne început de rând, deci scenariul QEMU trece neschimbat (probabil; de rulat). |
| **EC1-2** | `user/src/ec1.rs`, `write_new(&report, b"")?; cyber_user::remove(&report);` | O tăiere de curent fix între cele două lasă un raport **gol**; orice rulare de după e refuzată „există deja” până îl șterge cineva de mână. | mărunt (blocaj până la o ștergere) | **sigur** | același diff: un raport de 0 octeți la pornire = rămășița probei locului: se șterge, cu un rând în jurnal. |
| EC1-4 | `user/src/ec1.rs`, rândul „tokenizerul din model … NU e cel al examenului” | Doar se scrie, nu oprește nimic; în scenariul legării iese chiar „NU e” și notele tot sunt la literă ca unealta (motorul folosește tokenizerul **din model**). Rândul nu spune deci dacă notele sunt comparabile. | mărunt | probabil | de hotărât cu Kronos: refuz înainte de partea lungă dacă diferă, sau rândul să spună „se folosește cel din model”. |
| EC1-5 | `user/src/ec1.rs`, `urmatorul` | După ce fereastra trece de context (512), fiecare simbol nou pornește de la gol: o fereastră întreagă de calcul pe simbol. Pe răspunsuri scurte nu contează; pe întrebări lungi + răspuns lung, mult mai lent. | lent | probabil | de măsurat la prima rulare (rândurile de progres la 100). |

**Teste care lipsesc (în cuvinte):** (1) o rulare tăiată în mijloc, apoi a doua: ce rămâne pe disc (EC1-1, EC1-2); (2) cele 20 rămase
de la o rulare cu **alte** răspunsuri; (3) proba duratei pe un model cât #513 (ca `kronos-note-mare`, cu `-m 2G`), ca să se știe dacă
încape în 120 min; (4) `tests/durate-ci.txt` (îl notează și integratorul).

## `telecomanda/cec3` (codorul ecranului)
Citit doar: `telecomanda/codec/` (lib, encode, tile, decode) și partea de cadre din `kernel/src/net/telecomanda_cadre.rs` (memorie, ceas,
`no_std`). Ce ține de acces nu l-am citit.
- `no_std` + `alloc`, `forbid(unsafe_code)`, fără dependențe (sigur, `lib.rs`, `Cargo.toml`).
- Memoria: o copie a ecranului în codor (`Encoder::new`: `w × h × 4` = 8,3 MB la 1920 × 1080), refăcută doar la altă mărime a ecranului;
  plus un `Vec` de ieșire cât un cadru (la `ritm … 0` = fără limită, un cadru întreg). Mărginit de `MAX_SIDE`. Nimic care crește în timp (probabil).
- Ceasul: frâna (2 cadre neconfirmate), perioada niciodată sub pragul OS-ului (`period` = max), închidere după 30 s fără niciun rând.
- **TC-1 (probabil, mărunt):** pagina trebuie să trimită `viu` la 10 s; browserele încetinesc mult temporizatoarele filelor ascunse
  (după câteva minute, cel mult o dată pe minut). O pagină lăsată în fundal ar fi închisă de OS după 30 s. Ține de pagină, nu de OS: de
  probat la pasul 2 din `CITESTE.md` (pagina în fundal 10 minute). Dacă se confirmă: `viu` trimis și la fiecare cadru primit (`primit`
  ține deja `heard` la zi, deci ajunge ca pagina să confirme cadrele).
- Teste care lipsesc: mărimea ecranului schimbată în mijlocul sesiunii (codorul refăcut, numărul cadrelor de la 0 — pagina trebuie să
  accepte); `ritm` cu numere foarte mari.

PREDARE → cyber-universe: acest fișier + `reparatii-5/EC1-1-2/` (se aplică după `note-ec1/legare.diff`; `git apply --check` trece pe `d6a92c82` + legare).

# Trecerea 3 (24 dec 2026, 11:30–11:50): `telecomanda/intrari`, `telecomanda/schimb`, `pachet`

**Doar citire de cod + `cargo check` + teste pe procesor, în cloud; nimic în QEMU.** Ce ține de acces (poarta controlului, cine poate
trimite rândurile, numele care arată a cheie) **sărit**. Predicția: `PREDICTIE-6.md`.

## Se aplică și se compilează
- Pe OS `main` **`d6a92c82`** (neschimbat), în ordinea `cec3` → `intrari` → `schimb` → `pachet` → `note-ec1`: `git apply --check` trece
  la fiecare. Cu toate cinci + crate-ul `pachet_kronos`: `cargo check --release` al nucleului **0 erori, 44 de avertismente** (ca baza).
- `cargo test --release`: `telecomanda/intrari` 8 / 8, `telecomanda/schimb` 7 / 7. Rust nightly 2026-12-23.

| # | Fișier:rând (după aplicare) | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| **PK-1** | `legari/pachet/aduce.sh` + `SUMA.txt` | Legarea e făcută pe `pachet_kronos` din hub-ul de la `c76ae3783` (09:22). `e25-pachete` l-a schimbat apoi (10:17–10:43: a2, discuții, bpe). Pe hub-ul de azi `aduce.sh` **refuză** („are alta suma … opresc”): sesiunea OS nu poate aplica pasul 3 cum scrie în predare. | blocaj (al predării) | **sigur** (rulat: suma azi `8e85fbef…`, așteptată `5749ddcf…` = cea de la `c76ae3783`) | în cuvinte: crate-ul se ia din commitul hub-ului `c76ae3783` (`git -C <hub> worktree add --detach <loc> c76ae3783`, apoi `aduce.sh <loc> <os>`: trece, încercat). Sau integratorul reface `SUMA.txt` pe crate-ul nou. Încercat și asta: cu crate-ul de azi, nucleul + `pachet-refa` se compilează (0 erori, 44); dacă trage aceleași ferestre, doar proba QEMU `antrenare-pachet-refa` o spune. |
| **PK-2** | `kernel/src/shell/antrenare_pachet_refa.rs:82` | `&want[..want.len().min(12)]` taie textul după octetul 12. Dacă `date.harta.sha256` din rețetă nu e hex (o rețetă stricată sau scrisă de altă unealtă) și are o literă de 2 octeți peste octeții 11–12 (de ex. `ș`), nucleul **intră în panică** în loc să scrie `REFUZAT`; într-o listă, ca la Z7-3, se pierde lista. | mărunt (cere o rețetă stricată) | **sigur** (regula limbii; portat în test) | `reparatii-5/PK-2/reparatie.diff`: `want.get(..12).unwrap_or(want)`. Compilează (44). Test: `reparatii-5/teste` (azi pică, reparat trece). |
| SC-1 | `kernel/src/net/telecomanda_schimb.rs:165-171` (`keep`) | `GTA` (fișier pus) pleacă spre pagină și când golirea discului (`fs::flush`) a dat eroare (rezultatul e aruncat). Pe stick scos sau stricat în acel moment, pagina crede că fișierul e pe disc. La fel la `primeste` de azi (`telecomanda.rs:1078`). | mărunt | probabil | în cuvinte: golirea intră în `done`; la eroare, `NUA … nu am putut goli discul` (fișierul rămâne sub nume, pagina știe că nu e sigur). Hotărârea e a sesiunii OS (schimbă ce vede pagina). |
| SC-2 | `telecomanda_schimb.rs:159-161` + `drivers/usb/storage.rs:437` (Z1-1, încă neaplicat) | În probă fișierele merg în `/disk/primite`; pe placă în **`/usb/primite`**, stick-ul. Acolo scrierea iese tot câte 4 KiB pe comandă (Z1-1), plus FAT-ul de 2 ori + FSInfo + intrarea la fiecare bloc (Z1-3). Un bloc de 256 KiB ≈ 64 de comenzi ≈ 0,7 s cât bucla telecomenzii stă (fără cadre); 20 MB ≈ 1 min, 64 MiB ≈ 3 min; la fiecare fișier și `space` pe tot FAT-ul (Z1-6, ~1,6 s pe 64 GB). | lent | probabil (CALCUL din cifrele Z1-1, nemăsurat) | nimic nou: Z1-1 (scrieri mari) ar tăia de ~16 ori. Proba QEMU: `telecomanda-schimb` cu `FILES_IN` pe un disc de stick cu limită de comenzi (`throttling.iops-total=100`), ca la Z1-1. |
| IN-1 | `kernel/src/net/telecomanda_intrari.rs` (`Event::Text`) + `telecomanda.rs:1209` | Un rând `t` lung (până la 16 KiB) se scrie literă cu literă; când coada tastaturii (60) e plină și programul nu mai ia taste 1 s, rândul se oprește la jumătate: o parte din text e scrisă, restul nu, pagina primește „coada tastaturii e plina” fără să știe cât a intrat. Cât așteaptă, bucla telecomenzii stă. | mărunt | probabil | în cuvinte: mesajul să spună câte litere au intrat (pagina poate relua de acolo); sau `t` peste ~60 de litere trimis pe drumul memoriei de copiere (`pune … text`). |

**Bine făcut (citit):** `schimb` scrie fișierul în blocuri de 256 KiB sub `telecomanda.part`, verifică locul (mărime + 16 MiB) înainte,
redenumește doar spre un nume liber (`free_name`, iar FAT-ul refuză oricum un nume luat, `fat32.rs:1014`), golește discul, abia apoi
`GTA`; orice eșec (scriere scurtă, sumă, redenumire) șterge `.part`; ce rămâne după o pană se șterge la primul rând al sesiunii
următoare; memoria e mărginită (un bloc la venit, un bloc la plecat). `intrari`: `release` la `Drop`, la `sus`, la `vedere`, la capăt;
tastele pe care OS-ul nu le are se refuză cu numele lor. `pachet-refa`: doar citire, `no_std`, fără `unsafe`, fără dependențe; memoria
cât `ferestre.bin` de câteva ori (MB), în regulă (probabil).
**De știut (nu e greșeală de cod):** `pachet_kronos/Cargo.toml` scrie `license = "MIT"`, iar codul OS-ului e proprietar (D-015):
hotărârea e a centrului / sesiunii OS.
**Teste care lipsesc (în cuvinte):** `schimb` pe stick-ul FAT32 din QEMU cu limită de comenzi (SC-2); golirea care pică (SC-1);
un `t` de 1 000 de litere fără program care să le ia (IN-1); `pachet-refa` cu o rețetă cu suma hărții stricată (PK-2).

PREDARE → cyber-universe: această secțiune + `reparatii-5/PK-2/` (se aplică după `pachet/legare.diff` pe `d6a92c82`); PK-1 înaintea pasului 3.
