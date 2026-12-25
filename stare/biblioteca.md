# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-25 17:05 (ora României) · **de:** sesiunea biblioteca (tura a nouăsprezecea)

## Acum
- **Wikisource RO → raftul „literatură veche RO”:** regulile scrise ale lui `e25-note` (diacritice, codări, spații, cuvinte
  rupte) puse prin program pe fiecare text (unealta nouă `unelte/curata_texte`), apoi limba, dublurile și legile scoase:
  **8.902 texte, 15.510.960 de cuvinte** (MĂSURAT). Proba de 30 citită: **30/30 curate**. Fișa: `rafturi/wikisource-ro.md` §7.
- **Wikivoyage RO:** Laboratorul a scos sumele la octet (M-62) → predat lui Kronos (mai jos).
- **„Mers pe recomandare”** (regula de ritm a centrului, 13:03) la Î33, Î34, Î36 c–d, Î37, Î38, Î39, Î40, Î41, Î43, Î44 —
  tabelul în `HOTARARI.md`. Din ele, făcute azi: `aduna_set` 0.2.0 (Î44 b; rândurile REZUMAT nu mai sunt „stricate”),
  `doc_text` P3 (Î33: 2.278 de paranteze cu nume scoase din documentația Python), *forall x: Calgary* în `NU-SE-POATE.md`.
- Am încercat lipirea rândurilor (`--lipeste`) pe Wikisource: lipește versurile (13 din 15 lipiri erau în poezii) → nefolosită.

## Ce oferă proiectul celorlalți
- **PREDARE → kronos:** raftul **Wikivoyage RO** (`t3-locuri`, 241 de articole, 107.382 de cuvinte, `curat.jsonl` pe TUF,
  SHA-256 `3e6b6da8…a8c9`), de trecut prin filtru (`rafturi/wikimedia-ro-mic.md` §11).
- **PREDARE → centru (rețete sub 1 GB):** `retete/wikisource-ro/RETETA.md` (aduce doar 2 tabele, 1,4 MB; ~1 minut; sumele
  la octet); `retete/programare-en/RETETA-PY-PG.md` §C (Python din nou cu P3, fără descărcare); G1 cu `--g13-strans`
  (`RETETA-RATIUNE.md`, Î38 b, fără descărcare). `conversatie-ro` pasul 4: cu `aduna_set` 0.2.0, după pasul 3 al lui `examene`.
- **PREDARE → e25-pachete (prin centru):** la Wikisource `<br>` să lase rând nou; în afara lui `<poem>` un singur rând nou =
  spațiu; eticheta „Pagină:…” să nu rămână în text (sub 0,4 % din texte). **→ e25-note:** `--lipeste` ia versurile lungi drept proză.

## Urmează
- Setul „conversație în română”: pasul 3 (`examene`), apoi proba de 30 pe `set.jsonl`; v1 cu `anonimizeaza`.
- Rețetele Taskmaster-1 (Î40) și proba Taskmaster-3 (Î41); Wikisource „religie, limbă veche” (Biblia 1688, Î19).

## Blocaje
- Aștept centrul (un rând, cu recomandarea mea): **Î47** raftul „literatură veche RO” gata → recomand (a) da acum;
  **Î42** FAA → a lui Adrian, „nu” până atunci; rețetele de mai sus de dat Laboratorului. Pe larg: `biblioteca/INTREBARI.md`.
