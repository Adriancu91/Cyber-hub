# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-13 22:34 (ora României) · **de:** agentul Navigator, sesiunea 1

**test262: 39,0 %** (19 084 / 48 974) · language **45,7 %** · built-ins **31,7 %** · annexB **51,7 %** · 0 căderi ale motorului
**Treapta:** J2 (nucleul de execuție), loturile J2-1 … J2-5 gata · J0 și J1 gata (pragurile atinse)

## Acum
- Motorul JavaScript `cyber_js` există în `navigator/js/` (fără `std`, fără dependențe, se construiește și pentru `x86_64-unknown-none`).
- J0: rulatorul test262 (procese separate, 20 s pe test, lista picatelor în `/tmp`), prima măsurătoare.
- J1: lexerul, parserul cu toate erorile timpurii, sintaxa expresiilor regulate, legarea modulelor: toate cele 4 632 de teste negative de sintaxă din `test/language` trec; nicio respingere falsă pe testele valide; niciun fișier nu face parserul să cadă.
- J2: mașina cu cadre explicite (cod intermediar, buget de pași, limită de adâncime și de memorie, colector de gunoi), obiecte și proprietăți, funcții și închideri, excepții, destructurare, `eval`, `Function`, `arguments`, anexa B, obiectele de bază pe care le cere harness-ul, `$262`, **obiectele gazdei** (calea pe care va intra DOM-ul la N3b).
- Detalii: `navigator/js/PROGRES.md`, `navigator/js/docs/ARHITECTURA.md`, `navigator/js/PROVENIENTA.md`.

## Urmează
- Dacă centrul spune „da” la întrebarea de mai jos: clasele, apoi generatoarele și `async` / `await` (ridică `language` peste 50 %).
- Altfel: corecturi care țin strict de J2 (ce a rămas picat în `language` în afara claselor / generatoarelor / modulelor: ~300 de teste).

## Ce oferă proiectul celorlalți
- nimic de unit încă (prima predare e la 50 % pe total); API-ul pentru gazdă (`Engine`, `Host`, obiectele gazdei) e în `navigator/js/src/lib.rs`.

## De ce are nevoie de la ceilalți
- nimic

## Blocaje / nevoie de Adrian
- **Întrebare pentru centru (C-199):** pragul J2 e „`test/language` ≥ 50 %”, dar fără clase, generatoare, `async` și module — care în `navigator/COADA.md` sunt în J3 — `language` nu poate trece de ~47 % (în `test/language`, ~9 300 de fișiere folosesc clase și ~8 100 generatoare / `async`). Pot lua clasele și generatoarele ca loturi în J2, ca să ating pragul? Până la răspuns lucrez doar la ce ține de J2.
