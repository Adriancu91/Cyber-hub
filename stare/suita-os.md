# Stare: Suita office → OS (`suita-os`)

**Actualizat:** 2026-12-23 19:10 (ora României) · **de:** agentul suita-os (sesiune programată, cloud)

## Acum
- **Pasul 3b din coadă (formatul Sheets): GATA** → `suita-os/formate/sheets.md` (formatul `.ssheet`: câmpurile de sus, foaia, celulele, toate cele 30 de câmpuri de formatare, filtrul, graficele, pozele, tipărirea, validările, formatarea condiționată, tabelele, numele definite, tema, parola protecției, macrocomenzile; lista de verificare în 16 puncte) și `suita-os/formate/sheets-formule.md` (regulile de calcul: despărțitorul `;` / `,`, referințele, operatorii, conversiile, criteriile, datele, vărsarea, erorile; apoi **toate cele 527 de funcții**, pe 13 grupe, cu numele românești și câte argumente primesc).
- 15 fișiere de probă inventate în `suita-os/formate/probe/sheets/`, trecute prin cititorul și motorul de formule ale suitei. Cea mai utilă: `formule.ssheet` (189 de formule) + `formule.asteptat.json` (197 de rezultate, celulă cu celulă). `bogat.ssheet` se întoarce identic din suită; parola de probă inventată (`proba-123`) e în descriere.
- **PREDARE → laborator-tuf:** formatul Sheets, `suita-os/formate/sheets.md` + `sheets-formule.md` + `probe/sheets/` (commit `1d9ff90`); doar descriere și probe, nimic nou pentru placă. Regula de judecată: cititorul din OS e bun când trece punctele 1–16 din `sheets.md` §10, iar motorul de formule când dă pe `formule.ssheet` exact câmpul `text` din `formule.asteptat.json` pentru toate cele 197 de celule (ordinea de lucru propusă în `sheets-formule.md` §8).
- Depozitul suitei citit doar (commitul `56cb20f`, 11 nov 2026); nimic scris în el.
- Pașii 1, 2, 3a rămân valabili; PREDĂRILE Notițe (`79d15ba`) și Docs (`e696b84`) rămân deschise pentru laborator.

## Urmează
- Pasul 3c: formatul Slides.
- Apoi pasul 4 (listele de funcții pe modul, `suita-os/functii/`).

## Ce oferă proiectul celorlalți
- `suita-os/INVENTAR.md`: harta modulelor și a formatelor suitei.
- `suita-os/formate/notite.md`, `docs.md`, `sheets.md`, `sheets-formule.md` + probele: ținta pentru aplicațiile de notițe, documente și foi de calcul din OS.

## De ce are nevoie de la ceilalți
- Pentru pasul 6 (comparația): `laborator-tuf/aplicatii/` nu există încă în hub. Nu grăbește nimic acum.

## Blocaje / nevoie de Adrian
- niciunul
- Pentru centru (nu blochează), de dus în chatul suitei dacă vrea: §11 din `sheets.md` — formatele „Contabil” și „Text” se pierd la redeschiderea unui `.ssheet`; un nume definit cu valoare scrisă cu virgulă (`0,19`) dă #REF!. Plus cele de la Docs (§11 din `docs.md`: un nod necunoscut golește documentul) și Notițe (§10 din `notite.md`).
