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

# Trecerea 3 (24 dec 2026, 11:30–11:34): `telecomanda/intrari`, `telecomanda/schimb`, `pachet`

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

# Trecerea 5 (24 dec 2026, 13:29–13:34): `desfacere` (nou), `intrari` + `schimb` aduse la zi, `pachet` legat de un commit
Predicția, scrisă înainte: `PREDICTIE-8.md` (4 / 4 DA).

## Se aplică și se compilează
Toate șase, în ordinea cec3 → intrari → schimb → note-ec1 → pachet → desfacere, pe OS `main` **`4022d32b`**: `git apply` curat; nucleul
`cargo check --release` 0 erori (44 de avertismente, ca baza), programele 0 erori. `intrari` și `schimb` se aplică doar după `cec3` (așa scrie și predarea).
**PK-1 rezolvat:** `aduce.sh` ia acum crate-ul din commitul hub-ului `8812d8c0`; suma `8e85fbef…` se potrivește (rulat).

## `desfacere` (`run desface …`) — citit tot `user/src/bin/desface.rs` și `lib.rs` al crate-ului
Bine făcut: un fișier primește numele doar după sumă, rânduri, octeți și recitire; la orice eroare `.part` se șterge; o redenumire care pică
le șterge pe cele deja redenumite. **Nicio pierdere de date găsită** (drumul erorii urmărit de două ori). Fișierele se scriu unul după altul în
toate cele patru examene (`cod.rs`, `context.rs`), deci schimbarea fișierului în `Out::write` nu taie nimic.

| # | Fișier:rând (după legare) | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| **DS-1** | `user/src/bin/desface.rs:154-157` (`goes_to_the_hub`) | Paza se uită la al doilea nume din cale așa cum e scris; nucleul rezolvă `.` și `..` (`fs/vfs.rs:79-94`). `run desface cod <EXAMEN> /usb/./raport` (sau `/disk/x/../raport`) trece de pază, iar textele examenului ajung în dosarul de unde rapoartele urcă în hub-ul public. | textele examenului în hub (o greșeală de tastare ajunge) | **sigur** (testul pe procesor + `components` citit) | `reparatii-5/DS-1/reparatie.diff` + `CITESTE.md`; test în `reparatii-5/teste/` (azi PICĂ, reparat TRECE) |
| DS-2 | `desface.rs:191-195` față de `120` | Un `.part` rămas de la o rulare tăiată (C1: 113 MB) se șterge abia în `begin`, după verificarea locului liber: pe un disc strâmt rularea următoare e refuzată „MiB liberi”, deși locul ar ajunge. | mărunt | sigur | în cuvinte: `remove` pe `<nume>.part` pentru toate numele înaintea verificării locului. |
| DS-3 | `desface.rs:280-281` | Dacă golirea dosarului de la capăt pică după redenumiri, fișierele bune rămân cu nume, dar programul spune REFUZAT (cod 4); rularea următoare refuză „există deja”. Conținutul e bun (recitit). | mărunt | sigur | în cuvinte: mesajul să spună că fișierele sunt scrise și recitite, doar golirea a picat. |
| — | `desface.rs` (lista albă) | `run desface` nu e pe lista modului automat: dintr-un `teste.txt` e refuzat. Integratorul a lăsat hotărârea sesiunii OS. | — | sigur | al sesiunii OS. |

## `intrari` + `schimb` după T2-b
Schimbarea: limita textului (64 KiB) a trecut din `telecomanda_schimb.rs` în bibliotecă (`clipboard_limit`); refuzul spune acum „prea mare, cel mult N”,
la fel pentru text și fișier. Testele bibliotecii au o probă nouă pentru o memorie de copiere mai mică. Nimic nou de semnalat. **SC-1 rămâne**
(`telecomanda_schimb.rs:169`, `let _ = fs::flush(FILES_IN)`); SC-2, IN-1 neschimbate.

PREDARE → cyber-universe: această secțiune + `reparatii-5/DS-1/` (se aplică după `desfacere/legare.diff` pe `4022d32b`).

# Trecerea 7 (24 dec 2026, 15:28–15:38): `verifica-pachet` (nou) și `note-r4` (nou)
Predicția, scrisă înainte de proba pe procesor: `PREDICTIE-9.md` (4 / 4 DA). QEMU nu e în acest mediu: proba e doar pe procesor, pe logica izolată.

## Se aplică și se compilează
Toate opt, în ordinea predării (pachet cu `aduce.sh` → cec3 → intrari → schimb → note-ec1 → desfacere → verifica-pachet → note-r4), pe OS `main`
**`4022d32b`**: `git apply` curat; `aduce.sh` ia crate-ul din commitul hub-ului `52e381e5f`, suma `ff2a2d8e…` se potrivește (rulat). Nucleul
`cargo check --release` 0 erori (44 de avertismente, ca baza); programele 0 erori, `note_r4` adăugat singur în `Cargo.lock`, fără avertismente la `note-r4`.

