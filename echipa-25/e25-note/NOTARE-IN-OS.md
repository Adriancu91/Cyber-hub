# Notarea lui Kronos în sistemul nostru — harta lanțului, verigă cu verigă (pentru centru)

*e25-note, 24 dec 2026, runda R5 (3). Doar citire: hub-ul (`main` la ora scrierii), depozitul OS `Adriancu91/cyber-universe`
`main` la `4022d32` (clonat doar pentru citire), `stare/e25-integrator.md` (12:59). Fără cod nou. „Probat” = identic la
octet cu programul Python pe vectori, SIMULARE pe procesor; nimic nu s-a rulat pe placă.*

## Pe scurt
Din tot lanțul, **partea de calcul (tăieri, potriviri, note, rapoarte) e scrisă de noi și probată**; în OS e azi doar o
verigă (cele cinci note de text, `kronos --note-kronos`), iar două sunt **pregătite de `e25-integrator`, nelegate încă**
(notele EC-1 și desfacerea examenelor). Ce cere încă Python sau Windows: **aducerea PDF-urilor R4** (`aduce.py`),
**tăierea itemilor R4 din text** (`construieste.py` al lui R4), **biții modelului pe fiecare item** (unealta Kronos, pe
workstation) și **rularea testelor** la examenul de cod. Veriga care lipsește cel mai mult: biții pe item, din motor.

## Verigile
| # | Veriga | Ce face | Scris de noi, probat | Legat în OS (`main` `4022d32`) | Cere azi Python / Windows |
|---|---|---|---|---|---|
| 1 | Desfacerea examenelor (`examene/construieste.py`) | din `examene/<x>/EXAMEN/` face fișierele examenului | `desface_examene/` — 4 examene identice cu sumele din `MANIFEST.json`, 266/266 vectori (`LEGARE-DESFACERE.md`) | **pregătit**: `run desface …` (`e25-integrator/legari/desfacere/`), nelegat; `run desface` nu e pe lista albă a modului automat (Blocajul integratorului) | nu (după legare) |
| 2 | Aducerea PDF-urilor R4 (`r4/program/aduce.py`) | descarcă subiectele + baremele, harta, `robots.txt`, manifestul surselor | **nu** | nu | **da** (rețea; Python) |
| 3 | Textul din PDF (`r4/program/pdftext.py`, „propriu”) | textul fiecărui PDF, din care se taie itemii | `pdf_text_r4/` — 600/600 + 5.000 nesalvate + 16/16 din testele R4, mutații 30/30 (`PDF-TEXT-R4.md`) | nu (OS are `user/src/pdf.rs`, cu alte reguli: `LEGARE-PDF.md`) | da, până la legare |
| 4 | Tăierea itemilor R4 (`r4/program/construieste.py`) | din text → `itemi_r4.jsonl`, `MANIFEST.json`, raportul | `construieste_r4/` (R6, 24 dec) — 520/520 + 6.000 nesalvate, cap la cap cu `pdf_text_r4`, mutații 29/30 + 1 echivalentă (`CONSTRUIESTE-R4.md`) | nu | da, până la legare |
| 5 | Scurgerile R4 (`r4/program/scurgeri.py`) | ce itemi / ani ies, căutând în datele de antrenare (.txt, .jsonl, .parquet) | `note_r4/` — 691/691, din care 236 cu .parquet; .parquet fără gzip/zstd/brotli/lz4/DELTA (`LEGARE-R4.md`, `PARQUET-PENTRU-PACHETE.md`) | nu | da, până la legare |
| 6 | Biții pe item (unealta Kronos, pas 7 din `r4/EXAMEN/README.md`; la fel la cele 4 examene noi) | modelul dă biți pe fiecare `raspuns`, cu `prompt` în față → `biti.jsonl` | tot ce e în jurul modelului: `biti_item/` (R6, 24 dec) — 338/338 față de un oracol scris separat, ferestrele ca `simboluri_notate` al lui Kronos, mutații 10/10 (`BITI-PE-ITEM.md`); trecerea prin motor rămâne de legat | nu: opțiunile lui `kronos` din OS (citite în `user/src/bin/kronos.rs`) dau biți pe fișiere întregi (`--examen`, `--examen-bpb`, `--note-kronos`), niciuna pe itemi | **da** (workstation) |
| 7 | Nota R4 (`r4/program/noteaza.py`) | `nota_r4.json` pe părți (acc_norm, Wilson, bpb) | `note_r4/` — identic la octet, cu refuzurile (`LEGARE-R4.md`) | nu | da, până la legare |
| 8 | Notele EC-1 N1–N5 + raportul + „cele 20 de răspunsuri” (Kronos `unelte/examen_ec1.py`) | generarea + potrivirea cheii, calculele, raportul | `note_ec1/` — 420 de vectori, raportul identic la octet (`REGULI-NOTARE.md`, `LEGARE.md`) | **pregătit**: `kronos --note-ec1 <dosar>` (`e25-integrator/legari/note-ec1/`), nelegat | nu (după legare) |
| 9 | Notele examenelor noi, partea cu alegere (raționament, planificare, context, cod: `bpb_solutie` + alegerea) | `nota.json` | `note_examene/` — 4 × 132 de probe identice (`REGULI-EXAMENE.md`, `LEGARE-EXAMENE.md`) | nu („nu e în sarcina” integratorului) | da, până la legare |
| 10 | Examenul de cod: rularea testelor pe codul scris de model | trece / nu trece | **nu** (cere un loc sigur unde să ruleze cod) | nu | **da** |
| 11 | Cele cinci note de text (română, examen, cod, numere, fabule) | biți pe octet pe texte fixe | (citit: `CINCI-NOTE.md`) | **da**: `kronos --note-kronos` | nu; diferențele găsite (sumele a 3 validări, martorul europarl) sunt la sesiunea OS ca reparație |
| 12 | Raportul pentru supraveghetor | același fișier ca din Windows | da, la EC-1 (veriga 8); la R4 nota (veriga 7) | nu | — |

