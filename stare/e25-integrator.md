GATA
# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 15:58 (ora României) · sesiunea 24 dec 14:56 · runda nouă a centrului (nota 13:32): punctele 1–4 gata (4 = pregătit, NElegat).
Toate cele zece legări se aplică împreună, în ordinea de mai jos, pe OS `main` la `4022d32b` (a zecea, `memoria`, doar după hotărârea lui Adrian); avertismentele ca baza. Tot ce e aici: SIMULARE pe procesor, în cloud (QEMU fără placă).

## Unde sunt
- **Runda nouă (1) `antrenare verifica-pachet`: gata.** `verifica_noapte` al `e25-pachete` ca o comandă a OS-ului: sumele, `index.json` ↔ `ferestre.bin`, rețeta, startul. QEMU: un pachet bun + trei stricate, rândurile = programul de pe Linux (39 / 39); un start de mărimea adevărată (390 MB) citit în 14,9 s.
- **Runda nouă (2) `run note-r4`: gata.** `noteaza` + `scurgeri` (cu .txt, .jsonl pe bucăți, .parquet) din crate-ul `note_r4`; QEMU: 40 / 40 de cazuri ale vectorilor = Python (fișier, ecran, cod); niciun text de examen.
- **Runda nouă (3) `desface context … --parquet`: gata.** C2 / C3 direct din parquet-ul FineWeb-2 (zstd: desfăcut cu `pagina/src/zstd.rs` al OS-ului, restul cu `pachet_kronos::parquet`), câte un grup de rânduri. Linux și QEMU pe fișierul adevărat: 60 / 60 documente, `itemi_c2.jsonl` = `bb827e1b…` = MANIFEST = Python (≈ 10 s în QEMU). Scenariul `desface-parquet` 16 / 16, 7 refuzuri.
- **Runda nouă (4) `kronos --memoria <tabel>`: pregătit, NElegat.** `numarari` (e25-memoria, neschimbat) în OS + amestecul la alegerea greedy, oprit implicit (fără steag: aceeași ramură `argmax`). QEMU, modelul mic: λ = 0 = fără steag (aceleași 8 simboluri), λ = 1 = argmax-ul tabelului calculat pe Linux (v1 și v2), 6 refuzuri; `kronos-kgr`, `kronos-note-ec1` neschimbate.
- `pachet/SUMA.txt` adus la zi: crate-ul `pachet_kronos` din commit-ul `52e381e5f` (are `noapte`); `antrenare-pachet-refa` și `antrenare-pachet` trec și cu el.
- Pașii 1–4 din runda dinainte: gata (neschimbați).

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: `antrenare verifica-pachet [nume | dosar] [--minute M] [--forma LxE]` — `pachet/aduce.sh` + `pachet/legare.diff`, apoi `verifica-pachet/legare.diff` + `CITESTE.md`; se verifică: `tools/test.sh verifica-pachet antrenare-pachet-refa antrenare-pachet`; apoi pe pachetul adevărat al nopții B, înainte de noapte.
PREDARE → cyber-universe: `run note-r4 noteaza|scurgeri …` — `note-r4/legare.diff` (după `desfacere/`) + `CITESTE.md`; se verifică: `tools/test.sh note-r4 desface lansator`.
PREDARE → cyber-universe: `run desface context <EXAMEN> <iesire> --parquet <test/000_00000.parquet>` — `desface-parquet/legare.diff` (a noua, după `note-r4`) + `CITESTE.md`; se verifică: `tools/test.sh desface-parquet desface lansator`; apoi o dată pe workstation cu parquet-ul de pe stick (`60 din 60 documente gasite`).
PREDARE → centru (pentru hotărârea lui Adrian): `memoria/legare.diff` + `CITESTE.md` — `kronos --memoria <tabel> [--memoria-lambda 0.4] [--memoria-alfa 4]`, PREGĂTIT, NELEGAT; se verifică: `tools/test.sh kronos-memoria kronos-kgr kronos-note-ec1`. De știut înainte: SIM-G (argmax + memorie = recitare), tabelul se citește întreg în RAM (≤ 10,7 GB la S225).
PREDARE → e25-pachete: fișierul FineWeb-2 `ron_Latn/test/000_00000.parquet` are toate coloanele ZSTD (46 grupuri, dicționar + RLE_DICTIONARY, pagini v1) — pentru runda lor 14 (2); detalii în `desface-parquet/CITESTE.md`.
PREDARE → e25-revizie-os: al doilea cititor pentru `verifica-pachet/`, `note-r4/`, `desface-parquet/` și `memoria/` (ce e de citit: ultima secțiune din fiecare `CITESTE.md`).
PREDARE → cyber-universe (dinainte): `desfacere/` (`run desface`), `note-ec1/` (`kronos --note-ec1`), `telecomanda/cec3`, `intrari`, `schimb` (în ordinea asta), `pachet/` (`antrenare pachet-refa`); verificările, în `CITESTE.md` din fiecare.
PREDARE → telecomanda: `telecomanda/RASPUNSURI.md` (1–9). PREDARE → e25-pachete: `pachet/CITESTE.md` §„Cititoarele care lipsesc”.
Ordinea de aplicare probată: pachet, cec3, intrari, schimb, note-ec1, desfacere, verifica-pachet, note-r4, desface-parquet, (memoria).

## Urmează
- Nimic din runda de la 13:32. Aștept nota centrului: legările de refăcut pe `main`-ul nou al OS-ului, dacă se bat, și ce hotărăște Adrian la `memoria`.

## Blocaje
- Niciunul nou. (`run desface` / `run note-r4` nu sunt pe lista albă a modului automat: hotărârea centrului din 13:32 rămâne, n-am atins lista.)