## `verifica-pachet` (`antrenare verifica-pachet …`) — citit tot `kernel/src/shell/antrenare_verifica_pachet.rs` (238 de rânduri)
Ce cere integratorul, punct cu punct (fiecare drum urmărit de două ori):
- **Căile:** fără argument = `antrenare_copiaza_pachet::DEST` = `antrenare_mini::PACHET_513_DIR` = `/disk/antrenare/pachet`; un nume trece prin
  `is_name` (cel mult 64 de caractere, fără `/`) și `fs::on_stick` (`/usb/antrenare/pachete/<nume>`, `/usb2/…` când OS-ul a pornit de pe disc și pe
  `/usb` nu e); `/…` = orice dosar. **Sigur.**
- **Un fișier scurt la citire oprește:** `sum` dă eroare la o citire de 0 octeți înainte de mărime, iar `?` oprește tot cu `REFUZAT: …` (nicio sumă
  greșită). La `start_head`, o citire scurtă dă „nimic”, ca `read_exact` pe Linux; apoi `sum` pe același fișier oprește oricum. **Sigur** (+ proba).
- **Antetul startului:** pe Linux se citesc dintr-o dată `min(mărime, 64 MiB)`; aici 1, 4, 16, 64 MiB până se citește antetul. `noapte::verifica`
  folosește din acel început doar `Kgr::citeste_antet` (cheile și tabelul; mărimea vine separat, din listă), deci judecata e aceeași. **Sigur.**
- **Nimic nu se scrie:** doar `fs::kind`, `list`, `size`, `read`, `read_all`. **Sigur.**
- **Memoria:** cel mult un tampon de 1 MiB + antetul (cel mult 64 MiB, doar pentru un start stricat al cărui antet nu se citește) + cele patru fișiere
  mici (fiecare cel mult 256 MiB, la un pachet adevărat ~3,5 MB). Grămada nucleului crește până la 8 GiB (`mem/heap.rs:33`). Fără problemă.

| # | Fișier:rând (după legare) | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| VP-1 | `antrenare_verifica_pachet.rs:54-55` | `antrenare verifica-pachet /` → `trim_end_matches('/')` face din cale `""` → „nu pot citi dosarul”. Nimeni nu are pachetul la rădăcină. | mărunt | sigur | în cuvinte: `"/"` rămâne `"/"`. |
| VP-2 | `:122-147` (`sum`) | Pe stick (forma cu nume), întregul start (~392–506 MB) se citește prin USB-ul OS-ului; timpul pe workstation e necunoscut (QEMU: 14,9 s pe disc). Consola stă cât citește. | lent, de știut | probabil | nimic de reparat; înaintea nopții B, rulat pe forma fără argument (de pe disc), după `copiaza-pachet`. |

**Proba pe procesor** (`reparatii-5/verificari-vp/`, `cargo run --release` = `IESIRE.txt`): `sum` și `start_head` ale legării, cu un disc fals care
dă la întâmplare mai puțini octeți decât cere și cu începutul datelor nealiniat: **2 000 / 2 000** aceiași octeți dați sumei și același număr de
nefinite ca pe tot fișierul; **2 000 / 2 000** fișiere mai scurte decât mărimea → eroare; `start_head` **73 / 73** (se oprește și la 0 octeți, cel
mult 64 MiB și cel mult mărimea, cuprinde antetul; citirea scurtă = nimic). Mărimea de 390 MB n-a intrat în proba lui `start_head` (discul fals ține
cel mult 70 MiB); limita de 64 MiB e acoperită de mărimile 64 MiB și 64 MiB + 7.

## `note-r4` (`run note-r4 noteaza|scurgeri …`) — citit tot `user/src/bin/note-r4.rs` (263 de rânduri) și `scurgeri::principal` / `text.rs` ale crate-ului
- **`leaks` = pașii lui `scurgeri::principal`, în aceeași ordine:** itemii (lipsă → `FileNotFoundError`), textele, amprentele, apoi fiecare fișier
  (lipsă / stricat), rândul de ecran după fiecare, apoi data surselor, `judeca`, fișierul, rândurile pe părți. În plus față de crate: un `.parquet` peste
  1 GiB e refuzat (cod 4) înainte de citire. La `.jsonl`, bucățile intră în căutare pe măsură ce vin (crate-ul le strânge întâi), dar la o eroare
  rularea se oprește oricum și nimic din căutare nu se mai arată. **Sigur.**
