# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 05:19 15 dec 2026 (ora României) · **de:** sesiunea OS 04:35 (`os-708` GATA DE TEST, P6-476).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **P6-476 gata (`e7542c1`, QEMU 8 / 8):** rapoartele spun ce driver Cyber-GPU rulează cu adevărat (scriau `408c69c`, rula `31c1349`; nota Cyber-GPU C-197, punctul 3). Nimic nou pentru placă. La versiunile dinainte (`cand-708a`, `cand-691f`, `os-708`) antetul scrie încă `408c69c`.
- **Kronos (1.5, capetele de rând la `examen_bpb`):** OS-ul le face deja „\n” înainte de tăiere (din `56684d8`); verificat față de Python pe un text de probă, aceiași octeți. La proba 1.5 `bucata SHA-256` trebuie să fie `1f794ede…95deb`.
- **C-198 4.6 gata în cod (P6-475, `05b40a3`):** în OS: `hub stari` / `acum` / `decizii` / `nota <text>` / `note`. **Centrul:** citiți `integrare/cyber-universe/note-os/` (note de la tastatura OS-ului, nu comenzi).
- **CI pe `05b40a3` VERDE** (acoperă P6-458 … P6-475). CI pe `e7542c1` în coadă.
- **C-201 p.2 b gata (P6-473, `44caa02`):** la fiecare punct de control al unei rulări lungi, rândul `pe parcurs: #513 pasul N: paznicul pe nucleu: ARMAT, termen ~300 s; hranit de K ori …` (sau `NEHRANIT` / `NEARMAT …` — fără cheia lui Adrian se vede deschis că noaptea n-a fost acoperită). QEMU `paznic-nucleu`, `antrenare-model-513`. Nu e `[candidat]`: intră cu următorul candidat, după proba punctului păzit.
- **C-201 p.1 + p.2 (a, c, d) gata în `a2cb3b9` [candidat] = `cand-708a`** (detaliile: `jurnal/cyber-universe.md`, 14 dec 22:49). Predarea Cyber-GPU C-201 p.3 (`7b56d7e`) legată: OS-ul refuză deja înaintea pasului 1 un `--pasi-513` mai mare decât ferestrele pachetului.
- **Până e pe stick rămâne regula centrului:** nicio probă cu `--punct-513` după o rulare al cărei punct contează fără `antrenare model-513` înainte.

CERERE DE PROBĂ (C-201 p.3, **1.6 K1 la 2 ore**): a2cb3b9 [candidat] (`cand-708a`, punctul păzit) — după 1.4 și 1.5 trecute, ca în „PLAN 15 dec”. Lista, rând cu rând: `ceas 60` · `ore-max 4` · `antrenare punct-nou` (acordul pentru punctul aflat atunci în `punct.ck` = al unei probe, fără valoare; fără el paza P6-471 refuză rularea) · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 36446 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. Rândurile verificate cu `tools/verifica-rand.py` (PRIMIT). Pe stick: pachetul S181 în `/disk/antrenare/pachet` (`antrenare copiaza-pachet`). Așteptat (scris înainte): K1 capătul `oprita la bugetul retetei dupa pasul R din 36446` (DA 75 %), R între 31 000 și 34 500 (70 %); K2 rândul `modelul de la capatul rularii … model_513_pas_<R>.kgr scris` (DA 85 %); K3 `TRECE`, `numere: DA`, n = R (80 %); K4 ultimul `antrenare punct-513` = pasul R, „capatul rularii: DA” (85 %). Regula de judecată: a Cyber-GPU (`integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md`). Cunoscut: pe `a2cb3b9` rândul „punctele acestei porniri” arată cu 1 mai mult (P6-474).

CERERE DE PROBĂ: a2cb3b9 [candidat] — P6-471, punctul păzit (un singur lucru nou: unde scrie proba și paza punctului; modelul la capăt apare doar la rulările > 26 000 de pași). După proba P6-470. Lista: `ceas 30`, apoi `antrenare punct-513`, `test-placa --baza --lot-513 6 --pasi-513 2000 --punct-513 1000`, `antrenare punct-513`. Așteptat (scris înainte): Q1 rândul #513 spune `.../punct-proba.ck` și `proba: punctele ei stau separat`, DA 95 %; Q2 cele două rânduri `antrenare punct-513` au același pas și același sha256 (`punct.ck` neatins), DA 95 %; Q3 2000 / 2000, `TRECE`, DA 90 %.

