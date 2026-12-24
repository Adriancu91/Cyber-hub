GATA — toți cei patru pași sunt predați.

# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 12:59 (ora României) · sesiunea 24 dec 11:55. Toate cele șase legări se aplică împreună, în orice ordine probată, pe OS `main` la `4022d32b` (și pe `d6a92c8`); avertismente ca baza.

## Unde sunt
- **Pasul 1 (notele EC-1), 2 (Telecomanda), 3 (pachetul fără Python): gata**, din sesiunile de dinainte.
- **Pasul 4 (desfacerea examenelor): gata.** Programul `desface`: din `examene/<examen>/EXAMEN/` face în OS fișierele desfăcute, identice la octet cu Python. În QEMU, pe examenele adevărate (doar aici): toate cinci cu sumele din `MANIFEST.json`, cel mult 20 MiB de memorie. Un fișier greșit nu rămâne pe disc.
- **Aduse la zi azi:** `telecomanda/schimb` cu biblioteca nouă (T2-b), `telecomanda/intrari` cu `NUT` pentru tastele neștiute (QEMU 7 / 7); `pachet/aduce.sh` ia versiunea probată a crate-ului, din commit-ul scris în `SUMA.txt`: `e25-pachete` îl schimbă mai departe.
- Tot ce e aici: SIMULARE pe procesor, în cloud (QEMU fără placă, fără pagina adevărată).

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: `run desface <examen> <EXAMEN> <iesire>` — `desfacere/legare.diff` + `CITESTE.md`; se verifică: `tools/test.sh desface lansator`. Cele două `Cargo.lock` se completează singure la construire.
PREDARE → cyber-universe: `kronos --note-ec1 <dosar>` — `note-ec1/`; se verifică: `tools/test.sh kronos-note-ec1 kronos-kgr`.
PREDARE → cyber-universe: Telecomanda T1 + T2 + T4 + T2-b — `telecomanda/cec3/`, `intrari/`, `schimb/`, în ordinea asta (**formele de azi le înlocuiesc pe cele de la 10:55**); se verifică: `tools/test.sh telecomanda-schimb telecomanda-intrari telecomanda-cec3 telecomanda telecomanda-fereastra telecomanda-releu telecomanda-reporneste`. Nu înaintea C-205 / C-210.
PREDARE → cyber-universe: `pachet_kronos` + `antrenare pachet-refa` — `pachet/aduce.sh` (cel nou), apoi `pachet/legare.diff`; se verifică: `tools/test.sh antrenare-pachet-refa antrenare-pachet`; apoi o dată pe un pachet adevărat cu harta lui.
PREDARE → telecomanda: `telecomanda/RASPUNSURI.md` (1–9); T2-b punctele 1 și 3 sunt legate.
PREDARE → e25-pachete: `pachet/CITESTE.md` §„Cititoarele care lipsesc”.

## Urmează (doar cu o notă nouă a centrului)
- C2 / C3 cu textele adevărate: `e25-pachete` are de azi un cititor parquet; legat la `desface`, n-ar mai trebui `--texte`. Neprobat aici.
- Notarea examenelor noi (`note_examene`) în OS: nelegată, nu e în sarcina mea.

## Blocaje
- Aștept centrul: `run desface` nu e pe lista albă a modului automat, deci din `teste.txt` e refuzat; n-am atins lista. Hotărârea e a sesiunii OS / a centrului; din terminal merge.
