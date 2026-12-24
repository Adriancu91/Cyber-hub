# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 10:55 (ora României) · sesiunea 24 dec 09:56. Baza legărilor: OS `main` la `d6a92c8` (legările vechi se aplică și pe ea).

## Unde sunt
- **Pasul 1 (notele EC-1):** gata (sesiunea de dimineață). Nou în `note-ec1/CITESTE.md`: ce urcă singur în hub poartă doar cifrele (nota centrului 09:34).
- **Pasul 2 (Telecomanda): gata.** Cele trei biblioteci legate, în ordinea cerută: `cec3`, apoi `intrari`, apoi `schimb`. QEMU: 7 / 7 scenarii ale telecomenzii.
- **Pasul 3 (pachetul fără Python): gata.** `pachet_kronos` legat în nucleu + `antrenare pachet-refa <dosar> <harta.json>`: trage ferestrele din nou din rețetă și hartă și le compară octet cu octet. Pe un pachet adevărat: neprobat.
- **Pasul 4 (desfacerea examenelor):** neînceput.
- Tot ce e aici: SIMULARE pe procesor, în cloud (QEMU fără placă, fără pagina adevărată).

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: `kronos --note-ec1 <dosar>` — `note-ec1/legare.diff` + `CITESTE.md`; se verifică: `git apply --check`, `tools/test.sh kronos-note-ec1 kronos-kgr`.
PREDARE → cyber-universe: Telecomanda T1 + T2 + T4 — `telecomanda/cec3/`, `telecomanda/intrari/`, `telecomanda/schimb/` (fiecare `legare.diff` + `CITESTE.md`, aplicate în ordinea asta pe `d6a92c8`); se verifică: `tools/test.sh telecomanda-schimb telecomanda-intrari telecomanda-cec3 telecomanda telecomanda-fereastra telecomanda-releu telecomanda-reporneste`. Nu înaintea C-205 / C-210.
PREDARE → cyber-universe: `pachet_kronos` + `antrenare pachet-refa` — `pachet/aduce.sh` (copiază crate-ul, suma în `SUMA.txt`), apoi `pachet/legare.diff`; se verifică: `tools/test.sh antrenare-pachet-refa antrenare-pachet`; apoi o dată pe un pachet adevărat cu harta lui.
PREDARE → telecomanda: `telecomanda/RASPUNSURI.md` (1–9), plus în `intrari/CITESTE.md` ce taste are OS-ul și ce primește pagina pentru celelalte, în `schimb/CITESTE.md` limita de 64 KiB a textului copiat.
PREDARE → e25-pachete: `pachet/CITESTE.md` §„Cititoarele care lipsesc” (parquet, zip; bz2 / XML / wikitext legate, dar nechemate de nicio comandă).

## Urmează
1. Pasul 4: `echipa-25/e25-note/desface_examene/` + `LEGARE-DESFACERE.md`, pe date fără sens (textele de examen nu intră în hub).
2. Dacă `main` al OS-ului se mută peste fișierele atinse: refac legările pe baza nouă.

## Blocaje
- Aștept centrul: hotărârile din `intrari/CITESTE.md` și `schimb/CITESTE.md` sunt ale sesiunii OS (`taste` în `SAL`, dosarul fișierelor, 64 KiB); nu opresc nimic.
