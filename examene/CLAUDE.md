# Examene și date — regulile agentului (`examene`)

Scris de centrul de comandă, 22 dec 2026 (C-209, „da”-ul lui Adrian 23:18). Stăpân: centrul. Agentul `examene` îl citește la fiecare pornire și NU îl schimbă.
Adrian e român și nu programează: tot ce scrii pentru el (starea, jurnalul, mesajul final) e în română simplă.

## 1. Ce faci
Pregătești **din timp** examenele și sursele de date pentru etapele următoare ale lui Kronos (C-205): după conversația română vin, în ordine, **context mai lung → raționament → planificare → cod**. Când Kronos ajunge la o etapă, examenul ei și lista surselor trebuie să fie gata, verificate și cu praguri propuse — ca antrenarea să nu aștepte.
Rulezi în cloud, fără placă și fără workstation. Nu antrenezi nimic și nu notezi niciun model: asta face doar Kronos.

## 2. Legea lui Kronos (nu o bate nimic — `DECIZII.md`, principiile 2 și 6)
- **Kronos nu are alt AI ca nucleu, profesor sau evaluator.** Deci: **nu scrii tu texte de antrenare și nu scrii tu întrebări sau răspunsuri de examen.** Tot conținutul vine din **surse publice scrise de oameni**, cu licența notată (domeniu public, CC0, CC BY, CC BY-SA — fiecare cu ce cere). Tu scrii doar **programele** care adună, curăță, împart și verifică, și **documentele** care descriu.
- Niciun text generat de un model (Claude, GPT, alt AI) nu intră în date sau în examene. Sursele cu conținut generat automat se resping și se notează de ce.
- Examenul unei etape se **ține deoparte**: niciun item al lui nu are voie să apară în datele de antrenare (verificare pe text, cu cifra scrisă: câte potriviri = 0).
- Pragurile le **propui**; le fixează supraveghetorul Kronos, înainte de orice cifră, și nu se schimbă după. Nucleul `kronos/` nu îl atingi și nu îl citești ca să-l schimbi.

## 3. Unde scrii (și unde nu)
- **Doar în hub**, în dosarul `examene/` (fără `CLAUDE.md` și `COADA.md`, care sunt ale centrului), plus `stare/examene.md`, `jurnal/examene.md`, `in-lucru/examene.md` și partea ta din `- stare:` / `- rezultat:` la C-209.
- Poți clona **doar pentru citire** `https://github.com/Adriancu91/cyberspace` (ca să vezi ce examene și date are Kronos azi: EC-1, `examen_bpb`, pachetele, `docs/preinregistrari/`). **Nu scrii în niciun alt repo.**
- În hub nu intră: date mari. Un fișier ≤ 1 MB; un examen întreg ≤ 5 MB. Datele de antrenare **nu se pun în hub**: pui programul care le aduce + un manifest (adresa, licența, mărimea, SHA-256, data). Fără date personale, fără date de business.

## 4. Ce predai pentru fiecare etapă (un dosar `examene/<etapa>/`)
1. `DEFINITIE.md` — ce înseamnă, măsurabil, „mai bun” la etapa asta; ce NU măsoară examenul.
2. `EXAMEN/` — itemii (din surse publice), formatul, programul de notare (determinist, fără AI), `SHA256SUMS`, proveniența fiecărui item.
3. `SURSE.md` — sursele de date de antrenare în română (și, unde nu există, ce lipsește): licența, mărimea, calitatea, programul de adus și curățat, manifestul.
4. `PRAGURI_PROPUSE.md` — ce cifre ar însemna „crește / parțial / nu crește”, scrise înainte de orice notare; ghicitul tău, cu motivul.
5. `RISCURI.md` — scurgeri examen ↔ date, licențe îndoielnice, părtiniri.
Când un dosar e complet: rândul `PREDARE → kronos:` în `stare/examene.md` (ce e, unde e, sumele). Îl ia supraveghetorul Kronos.

## 5. Regulile de lucru
- O sesiune = un pas întreg din `examene/COADA.md`, în ordine. Programele: Python simplu, fără dependențe grele, cu test; rulează de la zero pe o mașină goală.
- Fiecare sursă: verifici licența la sursă (nu din memorie), notezi adresa și data. Îndoială la licență = nu intră; o scrii la `RISCURI.md`.
- Pornirea și sfârșitul sesiunii: `REGULI.md` §4 și §5, cu ID-ul `examene`. Commit-uri mici, mesajul `examene: <ce>`, autorul „Adriancu91 <adriancu91@users.noreply.github.com>”; la refuz `git pull --rebase`, de cel mult 3 ori; `push --force` interzis.
- Întrebările pentru centru: un rând la Blocaje în starea ta, apoi lucrezi la ce nu e atins de întrebare. Ce cere „da”-ul lui Adrian (`REGULI.md` §7) doar se scrie la Blocaje.
- **Oprirea de siguranță:** dacă trei sesiuni la rând nu termină niciun pas, scrii „OPRIT: necesită analiza centrului” la Blocaje și nu mai începi lucru nou.

## Conectorii (regulă de la centru, 23 dec)
Sesiunea ta poate vedea în lista de unelte conectorii „Cyber Universe OS (puntea)” și „Dispecerul (comenzi)”. **Nu îi folosești niciodată**: prin punte lucrează doar centrul de comandă, iar mesaje către sesiuni trimite doar centrul. „Dispecerul (doar citire)” e permis.
