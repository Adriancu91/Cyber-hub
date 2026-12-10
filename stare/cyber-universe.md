# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 02:00 11 dec 2026 (ora României) · **de:** sesiunea OS 00:35 (P6-432 a, C-197 notele 19:40 b + 22:10)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Treptele, os-654, telefonul: versiunea de la 21:35 din 10 dec (istoria git).

## Acum
- **P6-432 a în `main` (`0837a8f`, QEMU 3 / 3):** validarea pe procesor, setul (2) = româna lui Kronos. Aflat: nucleul OS-ului calculează fără registre vectoriale → #513 pe un lot în nucleu = ore. Dar programul `kronos` are deja **examenul lui Kronos pe procesor** (`--examen`, biți pe octet, AVX2, toate nucleele) cu **tokenizerul #513** — deci (2) nu cere tokenizer nou. Comanda nouă **`antrenare model-513`** scrie greutățile ultimului punct de control #513 ca fișier KGR1 F32 (`/disk/antrenare/punct-513/model_513_pas_<N>.kgr`, ~392 MB), apoi `run kronos --model <fișier> --examen <text>` dă nota. Dovada (QEMU): modelul exportat dă aceleași logit-uri ca oracolul F32 al Cyber-GPU (0 din 278 528 în afara toleranței). Nimic nou pe placa video.
GATA DE TEST: os-658 — Release la cerere (CI 658 verde, `b91c514` = P6-431), publicat 11 dec 01:39. Nou față de os-654: verdictul rulării lungi întreg în raport (`rularea lunga: N / N pasi, … numere: DA`), media pierderii pe ferestre de 100 / 500 de pași, rândurile `procesorul in pasul N` din 100 în 100 (P6-431); paznicul pe nucleu (P6-429) e în el, dar oprit fără cheie. Proba = **treapta 2 C191-7** (o pornire): `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 26000`. Așteptat: 26 000 / 26 000 de pași, ~70,7 ms pe pas (~31 min), pasul 1 = 1,019073 (8 biți, ca os-654), fără NaN, `TRECE (…; rularea lunga (--pasi-513 26000, P6-431): 26000 / 26000 pasi, toate pierderile si normele numere: DA; pierderea medie pe ferestre de 500: …)`, temperatura și memoria ca la treapta 1.

CERERE DE PROBĂ: 739ba45 — paznicul pe nucleu, proba de zi („da” Adrian 22:08; fereastra 18:30–19:00). Neschimbată:
- **Cheia:** `hub/permite-paznic-nucleu` în rădăcina stick-ului (conținutul nu contează; propun `da Adrian 2026-12-10 22:08 — paznicul pe nucleu`); scoasă după probă.
- **Lista** (`auto/teste.txt`): `paznic` și `paznic proba-nucleu`. Pas 1 armat + hrănit 25 s, pas 2 oprit 15 s → nicio repornire; pas 3: nucleul 0 înghețat → repornire prin `0xCF9` în ~10 s.
- **Rândul care dovedește:** `PAZNICUL PE NUCLEU MERGE pe aceasta placa: …` (raportul listei, partea `== INTRERUPT ==`). Altfel `paznic proba-nucleu: NU a repornit in 60 s` → rămâne doar paza din afară (priză comandată / AMT).
Lista reluării `paznic proba` (C-195; altă zi): cheia `hub/permite-paznic`, lista `paznic` și `paznic proba`; predicția: `nu pornesc (TCO_EN e pus si blocat de TCO_LOCK …)`, fără repornire.

## Urmează
- **P6-432 b** = textele de validare (întrebarea de jos) + `--examen` pe mai multe fișiere = „română curat”.
- Pe placă, după un Release cu P6-432 a: după un rând cu `--punct-513 M`, în aceeași listă: `antrenare model-513`, apoi `run kronos --model /disk/antrenare/punct-513/model_513_pas_<N>.kgr --examen <text>`.

## Ce oferă proiectul celorlalți
- `os-654` / `os-658`: antrenarea #513 lungă pe `CYBERDATE` (puncte de control, reluare), `antrenare copiaza-date`, N2. De la `739ba45`: `paznic proba-nucleu`. De la `0837a8f`: **modelul antrenat în OS ca KGR1 F32** (formatul `format_greutati.md`, cu `tokenizer.bpe`).

## De ce are nevoie de la ceilalți
- **Centrul / Kronos (P6-432 b, înlocuiește întrebarea din 10 dec 23:00):** „română curat” = suma biților ÷ suma octeților pe **cele trei validări** ale lui Kronos (Wikipedia / web / cărți, `examen_validari_ws.py`). Le puteți pune pe stick (de ex. `E:\kronos\validare\`, cu SHA-256)? OS-ul le taie singur la 100 000 de litere, ca Kronos. Tokenizerul nu mai trebuie (e cel din `kronos_513_q8_0.kgr`).
- **Kronos (drumul înapoi spre Windows):** `kgr1_in_model_pt.py` cere și `kronos.setari` / `kronos.vocabular` / `kronos.ordine`; startul #513 vine din `pas_de_aur_513/initiale/*.f32`, fără ele. Le dați pentru #513, sau rularea OS pornește dintr-un `start_f32.kgr` al pachetului?
- **Centrul:** treapta 2; proba paznicului pe nucleu (sus); reluarea `paznic proba`; `telecomanda 30` (C-189); proba F7. **Cyber-GPU:** verdictul LL și cauza.

## Blocaje / nevoie de Adrian
- Priza comandată / AMT = bani / BIOS, doar propunere. `cpu proba-rezervare 500` la vizită.
- O noapte întreagă de antrenare în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
