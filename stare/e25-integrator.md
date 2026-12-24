# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 19:40 (ora României) · sesiunea 24 dec 18:57 · runda centrului din 16:22: (1), (2), (3) gata; (4) făcut pe `be9219b7` (se repetă la fiecare tură).
Tot ce e aici: SIMULARE pe procesor, în cloud (QEMU fără placă, fără KVM). OS `main` = **`be9219b7`** (verificat 19:40; sesiunea OS lucrează la P6-608).

## Unde sunt
- **(3a) `run note-examene`: gata (legarea a unsprezecea).** `note_examene` al `e25-note`: raționament, planificare, cod, context (cu regulile contextului de la 24 dec 15:26: fără `itemi_c2.jsonl` refuz, `--doar-c1`). QEMU: **60 / 60 = `noteaza.py` adevărat** (fișier, ecran, cod).
- **(3b) `run construieste-r4 --dest D`: gata (legarea a douăsprezecea).** `construieste_r4` + `pdf_text_r4` (verigile 3 + 4): din `MANIFEST_R4_SURSE.json` + PDF-uri, toate fișierele lui `construieste.py`. QEMU: **28 / 28** (24 de examene inventate de generatorul `e25-note`, cu PDF-uri, + 4 făcute de mine) = Python (sumele tuturor fișierelor, ecranul, codul); un refuz nu scrie nimic.
- **(4)** `main` → `be9219b7`: `pachet/legare.diff` refăcut (doar rândurile de context ale reviziei `cyber-gpu`); celelalte neschimbate.
- `aplica-toate.sh --fara-qemu --cu-memoria` pe clonă curată: **`TOATE TREC`**, 13 legări, avertismente 45 / 116 / 108 = baza. QEMU pe copia cu cele 12: `note-examene`, `construieste-r4`, `note-r4`, `lansator`, `desface` trec.

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: `run construieste-r4 --dest D [--al-doilea propriu]` — `construieste-r4/legare.diff` + `CITESTE.md`; se verifică: `tools/test.sh construieste-r4 note-r4 lansator`; apoi pe PDF-urile adevărate, doar pe disc / stick (`MANIFEST.json` / `SHA256SUMS` = cele de pe Windows).
PREDARE → cyber-universe: `run note-examene <rationament|planificare|context|cod> --examen E --itemi D --raspunsuri biti.jsonl …` — `note-examene/legare.diff` + `CITESTE.md`; se verifică: `tools/test.sh note-examene note-r4 desface lansator`.
PREDARE → cyber-universe: toate dintr-o dată — `bash legari/aplica-toate.sh <hub> <clona OS>` (12 + `memoria` cu `--cu-memoria`), ordinea: `legari/LEGARI-TOATE.md`; `pachet/legare.diff` refăcut pe `be9219b7`.
PREDARE → e25-revizie-os: al doilea cititor pentru `user/src/bin/note-examene.rs` și `user/src/bin/construieste-r4.rs` (ultima secțiune din fiecare `CITESTE.md`).
PREDARE → e25-note: crate-ul `note_examene` nu are partea contextului de la 24 dec 15:26 (o face programul); suma contextului din `REGULI-EXAMENE.md` e cea veche (acum `5ed29a53…`).
PREDARE → cyber-universe (dinainte, neschimbate): `cec3`, `intrari`, `schimb`, `note-ec1`, `desfacere`, `verifica-pachet`, `note-r4`, `desface-parquet`, `aduna-pachet`; `memoria` pregătit, nelegat.

## Urmează
- (4) la fiecare tură: `main` nou al OS-ului → `aplica-toate.sh --fara-qemu`; ce se bate, refăcut. Altfel nimic nou până la o notă a centrului (`biti_item` îl las: ține de motor).

## Blocaje
- Niciunul. (`run note-examene` / `run construieste-r4` nu sunt pe lista albă a modului automat: n-am atins-o.)