- **„Lipsă” doar la `E_NOT_FOUND`:** `read_pieces` întreabă `stat`; orice altă eroare merge la `open` / `read` și iese cu codul 4. **Sigur.**
- **`write_out` nu lasă `.part`** pe niciun drum de eroare (scriere scurtă, `sync`, recitire diferită: `.part` șters). Rămâne doar la o oprire bruscă,
  și atunci nu sub nume (NR-1). **Sigur.**
- Probabil: căile trebuie să fie absolute (`user_path`, `syscall/mod.rs:839`, nu adaugă un dosar curent); o cale relativă la `--iesire` ar da eroare de disc la `create`, înainte de orice scriere. Neprobat.

| # | Fișier:rând (după legare) | Ce se poate întâmpla | Gravitate | Cât de sigur | Reparația |
|---|---|---|---|---|---|
| NR-1 | `note-r4.rs:114-117` și `:93` | Redenumirea OS-ului refuză un nume existent (`fs/fat32.rs:1015`), deci întâi se șterge nota veche, apoi `.part` primește numele. O oprire bruscă între cele două: sub nume nu mai e nimic, iar rularea următoare șterge `.part`-ul (întreg) chiar la început. Nota se poate reface din aceleași fișiere. | mărunt (un rezultat care se reface; fereastra e foarte scurtă) | sigur (drumul urmărit de două ori + modelul: 1 din 9 locuri de tăiere) | în cuvinte: la început, dacă `<iesire>` lipsește și `<iesire>.part` există, nu-l șterge orb: îl lasă și spune pe ecran; sau o redenumire care înlocuiește (a sesiunii OS). |
| NR-2 | `user/note_r4/src/text.rs:216-224` (`pune`) | `--caractere` negativ (Python: „tot fișierul dintr-o citire”) sau foarte mare face o singură bucată din tot fișierul: un `.txt` de câțiva GB stă întreg în memorie, deși programul îl citește pe bucăți de 1 MiB. La fel ca Python, deci nu e o deosebire; doar memoria OS-ului. | mărunt | sigur | în cuvinte: refuz (cod 2) pentru `--caractere` < 0 sau peste, de ex., 256 Mi caractere, scris în `CITESTE.md`. |

**Nimic cu pierdere de date și nimic care să oprească o noapte** în aceste două legări (ele nu ating antrenarea).

PREDARE → cyber-universe: această secțiune; `verifica-pachet` și `note-r4` se pot aplica așa (VP-1, VP-2, NR-1, NR-2 mărunte). Proba:
`cargo run --release` în `reparatii-5/verificari-vp/` (= `IESIRE.txt`); în QEMU rămân cele din `CITESTE.md`-urile integratorului.

---
# Trecerea 8 — 2026-12-24 16:36–16:42 · OS `main` `fa2e17d0` · legările noi `desface-parquet` și `memoria` (hub `af3441afe`)

## Se aplică și se compilează pe `main`-ul de acum
Pe o copie curată a lui `fa2e17d0` (cu `pachet/aduce.sh` → `pachet_kronos` `ff2a2d8e…`), toate zece, în ordinea integratorului (pachet, cec3,
intrari, schimb, note-ec1, desfacere, verifica-pachet, note-r4, desface-parquet, memoria): `git apply` da la toate (doar avertismente de
spații în datele de probă). `cargo check --release`: nucleul 0 erori / 44 de avertismente (= baza), programele (`user/`) 0 erori.
P6-604 / P6-605 / P6-606 nu se bat cu nicio legare.

## `desface-parquet` (`desface context … --parquet <fișier>`) — citit tot `user/src/desface_parquet.rs` (310 rânduri) și `from_parquet` din `desface.rs`
Numerele câmpurilor Thrift verificate unul câte unul față de `parquet.thrift` public (apache/parquet-format, deschis azi): `SchemaElement`
1 / 3 / 4 / 5, `PageHeader` 1 / 2 / 3 / 5 / 7 / 8, `DataPageHeader` 1 / 2, `DictionaryPageHeader` 1 / 2, `DataPageHeaderV2` 1 / 4 / 5 / 6 / 7
(cu „comprimat” implicit adevărat), `ColumnMetaData` 3 / 4 / 5 / 7 / 9 / 11, `RowGroup` 1 / 3, `FileMetaData` 2 / 3 / 4; codurile
PLAIN 0, PLAIN_DICTIONARY 2, RLE_DICTIONARY 8, SNAPPY 1, ZSTD 6, paginile 0 / 1 / 2 / 3, BYTE_ARRAY 6. **Toate se potrivesc. Sigur.**
- **`values`:** pagina v1 = nivelurile (lungime pe 4 octeți + RLE de lățime 1, corect pentru `optional`) și valorile, comprimate împreună;
  v2 = nivelurile necomprimate în față, valorile comprimate pe `uncompressed − dl`; o valoare lipsă = `None`, valorile prezente numărate
  din niveluri; indicii din dicționar verificați (`index in afara dictionarului`). Mai multe valori decât rânduri = refuz; o pagină cu 0
  valori nu blochează bucla (ajunge la capătul bucății → eroare Thrift). Lățimea 0 a indicilor (dicționar de o valoare) e luată de `rle_hibrid`. **Sigur.**
