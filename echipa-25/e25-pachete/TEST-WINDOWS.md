# Testul `w2_plin` care pica pe Windows (nota centrului 26 dec 12:50, raportul Kronos S247 de la 11:35)

Scris 26 dec 2026, 13:04. Totul e SIMULARE pe procesor (Linux, 2 nuclee, Rust 1.100.1). Ce scrie „MĂSURAT” vine din rulări.

## Pe scurt
- **Programul `w2_plin` nu are nicio vină. Testul avea o greșeală:** două teste din același fișier își puneau ieșirea **în același
  dosar temporar** și și-o citeau unul altuia. Sigur: am urmărit drumul de două ori și am făcut căderea să apară și pe Linux.
- Bucata A′ făcută cu v4 iese **aceeași** cu reparația sau fără ea: `src/bin/w2_plin.rs` nu s-a schimbat (suma
  `68a70851…`, aceeași ca în copia v4).
- Reparația: **un singur fișier**, `tests/w2_plin.rs`. Merge și pe v4, și pe ce e acum în hub (fișierul era la fel în amândouă).

## Cauza, cu rândurile (în fișierul vechi)
- Testele unui fișier rulează **în paralel, în același proces**, deci cu același număr de proces. Dosarul de ieșire era
  `w2_plin_ies_<nume>_<proces>` (rândul 66).
- `neschimbat_da_bucata_vazuta_la_octet` trece prin `imp` = „veche”, „noua” și dă `imp` ca nume (rândul 86) → dosarul `…_veche_…`.
- `reparat_lipsa_si_impartirea_veche` dă și el numele „veche” (rândul 115) → **același dosar**.
- Când cele două rulări se suprapun, primul test scrie `antrenare.txt` (100 de texte, textul W2 neschimbat, fără frază) peste al
  doilea, după ce al doilea și-a scris deja manifestul (41 schimbate). Al doilea citește deci un manifest bun și un
  `antrenare.txt` care nu e al lui: 100 de texte, **0 fraze**. Exact ce a văzut Kronos (rândurile 118 și 121 trec, 122 pică).
- Pe Windows, unde aceleași teste merg mult mai încet (~44 min la Kronos), suprapunerea e mai probabilă. Pe Linux, cu toate
  testele fișierului, n-a apărut.

## Bănuielile din raport, verificate
- **CRLF / LF:** programul citește și scrie octeți (`fs::read`, `fs::write`). `lines()` din Rust taie și `\r\n`. Nu schimbă fraza.
- **cp1252 în loc de UTF-8 la „ț”:** în Rust nu există pagină de cod: textul e citit ca octeți și verificat ca UTF-8
  (`String::from_utf8`, refuz dacă nu e). Și copia v4 avea toate sumele bune (556 / 556), deci fișierele erau octet cu octet aceleași.
- **Calea cu `\`:** căile se fac cu `PathBuf::join`, nu cu text lipit.
- Toate trei sunt excluse. „Articolele schimbate se pierd și rămâne textul W2”, cum bănuia raportul, e ce se vede: doar că
  textul nu se pierde în program, ci e citit din fișierul celuilalt test.

## Proba (MĂSURAT, Linux) — predicția e în `PREDICTIE.md`, scrisă înainte
| rulare | picate |
|---|---|
| fișierul vechi, toate testele, 200 de rulări pe un singur procesor | 0 / 200 (predicția mea, „cel puțin 1”, n-a ieșit) |
| fișierul vechi, doar cele două teste (`neschimbat reparat`), 300 de rulări | **107 / 300**; **19** dintre ele exact ca la Kronos: rândul 122, `left: 0, right: 41` |
| paza nouă cu numele vechi, toate testele, 30 de rulări | **30 / 30** (pică de fiecare dată: „numele temporar «veche» e folosit de două ori”) |
| fișierul reparat, cele două teste, 300 de rulări | 0 / 300 |
| fișierul reparat, toate testele, 100 de rulări (+ 50 pe un singur procesor) | 0 / 100 (0 / 50) |
| tot crate-ul, acum în hub | 279 trec, 0 picate, 4 sărite |
| **tot crate-ul v4** (commitul `18951c02b`) cu fișierul reparat | **237 trec, 0 picate, 4 sărite** (236 de până acum + testul nou al pazei) |

## Reparația (`tests/w2_plin.rs`)
1. **Paza:** toate numele temporare trec prin `temporar(fel, nume, coada)`. Un nume cerut a doua oară în același proces
   **oprește testul pe loc**, cu un mesaj limpede. Așa nu mai e o cursă care pică doar uneori: pică **de fiecare dată, pe orice
   sistem**. Acesta e testul cerut, care pică pe Linux când se strică la fel (vezi rândul 3 din tabel).
2. **Numele:** primul test folosește acum „la_fel_veche” și „la_fel_noua”.
3. **Testul pazei:** `paza_numelor_temporare` verifică faptul că al doilea cerut al aceluiași nume oprește testul.
4. Am verificat și celelalte 15 fișiere de teste care folosesc dosare temporare: n-am găsit alt nume dat de două teste.

## Pentru copia v4 a lui Kronos (`plan/hub_pachete_v4/`)
- Se înlocuiește **doar** `echipa-25/e25-pachete/pachet_kronos/tests/w2_plin.rs` cu fișierul din hub, de la commitul acestei
  sesiuni (`e25-pachete: testul w2_plin pe Windows …`). Celelalte 555 de fișiere rămân. Le-am verificat față de commitul v4: 552 din
  552 de fișiere de cod la fel (cele 3 din `foi/` sunt doar de citit).
- Rândul nou din `SHA256SUMS` (îl înlocuiește pe rândul 545):
  `3609c3f95eef1a18d6e3408ce364a54e256842e20f22103fe5764074f1823813  echipa-25/e25-pachete/pachet_kronos/tests/w2_plin.rs`
- Construirea bibliotecii nu se schimbă. Se recompilează doar testul.
- Un sfat de timp, nu o cerință: `cargo test --release --offline --no-fail-fast` rulează toate fișierele de teste chiar dacă unul
  pică. Așa o cădere nu le mai ascunde pe celelalte (la S247 au rămas 15 teste nerulate).