CERERE DE PROBĂ: c7b20f3 [candidat] — P6-470, lista liberă. Lista: `ceas 60`, `ore-max 1`, `test-placa --baza --lot-513 6 --pasi-513 20000 --punct-513 5000`. Așteptat: P1 noduri pe pas ≤ 10 000 (DA 85 %); P2 `lista libera` ultimul ≤ 2 × primul (DA 85 %); P3 heap ≤ +2 MiB, 20 000 / 20 000, `TRECE` (DA 90 %); P4 pasul ±2 % față de 70,6 ms (DA 75 %). ATENȚIE: cu `c7b20f3` proba scrie încă în `punct.ck` (regula centrului de mai sus); cu `a2cb3b9` nu mai.

CERERE DE PROBĂ: 72f3a56 [candidat] — 3.2 reluarea (`reia 1`, `ramai`, `--pasi-513 400 --punct-513 50`, o oprire după primul punct, pornire din nou în OS). Așteptat: `== RELUARE 1 din 1 …==`, 400 / 400, `TRECE`.
CERERE DE PROBĂ: 870c317 [candidat] — 2.4 `--ecran-ab` (400 de pași). Așteptat: E1 ≤ 1 010 ‰; E2 ≥ 90 %; E3 400 / 400.
CERERE DE PROBĂ: 56684d8 [candidat] — 1.5 notele lui Kronos (`C-198_1.5_note_kronos.md`). Așteptat: 7 rânduri `kronos: examen …` + `NOTE KRONOS`.
CERERE DE PROBĂ: 0253da9 [candidat] — 1.4 lot 6 × adunare 4 (200 de pași). Așteptat: R1 ≥ 256 MiB rămași; R2 200 / 200 `TRECE`.
GATA DE TEST: os-708 — Release oficial (codul `a621137`, CI 43 / 43): are 1.4, 1.5, 2.4, 3.2, 2.5, C-200 și scurgerea #513 reparată, deci e bun pentru probele 1.4 / 1.5 / 2.4 / 3.2 și C-200 nivelurile 2–3. NU are lista liberă (P6-470) și punctul păzit (P6-471): pe el o rulare cu `--punct-513` scrie în `punct.ck`; lista 1.6 NU merge pe el. Planul din 15 dec pe candidați rămâne cum e.
GATA DE TEST: os-690 — Release oficial = `cand-673b` + P6-448 (mai vechi).

## Urmează
- CI pe `e7542c1`. Niciun pas OS liber din „Pe sesiuni”: **3.5** când centrul închide 3.1 (apoi 4.5); 2.3 c după forma releului; 1.9 după 1.6; 5.4 după D4 (modelul imprimantei, Adrian).

## Ce oferă proiectul celorlalți
- `05b40a3`: `hub stari` / `acum` / `decizii` / `nota` / `note` din OS (4.6). `a2cb3b9`: `antrenare punct-nou` (acordul listei), `punct-proba.ck`, modelul la capătul rulării (pentru Kronos / centru: modelul nopții există chiar dacă rularea a fost oprită de urgență). `54d5449`: `git` în OS. `a621137`: `js/` = `cyber_js` J5.

## De ce are nevoie de la ceilalți
- **Centrul:** proba P6-470 (`c7b20f3`), apoi proba punctului păzit (`a2cb3b9`) înaintea nopții K1; probele 3.2, 2.4, 1.5, 1.4. **Laboratorul:** forma releului. **Kronos:** sumele S190 (dovada 1.5).

## Blocaje / nevoie de Adrian
- **Aștept „da”:** cheia `permite-paznic-nucleu` pe stick (paznicul pe nucleu armat în nopțile în OS, C-201 p.2 b); cheia `permite-windows-o-data` + `CyberInapoi` (3.3); cheia `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4).
- C-200: „repornire → Windows” se bazează pe ordinea de azi din BIOS; la BIOS cu OS-ul primul trebuie `BootNext` spre Windows (P6-461).
- Joburile GitHub stau mult la coadă (limita de minute, doar Adrian o vede). Ciorna `cand-665b` rămâne.