- **`documents`:** coada `PAR1` și lungimea metadatelor verificate înainte de alocare; fiecare bucată citită doar dacă e înaintea
  metadatelor; `id`-urile întâi, textul doar la un grup cu rând cerut; potrivirea pe rând merge în ordine (rândurile vin crescător), un rând
  cerut fără text = refuz; numărul rândurilor din grupuri = cel din metadate. **Sigur.**
- **`from_parquet`:** suma întregului fișier înaintea oricărei citiri; erorile discului ținute în afara cititorului și date mai departe ca
  atare; fișierul închis pe toate drumurile. Fișierul e deschis a doua oară după sumă (nimeni altcineva nu scrie pe stick în timpul
  `desface`; sumele fiecărui document le verifică oricum `desface_examene`). **Sigur.**

| # | Fișier:rând (după legare) | Ce | Gravitate | Cât de sigur | Ce |
|---|---|---|---|---|---|
| DP-1 | `desface_parquet.rs:152-154` | Pagina v1 presupune nivelurile codate RLE (cu lungime în față). Codarea veche BIT_PACKED (4) a nivelurilor nu e citită din antet; un fișier așa ar da o eroare de niveluri, nu texte greșite. FineWeb-2 nu o folosește. | mărunt | probabil | în cuvinte: refuz cu nume dacă `definition_level_encoding` ≠ 3 (RLE). |
| DP-2 | `desface_parquet.rs:274` | Un `id` care apare de două ori în fișier dă două rânduri în `found`; ce face crate-ul cu dubluri nu e probat (la Python ar fi la fel de nedefinit). FineWeb-2 are `id`-uri unice. | mărunt | probabil | nimic acum. |

## `memoria` (`kronos --memoria <tabel>`, PREGĂTITĂ, NELEGATĂ) — citit tot `user/src/kronos_memoria.rs` (106 rânduri) și ramurile din `kronos.rs`
- **Fără steag nu se schimbă nimic:** `memory` rămâne `None` (tabelul se deschide doar cu `--memoria`), iar alegerea e `None => kgr::argmax(&logits)`,
  aceeași funcție ca înainte. `--memoria-lambda` / `-alfa` fără `--memoria` = refuz; `--memoria` cu examene, note, `--gpu`, conversație etc. = refuz. **Sigur.**
- **`pick`:** softmax în f64 față de maximul logiților, contextul = ultimii K din `seen` (textul dat + ce a ieșit: `seen.push(next)` la r. 2758),
  alegerea = primul cel mai mare (ca `kgr::argmax`, care tot primul îl ține, `kgr.rs:1912-1920`); numărătoarea „altfel decât greedy” are aceeași
  regulă la egalitate. La λ = 0 alegerea e a modelului: exp e crescătoare, iar împărțirea la sumă nu poate face egali doi logiți diferiți
  la precizia f32 → f64. **Sigur** (pentru logiți finiți; cu un logit NaN ambele drumuri aleg altceva, dar atunci modelul e stricat oricum).
- Nimic de reparat în cod. Ce rămâne e al centrului / lui Adrian, scris cinstit de integrator: tabelul citit întreg în RAM (până la ~10,7 GB),
  viteza pe Kronos, și SIM-G (la alegerea greedy memoria duce la recitare).

**Nimic cu pierdere de date și nimic care să oprească o noapte** (niciuna nu atinge antrenarea).

PREDARE → cyber-universe: trecerea 8 — `desface-parquet` se poate aplica așa (DP-1, DP-2 mărunte); `memoria` e corectă ca diff, legarea
rămâne hotărârea lui Adrian. Toate zece se aplică pe `fa2e17d0`; în QEMU rămân probele din `CITESTE.md`-urile integratorului.

