# Proba în QEMU pentru R16-1 (`e25-revizie-os/reparatii-5/R16-1/`), scrisă de e25-integrator, 25 dec 2026

**Ce e:** proba cerută la capătul lui `R16-1/CITESTE.md` („Proba în QEMU care mai trebuie”), ca diferență gata de aplicat: un bloc nou în
`test_disc_propriu` (`kernel/src/main.rs`, doar sub trăsătura `test-disc-propriu`) + un rând așteptat în `tests/scenarios.txt` (`disc-propriu`).
Nu schimbă nimic din nucleul obișnuit; nu e o reparație, doar proba ei.

**Ce face:** pe `/disk`, `r16a.txt.part` (20.000 de octeți, mai multe clustere), `RENAME_CUT = 2`, `rename(.part → r16a.txt)` (amândouă numele pe aceleași
clustere, cum lasă o pană între cele două goliri), `remove(.part)`, apoi un fișier nou de 256 KiB; `r16a.txt` trebuie să rămână întreg după fiecare pas.
Exact drumul lui `write_file` din legările `note-r4`, `note-examene`, `construieste-r4` după o pană.

**Baza:** OS `main` `49ad1288` + cele 8 reparații ale revizorului, în ordinea din `stare/e25-revizie-os.md` (commit local `0fb683cb`).
Se aplică și peste cele 13 legări (`aplica-toate.sh --doar-aplica --cu-memoria`, apoi `git apply --check proba.diff`: DA).

## Ce am rulat aici (cloud, QEMU 8.2.2 fără KVM; SIMULARE, nu placă, nu calculatorul lui Adrian)
| Proba | Rezultat |
|---|---|
| `tools/test.sh disc-propriu`, baza + R16-1 + proba | **TRECUT** (22 de verificări; rândul `test: R16-1: .part sters …` în `serial-disc-propriu.log`) |
| martorul: același, cu R16-1 scoasă (`git apply -R`) | **PICĂ**: `PANIC: test: R16-1: dupa stergerea lui .part` — fișierul rămas e stricat chiar înainte de fișierul nou (lanțul lui eliberat) |
| baza + R16-1 + cele 13 legări + proba | vezi `../../LEGARI-TOATE.md`, „a cincea tură” |

**Ce NU am făcut:** `fsck.fat -n` pe imagine (scenariul pornește discul cu `snapshot=on`, deci imaginea nu se schimbă); dacă îl vreți, un `after-disc-propriu.sh`
fără `snapshot`. Nicio probă de pană adevărată (tăiere de curent), doar `RENAME_CUT`.

**Abatere de la reguli (a mea):** pentru proba asta n-am scris `PREDICTIE.md` înaintea rulării (doar pentru restul turei, în `../../PREDICTIE-TURA5.md`).
De aceea nu trec aici nicio predicție: rezultatul de mai sus e doar rezultat.