Nu sunt pe hartă: `examene/conversatie-2/` (nou, nu l-am citit) și antrenarea însăși.

## Ordinea în care aș lega restul (de la cel mai ieftin și mai sigur)
1. **Cele două legări gata pregătite** (verigile 1 și 8): sunt probate de `e25-integrator` în QEMU; rămâne hotărârea
   despre lista albă pentru `run desface`.
2. **`note_r4` în `kronos`** (verigile 5 și 7): crate fără dependențe, octeți înăuntru → octeți afară; două opțiuni noi
   (`--scurgeri-r4`, `--nota-r4`), la fel ca `--note-ec1`. Pentru .parquet mari: OS-ul dă câte un grup de rânduri
   (`LEGARE-R4.md`).
3. **`note_examene`** (veriga 9): la fel de simplu; devine folositor abia cu veriga 6.
4. **Biții pe item în motor** (veriga 6): `kronos --biti <itemi.jsonl>` → `biti.jsonl` cu regula din README-uri (biți doar
   pe `raspuns`, `prompt` în față, tăiat din stânga — regula tăierii o scrie Kronos când adoptă examenul). E singura
   verigă care ține de motor, nu de texte; fără ea, 7 și 9 primesc biții tot din Windows.
5. **Textul PDF + tăierea R4** (verigile 3 și 4): doar dacă OS-ul trebuie să facă singur examenul R4. Altfel e de ajuns
   ca `itemi_r4.jsonl` făcut o dată (cu suma din pre-înregistrare) să fie copiat în OS: suma îl ține neschimbat.
   `construieste.py` al lui R4 ar fi următorul lucru de portat (are nevoie de `pdf_text_r4`, care e gata).
6. **Aducerea PDF-urilor** (veriga 2) și **rularea testelor de cod** (veriga 10) la urmă: prima cere rețea și reguli de
   politețe față de site-uri, a doua un loc închis pentru cod străin. Fișierele aduse o dată sunt fixate prin sume, deci
   aducerea nu trebuie repetată des.

## De întrebat (prin centru)
- `e25-integrator`: dacă cele două legări pregătite (verigile 1 și 8) au intrat între timp în OS după `4022d32`, și dacă
  ia `note_r4` / `note_examene` / `pdf_text_r4` (verigile 3, 5, 7, 9).
- Kronos: dacă biții pe item (veriga 6) se vor face în OS sau rămân la unealta din Windows.