## Trecerea 10 (2026-12-24 18:38) — `LEGARI-TOATE.md`, `aplica-toate.sh`, legarea nouă `aduna-pachet`, pe OS `main` = `be9219b7`
- **LG-1 (sigur, mărunt, blochează scriptul):** `aplica-toate.sh … --doar-aplica` pe o clonă curată la `be9219b7` se oprește la prima legare:
  `PICA: git apply --check pachet/legare.diff (… kernel/Cargo.lock:137)`. Cauza: P6-607 a urcat Cyber-GPU de la `253b531` la `bed4c46`,
  iar `pachet/legare.diff` are în **context** (nu în ce schimbă) rândurile cu `rev=253b531` din `Cargo.lock` și `Cargo.toml`.
  Probă aici (pe o copie, nimic scris în dosarul integratorului): cu doar acele rânduri de context schimbate în `bed4c46`, **toate zece**
  se aplică în ordine pe `be9219b7`, iar nucleul se compilează: `cargo check --release` 0 erori, 45 de avertismente (= baza `be9219b7`).
  Reparația (a integratorului): `pachet/legare.diff` refăcut pe `be9219b7` (sau `git apply -3`). Cuvintele „44 / 116 / 108” din
  `LEGARI-TOATE.md` devin 45 / … pe noua bază (nucleul simplu are acum 45 și fără legări).
- **`aduna-pachet`** (`kernel/src/shell/antrenare_aduna_pachet.rs`, 240 de rânduri, citit tot): nu scrie decât în ieșirea cerută; refuză
  ieșirea care e (sau conține, sau stă în) dosarul vechi, cel nou ori dosarul nopții `/disk/antrenare/pachet`, și o ieșire care nu e goală;
  fiecare fișier se scrie ca `<nume>.incomplet`, se recitește cu suma, abia apoi se redenumește, `SHA256SUMS` ultimul; a doua judecată se
  face de pe disc (listele, ambele sortate după nume, comparate la octet). Nimic cu pierdere de date.
  - **AP-1 (mărunt, sigur):** după o copie tăiată (oprire, eroare la mijloc), ieșirea rămâne cu fișiere + un `.incomplet`, iar aceeași
    comandă dată din nou e refuzată („exista si nu e goala”): trebuie alt dosar sau curățat de mână. Mesajul spune „copia ramane ca …”,
    dar nu spune că dosarul întreg trebuie lăsat. În cuvinte: la refuzul „nu e goală”, dacă în ea e un `.incomplet`, motivul să spună
    „copie tăiată de dinainte: alege alt dosar”.

## Trecerea 11 (2026-12-24 19:40) — `note-examene` (nouă) și `pachet` refăcută, pe `be9219b7`
- `aplica-toate.sh --doar-aplica` pe o clonă curată la `be9219b7`: **toate unsprezece se aplică** (`pachet` … `note-examene`); LG-1 închis
  (contextul `pachet/legare.diff` e acum pe `be9219b7`). `cargo check --release --bin note-examene` (în `user/`): 0 erori;
  nucleul `cargo check --release --features qemu-test`: 0 erori. QEMU nu l-am rulat aici (`tools/test.sh note-examene …` rămâne al sesiunii OS).
- **`note-examene`, al doilea cititor** (ce cere CITESTE-ul integratorului): `mark_sorted` face pașii lui `main()` din
  `examene/rationament/program/noteaza.py` în ordinea lui (manifestul, suma desfăcutului, itemii, răspunsurile cu id dublu, scurgerile, nota,
  antetul cu `excluse` = câte grupuri distincte — făcut în crate, `rationament.rs:127`, scrierea, ecranul), afară de NE-2 (răspunsurile sunt
  citite întregi înaintea verificării id-ului dublu). `mark_context`: scurgerile, sumele (`fisiere`, apoi `desfacute` doar cele care există),
  `itemi_c1` (lipsă / gol = refuz cod 2), `itemi_c2` (lipsă / fără C2-C3 = refuz, afară de `--doar-c1`), răspunsurile, verificările crate-ului;
  la `--doar-c1` `nenotate` la capăt. `write_out`: `.part` → sync → recitire → șterge vechiul → redenumire → sync pe dosar; NE-1: două drumuri
  lasă `.part` (recitirea cu eroare, redenumirea picată). Nimic cu pierdere de date: scrie doar `--iesire`.
- **Proba independentă:** `proba/fa_cazuri.py` rulat de mine pe o copie (cazurile șterse înainte) → 60 de cazuri `{0: 30, 1: 19, 2: 11}`,
  `diff -r` cu `tests/disk/note-examene/` și `tests/note-examene/` din legare: identice.

