# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 22:49 14 dec 2026 (ora României) · **de:** sesiunea OS 20:40 (C-201 p.1 + p.2 = P6-471 + P6-472).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **C-201 p.1 gata în cod (P6-471, `a2cb3b9` [candidat]) — punctul de control nu mai e un singur loc:**
  (a) o rulare nu scrie peste punctul ALTEI rulări decât dacă modelul lui e deja scos (`antrenare model-513`, sau modelul scris la capătul rulării) sau dacă lista are rândul `antrenare punct-nou` (acord pentru exact acel punct, folosit o dată); altfel `REFUZAT inainte de primul pas`, cu motivul, nimic trimis la placă.
  (b) probele (≤ 26 000 de pași) scriu în `/disk/antrenare/punct-513/punct-proba.ck`, niciodată în `punct.ck`.
  (c) la capătul oricărei rulări care contează (terminată, oprită la buget, oprită de urgență sau de `ore-max`) se scrie singur `model_513_pas_<N>.kgr` lângă punct, înaintea punctului; modelul altei rulări cu același pas nu e rescris (`…_pas_<N>-2.kgr`).
  QEMU: `antrenare-513-punct-pazit` (nou: pană → altă rulare REFUZATĂ → proba în `punct-proba.ck`, `punct.ck` neatins → `punct-nou` → modelul la capăt), `kronos-gpu-antrenare-513-punct`.
- **C-201 p.2 (P6-472), punct cu punct:** (a) panica și alocarea eșuată repornesc deja (P6-391); **lipsea: excepțiile procesorului în nucleu** se opreau pe loc („SISTEM OPRIT”) și în listă → acum repornesc ca panica (QEMU `auto-exceptie`). (b) paznicul pe nucleu se armează la începutul ciclului doar cu cheia lui Adrian `permite-paznic-nucleu`; rândul lui `pe parcurs` = P6-473, următoarea sesiune. (c) `ore-max` și forțarea de la 9 min merg fără rețea (P6-464); fereastra de eșantioane e acum luată întreagă la pornire (nu mai cere memorie pe parcurs). (d) 3 runde de hub ratate la rând → rândul `oprire de urgenta: NEACOPERIT … (~6 min)` `pe parcurs`, apoi la fiecare a 10-a, și „citit din nou” la revenire.
- **Până e pe stick rămâne regula centrului:** nicio probă cu `--punct-513` după o rulare al cărei punct contează fără `antrenare model-513` înainte.

CERERE DE PROBĂ: a2cb3b9 [candidat] — P6-471, punctul păzit (un singur lucru nou: unde scrie proba și paza punctului; modelul la capăt apare doar la rulările > 26 000 de pași). După proba P6-470. Lista: `ceas 30`, apoi `antrenare punct-513`, `test-placa --baza --lot-513 6 --pasi-513 2000 --punct-513 1000`, `antrenare punct-513`. Așteptat (scris înainte): Q1 rândul #513 spune `.../punct-proba.ck` și `proba: punctele ei stau separat`, DA 95 %; Q2 cele două rânduri `antrenare punct-513` au același pas și același sha256 (`punct.ck` neatins), DA 95 %; Q3 2000 / 2000, `TRECE`, DA 90 %.

CERERE DE PROBĂ: c7b20f3 [candidat] — P6-470, lista liberă. Lista: `ceas 60`, `ore-max 1`, `test-placa --baza --lot-513 6 --pasi-513 20000 --punct-513 5000`. Așteptat: P1 noduri pe pas ≤ 10 000 (DA 85 %); P2 `lista libera` ultimul ≤ 2 × primul (DA 85 %); P3 heap ≤ +2 MiB, 20 000 / 20 000, `TRECE` (DA 90 %); P4 pasul ±2 % față de 70,6 ms (DA 75 %). ATENȚIE: cu `c7b20f3` proba scrie încă în `punct.ck` (regula centrului de mai sus); cu `a2cb3b9` nu mai.

CERERE DE PROBĂ: 72f3a56 [candidat] — 3.2 reluarea (`reia 1`, `ramai`, `--pasi-513 400 --punct-513 50`, o oprire după primul punct, pornire din nou în OS). Așteptat: `== RELUARE 1 din 1 …==`, 400 / 400, `TRECE`.
CERERE DE PROBĂ: 870c317 [candidat] — 2.4 `--ecran-ab` (400 de pași). Așteptat: E1 ≤ 1 010 ‰; E2 ≥ 90 %; E3 400 / 400.
CERERE DE PROBĂ: 56684d8 [candidat] — 1.5 notele lui Kronos (`C-198_1.5_note_kronos.md`). Așteptat: 7 rânduri `kronos: examen …` + `NOTE KRONOS`.
CERERE DE PROBĂ: 0253da9 [candidat] — 1.4 lot 6 × adunare 4 (200 de pași). Așteptat: R1 ≥ 256 MiB rămași; R2 200 / 200 `TRECE`.
GATA DE TEST: os-690 — Release oficial = `cand-673b` + P6-448. NU are 1.5 / 2.4 / 2.5 / 3.1 / 3.2 / C-200 / C-201.

## Urmează
- CI pe `a2cb3b9` (acoperă P6-458 … P6-472). Apoi P6-473 (C-201 p.2 b) sau C-198 **4.6**; **3.5** când centrul închide 3.1; 2.3 c după forma releului; 1.9 după 1.6.

## Ce oferă proiectul celorlalți
- `a2cb3b9`: `antrenare punct-nou` (acordul listei), `punct-proba.ck`, modelul la capătul rulării (pentru Kronos / centru: modelul nopții există chiar dacă rularea a fost oprită de urgență). `54d5449`: `git` în OS. `a621137`: `js/` = `cyber_js` J5.

## De ce are nevoie de la ceilalți
- **Centrul:** proba P6-470 (`c7b20f3`), apoi proba punctului păzit (`a2cb3b9`) înaintea nopții K1; probele 3.2, 2.4, 1.5, 1.4. **Laboratorul:** forma releului. **Kronos:** sumele S190 (dovada 1.5).

## Blocaje / nevoie de Adrian
- **Aștept „da”:** cheia `permite-paznic-nucleu` pe stick (paznicul pe nucleu armat în nopțile în OS, C-201 p.2 b); cheia `permite-windows-o-data` + `CyberInapoi` (3.3); cheia `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4).
- C-200: „repornire → Windows” se bazează pe ordinea de azi din BIOS; la BIOS cu OS-ul primul trebuie `BootNext` spre Windows (P6-461).
- Joburile GitHub stau mult la coadă (limita de minute, doar Adrian o vede). Ciorna `cand-665b` rămâne.
