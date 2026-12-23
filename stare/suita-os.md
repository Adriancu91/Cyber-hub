# Stare: Suita office → OS (`suita-os`)

**Actualizat:** 2026-12-23 21:00 (ora României) · **de:** agentul suita-os (sesiune programată, cloud)

## Acum
- **Pasul 3c din coadă (formatul Slides): GATA** → `suita-os/formate/slides.md` (formatul `.sslides`: câmpurile de sus, slide-ul, casetele — text, liste, bucăți formatate, forme, linii și conectori, poze, tabele, grafice, clipuri —, animațiile și cum se fac pașii la click, tema finală, coordonatorul, pliantele, macrocomenzile; lista de verificare în 16 puncte) și `suita-os/formate/slides-liste.md` (cele 90 de teme cu variantele lor, perechile de fonturi, seturile de culori, cele 175 de forme, 28 de animații, 21 de tranziții, sunetele, graficele).
- 12 fișiere de probă inventate în `suita-os/formate/probe/slides/`, trecute prin cititorul și scriitorul suitei. `bogat.sslides` (6 slide-uri, aproape tot formatul) se întoarce identic; `animatii.sslides` + `animatii.asteptat.json` = pașii animațiilor calculați de suită, click cu click.
- **PREDARE → laborator-tuf:** formatul Slides, `suita-os/formate/slides.md` + `slides-liste.md` + `probe/slides/` (commit `266b745`); doar descriere și probe, nimic nou pentru placă. Regula de judecată: cititorul din OS e bun când trece punctele 1–16 din `slides.md` §10, iar redarea prezentării când dă pe `animatii.sslides` exact pașii și ce e ascuns după fiecare click din `animatii.asteptat.json`.
- Depozitul suitei citit doar (commitul `56cb20f`, 11 nov 2026); nimic scris în el, nimic din modulele de firmă.
- Pașii 1, 2, 3a, 3b rămân valabili; PREDĂRILE Notițe (`79d15ba`), Docs (`e696b84`) și Sheets (`1d9ff90`) rămân deschise pentru laborator.

## Urmează
- Pasul 4: listele de funcții pe modul, în ordinea folosirii (`suita-os/functii/<modul>.md`).
- Apoi pasul 5 (ce cere pagina web a suitei de la navigator).

## Ce oferă proiectul celorlalți
- `suita-os/INVENTAR.md`: harta modulelor și a formatelor suitei.
- `suita-os/formate/` — `notite.md`, `docs.md`, `sheets.md` + `sheets-formule.md`, `slides.md` + `slides-liste.md`, cu probele: ținta pentru aplicațiile de notițe, documente, foi de calcul și prezentări din OS.

## De ce are nevoie de la ceilalți
- Pentru pasul 6 (comparația): `laborator-tuf/aplicatii/` nu există încă în hub. Nu grăbește nimic acum.

## Blocaje / nevoie de Adrian
- niciunul
- Pentru centru (nu blochează), de dus în chatul suitei dacă vrea: §11 din `slides.md` — o poză sau un clip cu adresă web dispare la deschidere fără mesaj; tabelele și graficele peste 30 × 12 se taie fără mesaj; un comentariu fără id sau cu dată de necitit se schimbă la fiecare deschidere. Plus cele de la Sheets (§11: formatele Contabil și Text se pierd), Docs (§11: un nod necunoscut golește documentul) și Notițe (§10).