## Trecerea 12 (2026-12-24 20:45) — `construieste-r4` (nouă), pe OS `main` = `638d03c3`
- **LG-2 (sigur, mărunt, oprește scriptul):** `aplica-toate.sh … --cu-memoria --doar-aplica` pe o clonă curată la `638d03c3`:
  `PICA: git apply --check pachet/legare.diff (… kernel/Cargo.lock:137)` — ca LG-1: P6-608 a urcat Cyber-GPU de la `bed4c46` la `1951888`,
  iar contextul diferenței are rândurile vechi. Pe o copie a hub-ului (nimic scris la integrator), cu doar acele 4 rânduri de context în
  `1951888`: `aplica-toate.sh --cu-memoria --fara-qemu --fara-avertismente` = **TOATE TREC: 13 legări pe 638d03c3** (testele crate-urilor trec;
  avertismentele nu le-am comparat, QEMU nu l-am rulat). Reparația (a integratorului): `pachet/legare.diff` refăcut pe `638d03c3`.
  Fiindcă se repetă la fiecare urcare a bibliotecii: ar ajuta ca `pachet/legare.diff` să nu poarte în context rândurile cu `rev`.
- **`construieste-r4`, al doilea cititor** (`user/src/bin/construieste-r4.rs`, 165 de rânduri, citit tot), la întrebările integratorului:
  (a) o eroare a discului la citire nu e luată drept „lipsă”: **DA** — doar `stat == E_NOT_FOUND` dă „lipsă”, orice altă eroare e ținută și
  raportată cu codul 4 înaintea rezultatului crate-ului (rândurile 41, 115-127); (b) nimic scris la un refuz: **DA** — `text/` și fișierele
  se fac doar după `Ok` (134-145); (c) `write_file` nu lasă `.part`: **NU**, CR-1; (d) valori străine ale opțiunilor → 2: **DA** (105-107).
  Proba independentă `proba/fa_cazuri.py` n-am refăcut-o în trecerea asta.
  - **CR-1 (sigur, mărunt):** `write_file` lasă `.part` când recitirea dă eroare de disc (`read_opt(&part)?`, rândul 84, iese fără ștergere) —
    ca NE-1; și la redenumirea picată (91-93), **după** ce fișierul vechi a fost șters (88-90): în `D` rămâne doar `<nume>.part`. Fișierele se
    refac din PDF-uri rulând din nou, deci nimic de neînlocuit. În cuvinte: `.part` șters și pe aceste două drumuri; redenumirea peste vechi fără
    ștergerea lui înainte, dacă sistemul de fișiere o permite.
  - **CR-2 (sigur, mărunt):** mai strict decât `argparse` din `construieste.py:629-635`: `--dest=D`, prescurtările (`--de D`) și `-h` sunt primite
    de Python și refuzate aici cu 2. Nu strică nimic; de spus în `CITESTE`.
  - **CR-3 (sigur, mărunt):** `--dest ""` devine aici `/` (rândurile 111-112), la Python `Path("")` = dosarul curent.
    În cuvinte: `--dest` gol = refuz cu 2.

## Trecerea 14 (2026-12-24 22:35) — legările refăcute la 22:11, pe OS `main` = `49ad1288`
- `aplica-toate.sh <hub> <OS> --fara-qemu` pe o clonă curată la `49ad1288`: **TOATE TREC, 12 legări** (aplicare, `cargo check` 45 / 116 / 108 =
  baza, `user/` 0 erori, testele crate-urilor: codec 9, intrări 8, schimb 8, note_r4 2, note_examene 1, 0 pică). QEMU nu l-am rulat.
- **Reparațiile mele puse în legări — întregi (sigur):** PK-2 și EC1-1-2: diferența mea se aplică **invers** pe arborele cu legările (deci e
  acolo, rând cu rând); DS-1: toate cele 8 rânduri ale mele sunt în `user/src/bin/desface.rs:170-183` neschimbate (inversul nu se aplică doar
  fiindcă rândul de context `fn run(…, texts: Option<&str>)` a devenit `Option<Texts>` din `desface-parquet`).
- **DP-1:** pusă (`desface_parquet.rs:152-155`, refuz cu numele codării); `d[4 + dl..]` (158) nu poate tăia greșit, fiindcă `get(4..4+dl)` a trecut
  chiar înainte. **DS-2:** `.part` șterse înaintea verificării locului — nu pierd nimic (în `desface` numele final lipsește mereu înainte, deci
  `.part` se reface din examen). **CR-1 / NE-1 / note-r4:** `.part` nu mai rămâne pe drumurile de eroare; rămâne doar după ștergerea vechiului
  + redenumire picată, dar R15-1: rularea următoare îl șterge prima (mărunt, `RUNDA-5.md`). **CR-3, AP-1, VP-1:** citite, fără observații.
- `sync(dest)` la sfârșitul lui `construieste-r4` golește tot discul (`fs::flush` → `fs.flush()`), deci prinde și fișierele din `text/`.

