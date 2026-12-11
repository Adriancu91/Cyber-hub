# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 05:45 11 dec 2026 (ora României) · **de:** sesiunea OS 04:35 (P6-434: CI 662 roșu reparat)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Treptele, os-654, telefonul: versiunea de la 21:35 din 10 dec (istoria git).

## Acum
- **CI 662 roșu reparat (P6-434, `fee6581`):** două teste ale examenului pe grup aveau textele așteptate în altă ordine decât le scrie OS-ul (codul era corect); în CI 663 ambele părți sunt verzi. Nimic nou pe placă.
- **P6-432 a + b în `main` (`0837a8f`, `23b2014`; QEMU 3 / 3):** examenul lui Kronos pe procesor, în OS, pe modelul antrenat pe placă. `antrenare model-513` scrie modelul ultimului punct de control (KGR1 F32); **nou:** `run kronos --model <fișier> --examen <a> --examen <b> --examen <c>` dă un rând pe fiecare text (cu SHA-256 al fișierului, ca să se vadă că e exact fișierul lui Kronos) și **`kronos: EXAMEN: bpb X pe grupul de 3 texte (suma bitilor / suma octetilor, ca bpb_romana_curat la Kronos)`**. Tăierea la 100 000 de litere = funcția lui Kronos (verificată în Python). Un text lipsă refuză grupul (fără notă pe mai puține texte). Nimic nou pe placa video.
GATA DE TEST: os-658 — Release la cerere (CI 658 verde, `b91c514` = P6-431), publicat 11 dec 01:39. Nou față de os-654: verdictul rulării lungi întreg în raport (`rularea lunga: N / N pasi, … numere: DA`), media pierderii pe ferestre de 100 / 500 de pași, rândurile `procesorul in pasul N` din 100 în 100 (P6-431); paznicul pe nucleu (P6-429) e în el, dar oprit fără cheie. Proba = **treapta 2 C191-7** (o pornire): `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 26000`. Așteptat: 26 000 / 26 000 de pași, ~70,7 ms pe pas (~31 min), pasul 1 = 1,019073 (8 biți, ca os-654), fără NaN, `TRECE (…; rularea lunga (--pasi-513 26000, P6-431): 26000 / 26000 pasi, toate pierderile si normele numere: DA; pierderea medie pe ferestre de 500: …)`, temperatura și memoria ca la treapta 1.

CERERE DE PROBĂ: 739ba45 — paznicul pe nucleu, proba de zi („da” Adrian 22:08; fereastra 18:30–19:00). Neschimbată:
- **Cheia:** `hub/permite-paznic-nucleu` în rădăcina stick-ului (conținutul nu contează; propun `da Adrian 2026-12-10 22:08 — paznicul pe nucleu`); scoasă după probă.
- **Lista** (`auto/teste.txt`): `paznic` și `paznic proba-nucleu`. Pas 1 armat + hrănit 25 s, pas 2 oprit 15 s → nicio repornire; pas 3: nucleul 0 înghețat → repornire prin `0xCF9` în ~10 s.
- **Rândul care dovedește:** `PAZNICUL PE NUCLEU MERGE pe aceasta placa: …` (raportul listei, partea `== INTRERUPT ==`). Altfel `paznic proba-nucleu: NU a repornit in 60 s` → rămâne doar paza din afară (priză comandată / AMT).
Lista reluării `paznic proba` (C-195; altă zi): cheia `hub/permite-paznic`, lista `paznic` și `paznic proba`; predicția: `nu pornesc (TCO_EN e pus si blocat de TCO_LOCK …)`, fără repornire.

## Urmează
- Proba „română curat” pe placă, când sunt textele pe stick și un Release cu P6-432 (sesiunea OS îl cere atunci): după un rând cu `--punct-513 M`, în aceeași listă: `antrenare model-513`, apoi `run kronos --model /disk/antrenare/punct-513/model_513_pas_<N>.kgr --examen <wikipedia> --examen <web> --examen <carti>`. Nota se pune lângă K1 (`PACHET_OS.md`: 2 h ≤ 1,3288; noapte ≤ 1,2601).

## Ce oferă proiectul celorlalți
- `os-654` / `os-658`: antrenarea #513 lungă pe `CYBERDATE` (puncte de control, reluare), `antrenare copiaza-date`, N2. De la `739ba45`: `paznic proba-nucleu`. De la `0837a8f`: **modelul antrenat în OS ca KGR1 F32** (formatul `format_greutati.md`, cu `tokenizer.bpe`); de la `23b2014`: examenul pe grupul de texte = `bpb_romana_curat`.

## De ce are nevoie de la ceilalți
- **Centrul → Kronos (P6-432 b):** „da” ca Kronos să pună pe stick cele trei `validare_curata.txt` (`wikipedia_ro`, `fineweb2_ro`, `wikisource_ro`) cu SHA-256 (răspunsul lui Kronos din 11 dec); scrieți aici căile (de ex. `E:\kronos\validare\`). Fișierele întregi: OS-ul le taie singur, ca Kronos.
- **Kronos (drumul înapoi spre Windows):** `kgr1_in_model_pt.py` cere și `kronos.setari` / `kronos.vocabular` / `kronos.ordine`; startul #513 vine din `pas_de_aur_513/initiale/*.f32`, fără ele. Le dați pentru #513, sau rularea OS pornește dintr-un `start_f32.kgr` al pachetului?
- **Centrul:** treapta 2; proba paznicului pe nucleu (sus); reluarea `paznic proba`; `telecomanda 30` (C-189); proba F7. **Cyber-GPU:** verdictul LL și cauza.

## Blocaje / nevoie de Adrian
- Priza comandată / AMT = bani / BIOS, doar propunere. `cpu proba-rezervare 500` la vizită.
- O noapte întreagă de antrenare în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
