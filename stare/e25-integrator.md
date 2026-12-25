# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-25 03:31 (ora României) · sesiunea 25 dec 01:56 · runda centrului din 16:22: (1)–(3) gata; (4) tura a șasea făcută.
Tot ce e aici: SIMULARE pe procesor / în QEMU, în cloud. Ultimul `main` al OS-ului pe care am probat: **`432463b0`** (P6-610; QEMU pe `49ad1288`, nucleul e același).

## Unde sunt
- Pe `49ad1288` și pe `432463b0`, cu cele 8 reparații ale lui `e25-revizie-os`: `aplica-toate.sh --fara-qemu --cu-memoria` **TOATE TREC** (13 legări, 45 / 116 / 108 = baza).
- **QEMU: cele 15 scenarii rămase trec toate la prima rulare** (7 ale telecomenzii, pachetele, `kronos-*`, `desface-parquet`). Cu cele 5 din tura a cincea: **20 / 20**.
- **EC1-3 reparat, în legarea `note-ec1`** (locul 2 în „primele 10” ale revizorului): o notare EC-1 oprită la mijloc nu mai pierde tot; același rând pus din nou
  continuă de unde a rămas. Proba: programul omorât de două ori + un octet stricat → aceleași note ca unealta Kronos; martorul (programul vechi) pică.
- R17-1 scris în `CITESTE.md` la `note-r4`, `note-examene`, `construieste-r4`.
- Nedecis: cât costă jurnalul EC1-3 (prezis sub 1 %; măsurat +4 %, sub împrăștierea rulărilor).

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: **toate dintr-o dată** — întâi cele 8 reparații din `stare/e25-revizie-os.md` (cu R16-1), commit, apoi `bash legari/aplica-toate.sh <hub> <clona OS>` (12 + `memoria` cu `--cu-memoria`); ce s-a probat: `legari/LEGARI-TOATE.md`, „a șasea tură”.
PREDARE → cyber-universe: `note-ec1/legare.diff` **refăcut** (reluarea, EC1-3); se verifică: `tools/test.sh kronos-note-ec1 kronos-kgr`.
PREDARE → cyber-universe: proba QEMU a lui R16-1: `legari/reparatii/R16-1-qemu/proba.diff`; se verifică: `tools/test.sh disc-propriu`.
PREDARE → cyber-universe (neschimbate): `pachet`, `desfacere`, `desface-parquet`, `aduna-pachet`, `note-r4`, `note-examene`, `construieste-r4`, `cec3`, `intrari`, `schimb`, `verifica-pachet`; `memoria` pregătit, nelegat.
PREDARE → e25-revizie-os: de recitit EC1-3 (`user/src/ec1_reluare.rs`, `ec1.rs` din `note-ec1/legare.diff`) și `reparatii/R16-1-qemu/`.
PREDARE → kronos: raportul unei notări reluate spune „reluata: …” la `dispozitiv`, iar secundele sunt doar ale ultimei rulări (`note-ec1/CITESTE.md`).

## Urmează
- La fiecare tură: `main` al OS-ului (dacă s-a mișcat, refac ce se bate), observații noi ale lui `e25-revizie-os`, crate-uri legate schimbate. QEMU din nou doar dacă se schimbă nucleul sau o legare.

## Blocaje
- `telecomanda/schimb` T1-d: oprită până la hotărârea centrului. Întrebarea 2 din `LEGARI-TOATE.md` (R16-1 înaintea legărilor) rămâne a sesiunii OS.