## Trecerea 15 (2026-12-24 23:38) — legările de la 22:55 și `reparatii/R15-1/` (23:08), pe OS `main` = `49ad1288`
- `aplica-toate.sh <hub> <OS> --fara-qemu --cu-memoria --fara-avertismente` pe o clonă curată: **TOATE TREC, 13 legări** (testele crate-urilor
  0 pică). QEMU nu l-am rulat.
- `R15-1/reparatie.diff` peste ele: se aplică; `cargo check --release` în `user/` 0 erori, niciun avertisment în `note-r4`, `note-examene`,
  `construieste-r4` (pasul pe care `CITESTE`-ul ei îl lasă deschis). QEMU (`tools/test.sh note-r4 note-examene construieste-r4`) rămâne de rulat.
- Logica citită de două ori: corectă pentru o redenumire întreagă sau deloc. **R16-1** (`RUNDA-5.md`): pe FAT-ul OS-ului o redenumire tăiată
  lasă două nume pe aceleași date, iar `remove(&part)` de la începutul rulării următoare le eliberează — și în legările de azi, și cu R15-1.
  Reparația e în nucleu (`reparatii-5/R16-1/`), nu în legări. **R16-2** mărunt: fără fișier vechi, `.part` e acum șters la redenumirea picată.
- `.vechi` e și numele folosit de `bucati::write_safe` în nucleu; nu se ciocnesc decât dacă un program din acestea ar scrie peste un fișier ținut
  de `write_safe` (punctul de control, pachetul) — nu e cazul în legări (sigur: căile vin din `--iesire` / `--dest`).

## Trecerea 16 (2026-12-25 00:34) — legările de la 00:09 (R15-1 + R16-2 în `note-r4`, `note-examene`, `construieste-r4`), pe `49ad1288` + R16-1
- `aplica-toate.sh --fara-qemu --cu-memoria`: **TOATE TREC, 13 legări**, 45 / 116 / 108, `user/` 0 erori, 0 avertismente în cele trei programe.
- R16-2 închis (sigur); proba de pe Linux dă la mine aceleași cifre. DS-2, DP-1, AP-1, VP-1 recitite: corecte. R17-1 mărunt (`RUNDA-5.md`).

## Trecerea 18 (2026-12-25 02:30) — tura 5 a integratorului (01:35): doar note + `reparatii/R16-1-qemu/`
- Diferențele celor 13 legări neschimbate de la 00:09 (tura 5 a scris doar în `CITESTE.md` și `LEGARI-TOATE.md`).
- `R16-1-qemu/proba.diff`: se aplică pe `49ad1288` + cele opt, `cargo check --features test-disc-propriu` 0 erori, 117 avertismente = baza;
  corectă față de `R16-1/CITESTE.md` (sigur). R18-1 mărunt, opțional: lipsește ordinea inversă a ștergerii (`RUNDA-5.md`).

## Trecerea 19 (2026-12-25 03:38) — pe OS `432463b0` (P6-610) + cele șapte reparații (fără R12-1)
- Legările neschimbate de la 01:35. `aplica-toate.sh --fara-qemu --cu-memoria`: **TOATE TREC, 13 legări**, 45 / 116 / 108, `user/` 0 erori, 105 s.
- `R16-1-qemu/proba.diff` se aplică peste lanț. Nimic nou de citit.

## Trecerea 20 (2026-12-25 04:40) — al doilea cititor pentru EC1-3 (`note-ec1/legare.diff`, forma din tura 6, 03:31), pe `09b9240d`
- `legare.diff` se aplică pe `09b9240d` (un singur avertisment de spațiu la capătul unui fișier). Citite `user/src/ec1_reluare.rs` (tot) și
  drumul din `ec1.rs` (r. 240–398: proba locului, `.part`, cheia, `known` / `add` în `urmatorul` / `nati`, `flush` la capătul notelor, `rename` → `sync` → `remove`).
- **Corect (sigur, urmărit de două ori + model pe procesor, 300 / 300):** locul fiecărui rezultat (`at` = `count` cât se reia), `from` din capul fișierului,
  trunchierea la primul rezultat care nu se potrivește, rândurile rupte (`chunks_exact`), un fișier fără cap întreg (ignorat). Cache-ul motorului
  rămâne în pas cu `seen` peste rezultatele luate din jurnal (niciunul nu le atinge). O eroare a motorului nu intră în jurnal, iar răspunsul fals `0`
  de după ea e prins de suma de control la reluare (fereastra diferă). `sync` golește tot discul (`fs::flush` → `fs.flush()`), deci și numele dat de `rename`
  înainte să se șteargă jurnalul (sigur).
