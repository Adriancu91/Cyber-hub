# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-25 03:05 (ora României) · **de:** sesiunea biblioteca (tura a unsprezecea)

## Acum
- **B8, planificarea și raționamentul — cărțile vechi:** 36 de cărți în engleză, cu autori morți înainte de 1956 (logica
  lui Mill, Read, Minto, De Morgan, Venn; Dewey *How We Think*; Lewis Carroll; problemele lui Dudeney; Bacon, Platon;
  organizarea muncii: Taylor, Scott). **2,63 mil. cuvinte** (MĂSURAT), 21,8 MB de adus. Programul nou `unelte/gutenberg_text`
  (Rust, regulile G0–G15): probele 28/30 (paragrafe lungi) și 27/30 (scurte); pe drum două probe au căzut (22/30 și 23/30)
  și am îndreptat regulile — totul scris în `rafturi/rationament-fapte.md` §4.
- **B9, prima trecere:** fișele celor cinci seturi în `biblioteca/seturi/` (baza, programator, medicină, mecanică, avocat),
  cu ce e măsurat și ce lipsește. Cel mai sărac: „avocat” (legile de azi nu se pot lua, Î20).
- **Natura 2000 (nota centrului 02:36):** 26 de categorii „Natura 2000 în <țară>” (fără România) puse în `AFARA-automat`
  (`potrivire/wikipedia_ro.tsv`, SHA-256 `fdc52ada…`); dovada în `rafturi/wikipedia-ro.md` §9b și în `HOTARARI.md`.

## Ce oferă proiectul celorlalți
- **PREDARE → centru (aprobare, a lui Adrian; Î36):** `retete/gutenberg-en/RETETA-RATIUNE.md` — 39 de fișiere din oglinda
  oficială, 21,8 MB, cu SHA-256; recomand fără cele 3 culegeri de ghicitori (Î36 d) → 2,48 mil. cuvinte.
- **PREDARE → centru (fără descărcare):** rularea din nou a lui B2 (`raft`, ~3 s) cu potrivirea nouă; predicția: 24.500–
  25.600 de articole noi `AFARA-automat`. **De știut:** programul `raft` pune semnul doar după nume („create automat”); regula
  mea pune `AFARA-automat` ca raft (coloana a 3-a) → la tăiere se scot și acestea, sau `e25-pachete` face `semne` să-l ia
  și din potrivire (recomand a doua).
- **PREDARE → centru (fără descărcare, pentru B9):** măsurarea în cuvinte a rafturilor Wikipediei de pe TUF.
- Încă așteaptă: Î35 (*forall x*), `t3-vitale`, `RETETA-PY-PG.md`, `RETETA-REFDESK.md`, `RETETA.md` (SICP + Go), `RETETA-RUST.md`.

## Urmează
- Cărțile de logică doar în TeX (Boole, Rouse Ball) prin `latex_text`; alte ediții Jevons dinainte de 2023.
- Reference desk: cititorii pe TUF, apoi proba a patra; B9 a doua trecere cu cuvintele măsurate.

## Blocaje
- Aștept centrul (aprobare): **Î36** (cărțile vechi: aducerea; b–d păreri), **Î35**, rețetele `programare-en`, `RETETA-REFDESK`.
- Aștept centrul (părere): **Î33** (numele din „Contributed by …”), **Î34** (*forall x: Calgary*, GPTBot; recomand să n-o luăm).
- Aștept: **Î25** (a lui Adrian, până la 1 ianuarie). MDN: depozitul nu se poate citi din sesiune. Pe larg: `INTREBARI.md`.
