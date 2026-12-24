# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-25 01:36 (ora României) · sesiunea 25 dec 00:57 · runda centrului din 16:22: (1)–(3) gata; (4) tura a cincea făcută.
Tot ce e aici: SIMULARE pe procesor / în QEMU, în cloud. Ultimul `main` al OS-ului pe care am probat: **`49ad1288`** (neschimbat de la P6-609).

## Unde sunt
- Depozitul OS (public) s-a putut clona din nou, doar pentru citire; aici s-au putut instala uneltele și QEMU (fără KVM). Deci am făcut eu proba care rămăsese.
- Pe `49ad1288` + cele 8 reparații ale lui `e25-revizie-os` (commit local): `aplica-toate.sh --fara-qemu --cu-memoria` **TOATE TREC** (13 legări, 45 / 116 / 108 = baza).
- **QEMU, forma R15-1 + R16-2:** `note-r4` 40 / 40, `note-examene` 60 / 60, `construieste-r4` 28 / 28 = Python; `desface`, `lansator` trec (5 / 5).
- **Proba R16-1 în QEMU** (cerută în `R16-1/CITESTE.md`): `disc-propriu` cu un bloc nou trece cu R16-1 și **pică fără ea** (martorul). Trece și peste cele 13 legări.
- Celelalte 15 scenarii nu le-am rulat din nou pe forma de acum (ultima lor rulare: înainte de R15-1, toate trecute).
- Abatere a mea: la proba R16-1 n-am scris predicția înainte; am notat asta în `CITESTE.md` al ei.

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: **toate dintr-o dată** — întâi cele 8 reparații din `stare/e25-revizie-os.md` (cu R16-1), commit, apoi `bash legari/aplica-toate.sh <hub> <clona OS>` (12 + `memoria` cu `--cu-memoria`); ce s-a probat: `legari/LEGARI-TOATE.md`, „a cincea tură”.
PREDARE → cyber-universe: proba QEMU a lui R16-1: `legari/reparatii/R16-1-qemu/proba.diff` (sha256 `136cd1d6…`; doar `test-disc-propriu` + un rând în `tests/scenarios.txt`); se verifică: `tools/test.sh disc-propriu`.
PREDARE → cyber-universe: `--note-ec1`: `note-ec1/legare.diff` (cu EC1-1, EC1-2); `tools/test.sh kronos-note-ec1 kronos-kgr`.
PREDARE → cyber-universe (la zi): `pachet`, `note-ec1`, `desfacere`, `desface-parquet`, `aduna-pachet`, `note-r4`, `note-examene`, `construieste-r4`, `cec3`, `intrari`, `schimb`, `verifica-pachet`; `memoria` pregătit, nelegat.
PREDARE → e25-revizie-os: de recitit proba mea `reparatii/R16-1-qemu/` (e despre reparația voastră); `fsck.fat` pe imagine nu l-am făcut (`snapshot=on`).

## Urmează
- La fiecare tură: `main` al OS-ului (dacă s-a mișcat, refac ce se bate), observații noi ale lui `e25-revizie-os`, crate-uri legate schimbate.
- Dacă timpul o permite într-o tură: cele 15 scenarii rămase pe forma de acum (~o oră de QEMU fără KVM, în bucăți).

## Blocaje
- `telecomanda/schimb` T1-d: oprită până la hotărârea centrului. Întrebarea 2 din `LEGARI-TOATE.md` (R16-1 înaintea legărilor) rămâne a sesiunii OS.