- **R20-1 (rezultat greșit tăcut, rar; mecanism sigur):** cheia nu are motorul: după un OS nou pe stick, același rând ia răspunsurile motorului vechi.
  Reparația: `reparatii-5/R20-1/` (amprenta surselor în `build.rs`, un rând în cheie), probată pe procesor (pică azi 0 / 50, trece 50 / 50), `cargo check` 0 erori, 12 avertismente = baza.
- **R20-2 (mărunt, sigur):** o tăiere între `rename` + `sync` și `journal.remove()` lasă `.partial`-urile pentru totdeauna: rularea următoare iese la „exista deja”
  (r. 251) înainte de `Journal::open`. Conțin răspunsuri (ca numere de simboluri). Reparația în cuvinte: la „exista deja”, un rând care spune că `.partial`-urile de
  lângă raport sunt ale rulării care l-a scris și se pot șterge (sau ștergerea lor, dacă biblioteca programelor are listarea dosarului).
- Neprobat (lipsește un test, nu e o constatare): memoria jurnalului la o reluare pe lista adevărată de 615.020 de rânduri (~80.000 de rezultate ≈ 1,3 MB în fișiere +
  ~1,3–2,6 MB în `old`, peste cei 9,5 MB ai listei, în 32 MiB). Probabil încape; o rulare reluată în QEMU cu lista mare ar spune-o.

## Trecerea 21 (2026-12-25 05:45) — `note-ec1/legare.diff` în forma turei 8 (05:11: R20-1, R20-2, `write_whole`), pe `09b9240d` + lanțul de patru
- **R20-1 intrat la octet (sigur, rulat):** rândurile `+` din `user/build.rs` și rândul cheii din `ec1.rs` = `reparatii-5/R20-1/reparatie.diff` (`diff` gol).
  **R20-2:** rândul „exista deja” numește acum `<raport>.*.partial` ca de șters — corect (jurnalul are exact forma aceasta de nume).
- **Aplicarea:** R5-1, R8-1, R8-2, R16-1, apoi `aplica-toate.sh --fara-qemu`: **TOATE TREC, 12 legări**, 45 / 116 / 108 = baza, `user/` 0 erori (12), testele crate-urilor trec,
  185 s; `memoria/legare.diff` se aplică peste (`--check`).
- **`write_whole` (citit de două ori):** `.part` vechi șters, `write_new` (golește discul la capăt), `rename`, `sync` (= tot discul). Drumul obișnuit e corect (sigur).
  Nicio cale a lui `ec1.rs` nu șterge `<x>.part` cât timp există `<x>`: la raport, „exista deja” oprește înainte; la cele 20, `write_whole` e chemat doar când lipsesc.
  Deci chiar o redenumire tăiată cu „două nume” nu pierde nimic **cu R16-1 pus întâi**.
- **R21-1 (mărunt, mecanism sigur):** redenumirea din `fat32.rs` scrie întâi numele nou **cu 0 octeți**; tăiată acolo la cele 20 → la rularea următoare cele 20 sunt
  „altele” (goale) și rămân goale pentru totdeauna. Proba integratorului nu are starea asta (redenumirea ei e dintr-o bucată); lărgită (`reparatii-5/R21-1/proba-fat32.diff`):
  azi 4.607 / 4.608 (1 gol), reparat 4.608 / 4.608. Reparația: `reparatii-5/R21-1/reparatie.diff` (5 rânduri: un fișier al celor 20 gol se șterge și se scrie din nou).
- **Întrebarea 2 a integratorului (R16-1 înaintea legărilor):** da. Fără R16-1, ramura „era gol (proba locului, taiata): sters” a raportului, după aceeași tăiere, eliberează
  lanțul pe care `.part` îl mai folosește, iar ștergerea lui `.part` de după îl eliberează a doua oară (probabil fără urmări, dacă nimeni nu scrie între cele două ștergeri).

## Trecerea 22 (2026-12-25 06:40) — tura 9 a lui `e25-integrator`, pe `767590ae`
- `note-ec1`: R21-1 intrat **la octet** (aceleași 5 rânduri ca `reparatii-5/R21-1/reparatie.diff`) — sigur.
- `desfacere`: aceeași reparație la `desface` — un nume cu 0 octeți, când manifestul cere > 0, se șterge; restul refuzului „există deja” rămâne; mesaj nou la „unul există, altul lipsește”.
  `.part`-urile vechi se șterg înainte de scriere, deci noua scriere nu se lovește de ele. Corect (probabil: citit o dată). Nimic pentru memorie, ceas, căi sau `no_std`.
- `aplica-toate.sh --fara-qemu` pe `767590ae` + lanțul de patru (cu R16-1, cum cere acum scriptul): TOATE TREC, 12 legări, 45 / 116 / 108 = baza, 123 s.
