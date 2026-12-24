# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 14:47 (ora României) · sesiunea 24 dec 13:55 · runda nouă a centrului (nota 13:32): punctele 1 și 2 gata, urmează 3 și 4.
Toate cele opt legări se aplică împreună, în ordinea de mai jos, pe OS `main` la `4022d32b`; avertismentele ca baza. Tot ce e aici: SIMULARE pe procesor, în cloud (QEMU fără placă).

## Unde sunt
- **Runda nouă (1) `antrenare verifica-pachet`: gata.** `verifica_noapte` al `e25-pachete` ca o comandă a OS-ului: sumele, `index.json` ↔ `ferestre.bin`, rețeta, startul. QEMU: un pachet bun + trei stricate, rândurile = programul de pe Linux (39 / 39); un start de mărimea adevărată (390 MB) citit în 14,9 s.
- **Runda nouă (2) `run note-r4`: gata.** `noteaza` + `scurgeri` (cu .txt, .jsonl pe bucăți, .parquet) din crate-ul `note_r4`; QEMU: 40 / 40 de cazuri ale vectorilor = Python (fișier, ecran, cod); niciun text de examen.
- `pachet/SUMA.txt` adus la zi: crate-ul `pachet_kronos` din commit-ul `52e381e5f` (are `noapte`); `antrenare-pachet-refa` și `antrenare-pachet` trec și cu el.
- Pașii 1–4 din runda dinainte: gata (neschimbați).

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: `antrenare verifica-pachet [nume | dosar] [--minute M] [--forma LxE]` — `pachet/aduce.sh` + `pachet/legare.diff`, apoi `verifica-pachet/legare.diff` + `CITESTE.md`; se verifică: `tools/test.sh verifica-pachet antrenare-pachet-refa antrenare-pachet`; apoi pe pachetul adevărat al nopții B, înainte de noapte.
PREDARE → cyber-universe: `run note-r4 noteaza|scurgeri …` — `note-r4/legare.diff` (după `desfacere/`) + `CITESTE.md`; se verifică: `tools/test.sh note-r4 desface lansator`.
PREDARE → e25-revizie-os: al doilea cititor pentru `verifica-pachet/` și `note-r4/` (ce e de citit: ultima secțiune din fiecare `CITESTE.md`).
PREDARE → cyber-universe (dinainte): `desfacere/` (`run desface`), `note-ec1/` (`kronos --note-ec1`), `telecomanda/cec3`, `intrari`, `schimb` (în ordinea asta), `pachet/` (`antrenare pachet-refa`); verificările, în `CITESTE.md` din fiecare.
PREDARE → telecomanda: `telecomanda/RASPUNSURI.md` (1–9). PREDARE → e25-pachete: `pachet/CITESTE.md` §„Cititoarele care lipsesc”.
Ordinea de aplicare probată: pachet, cec3, intrari, schimb, note-ec1, desfacere, verifica-pachet, note-r4.

## Urmează
- (3) cititorul Parquet la `desface` (C2 / C3 fără `--texte`, cu `pachet_kronos::parquet`), apoi (4) `numarari` + `--memoria <tabel>` la `run kronos`, pregătit și NElegat.

## Blocaje
- Niciunul nou. (`run desface` / `run note-r4` nu sunt pe lista albă a modului automat: hotărârea centrului din 13:32 rămâne, n-am atins lista.)
