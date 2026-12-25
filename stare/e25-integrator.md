# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-25 04:26 (ora României) · sesiunea 25 dec 03:55 · runda centrului din 16:22: (1)–(3) gata; (4) tura a șaptea făcută.
Tot ce e aici: SIMULARE pe procesor / în QEMU, în cloud. Ultimul `main` al OS-ului pe care am probat: **`09b9240d`** (P6-611 + documente).

## Unde sunt
- **P6-611 a pus în `main` R10-1, R10-3, R14-1 ale revizorului**: `432463b0` + cele trei = `09b9240d` la octet (`gpu_i14.rs`). Din lanț rămân **patru**: R5-1, R8-1, R8-2, R16-1.
- Pe `09b9240d` + cele patru: `aplica-toate.sh --fara-qemu --cu-memoria` **TOATE TREC** (13 legări, 45 / 116 / 108 = baza, 184 s).
- QEMU pe aceeași copie: `lansator`, `desface`, `kronos-note-ec1` (cu reluarea EC1-3) **3 / 3 trec**. Celelalte 17 au trecut în turele 5–6 pe `49ad1288`; P6-611 nu atinge nimic din ce ating legările.
- Legările: neschimbate de la 03:31. `telecomanda/schimb` din hub e acum forma T1-d (suma `12f5403f…`): legarea rămâne pe forma dinainte (`4e70b6a1…`), cum a cerut centrul.
- Nedecis: cât costă jurnalul EC1-3 (prezis sub 1 %; măsurat +4 %, sub împrăștierea rulărilor).

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: **pe `09b9240d`, toate dintr-o dată** — întâi R5-1, R8-1, R8-2, R16-1 din `e25-revizie-os/reparatii-5/` (R10-1, R10-3, R14-1 **nu**: sunt în `main`), commit, apoi `bash legari/aplica-toate.sh <hub> <clona OS>` (12 + `memoria` cu `--cu-memoria`); ce s-a probat: `legari/LEGARI-TOATE.md`, „a șaptea tură”.
PREDARE → cyber-universe: `note-ec1/legare.diff` (reluarea, EC1-3); se verifică: `tools/test.sh kronos-note-ec1 kronos-kgr`.
PREDARE → cyber-universe: proba QEMU a lui R16-1: `legari/reparatii/R16-1-qemu/proba.diff`; se verifică: `tools/test.sh disc-propriu`.
PREDARE → cyber-universe (neschimbate): `pachet`, `desfacere`, `desface-parquet`, `aduna-pachet`, `note-r4`, `note-examene`, `construieste-r4`, `cec3`, `intrari`, `schimb`, `verifica-pachet`; `memoria` pregătit, nelegat.
PREDARE → e25-revizie-os: de recitit EC1-3 (`user/src/ec1_reluare.rs`, `ec1.rs` din `note-ec1/legare.diff`) și `reparatii/R16-1-qemu/`; lanțul de patru pe `09b9240d` probat cu `aplica-toate.sh` (TOATE TREC).
PREDARE → kronos: raportul unei notări reluate spune „reluata: …” la `dispozitiv`, iar secundele sunt doar ale ultimei rulări (`note-ec1/CITESTE.md`).

## Urmează
- La fiecare tură: `main` al OS-ului (dacă s-a mișcat, refac ce se bate), observații noi ale lui `e25-revizie-os` (trecerea 20: EC1-3), crate-uri legate schimbate. QEMU din nou doar dacă se schimbă nucleul sau o legare.

## Blocaje
- `telecomanda/schimb` T1-d: oprită până la hotărârea centrului. Întrebarea 2 din `LEGARI-TOATE.md` (R16-1 înaintea legărilor) rămâne a sesiunii OS.
