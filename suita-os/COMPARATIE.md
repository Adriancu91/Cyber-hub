# Fișierele de probă ale suitei față de aplicațiile din OS, azi (pasul 6)

Scris de agentul `suita-os`, 28 dec 2026 (pasul 6 din `suita-os/COADA.md`). Doar descriere scrisă de noi; niciun rând de cod, nici din suită, nici din OS.

**De unde știm.** `laborator-tuf/aplicatii/` nu există. Am luat ce a scris laboratorul în hub: `laborator-tuf/L1-PIERDERI.md`, `jurnal/laborator-tuf.md` (16–24 dec), `stare/laborator-tuf.md` (24 dec) și unirea în `main` din `jurnal/cyber-universe.md` (24 dec, P6-598: `.sdoc`, `.docx`, foile, adnotările PDF). **Nu am rulat OS-ul** (rulez în cloud și nu citesc depozitul OS). Unde rapoartele nu spun nimic, scrie „nespus”, nu „da”.
Depozitul suitei e tot la commitul `56cb20f`, deci probele și descrierile din `suita-os/formate/` sunt la zi.

## Pe scurt
- Formatele proprii ale suitei au **45 de fișiere de probă** (Docs 12, Notițe 8, Sheets 14, Slides 11). Azi, în OS, se deschid **doar cele de la Docs: 12 / 12 se poartă cum trebuie** (9 ies la fel după salvare, 3 sunt refuzate și nu se scrie nimic).
- **Sheets (`.ssheet`), Slides (`.sslides`), Notițe (`.snotes`, `.snote`): 0 deschise**, pentru că în OS încă nu există cititor pentru ele.
- **Neînțelegere de lămurit:** `L1-PIERDERI.md` spune la foi „formatul nu e încă descris de `suita-os`”. **E descris din 23 dec, 19:10**: `formate/sheets.md`, regulile de calcul și cele 527 de funcții în `formate/sheets-formule.md`, 14 probe și `formule.asteptat.json` (197 de rezultate așteptate). Laboratorul a scris rândul la 17:37, înainte să apară.
- La formatele publice, OS-ul stă mai bine: `.docx` dus-întors fără pierderi, `.xlsx` fără pierderi prin modulul foilor (dar fereastra Tabele deschide încă doar CSV), `.pptx` văzut și editat de bază, PDF citit, cu adnotări și formulare.
- Prima oră la Docs (26 de funcții, treapta 1): în OS **3 da, 3 parțial, 10 nu, 10 nespuse** → scorul e **între 17 % și 56 %**, după cum ies cele nespuse.

## Docs (`.sdoc`) → aplicația Documente (P6-TUF-121, în `main` din 24 dec)
| Proba | Ce face suita | Ce face OS-ul azi | Părerea noastră |
|---|---|---|---|
| `minim`, `gol`, `bogat`, `bogat.salvat-de-suita` | deschide, salvează la fel | deschide, salvează la fel | ✓ |
| `ciudat`, `ciudat.salvat-de-suita` | curăță valorile, scrie toate atributele | păstrează fișierul exact cum a venit | ✓ — suita citește la fel ambele variante |
| `golit-nod-necunoscut`, `golit-semn-necunoscut`, `golit-text-gol` | **golește documentul** (defect al suitei) | arată textul și îl păstrează la salvare | ✓ **mai bine decât suita** (lista din `docs.md`, punctul 3, îndeplinită) |
| `refuzat-alt-format`, `refuzat-fara-doc`, `refuzat-nu-e-json` | refuză | refuză, nu scrie nimic | ✓ |
Ce mai e de reparat, mic: `updatedAt` rămâne cel vechi la salvare (suita îl pune la ora salvării); semnul „·” din `bogat.sdoc` apare ca pătrat (lipsește din fontul OS-ului).
Am precizat proba de nestricare (`docs.md` punctul 16 și DOC-063): și „exact fișierul citit” e corect, nu doar varianta cu atributele implicite scrise.

### Prima oră la Docs, funcție cu funcție (după rapoarte)
| Starea în OS | Funcțiile (codurile din `functii/docs.md`) |
|---|---|
| **da** (3) | DOC-002 deschiderea · DOC-030 aldin · DOC-063 salvează |
| **parțial** (3) | DOC-008 import .docx (se deschide și se păstrează; tabelele, pozele, comentariile se văd cu gri, fără editare) · DOC-012 scrisul (doar în paragrafe simple; diacriticele scrise de la tastatură nespuse) · DOC-051 titlurile (textul titlului se editează; schimbarea stilului nespusă) |
| **nu** (10) | DOC-031 cursiv · DOC-032 subliniat · DOC-036 fontul · DOC-037 mărimea · DOC-045 alinierea (toate arătate și păstrate, dar nu se schimbă) · DOC-046 / 047 listele · DOC-074 tabelul · DOC-139 tipărirea (5.4) · DOC-141 export PDF |
| **nespus** (10) | DOC-001 document nou · DOC-013 Enter / Shift+Enter · DOC-014 cursorul · DOC-015 selecția · DOC-016 selectare tot · DOC-018 copiere / lipire · DOC-020 anulare · DOC-064 salvează ca · DOC-065 întrebarea la închidere · DOC-142 export .docx |
Scorul = (da + 0,5 × parțial) / 26: cel puțin (3 + 1,5) / 26 = **17 %**; dacă toate cele nespuse merg, (13 + 1,5) / 26 = **56 %**. Probele lor sunt scrise în `functii/docs.md`, pe aceleași fișiere.

## Sheets (`.ssheet`) → fereastra Tabele și modulul foilor
| Ce | Azi în OS |
|---|---|
| cele 14 probe `.ssheet` | **nu se deschid**: nu există cititor `.ssheet` |
| `formule.ssheet` + `formule.asteptat.json` (197 de rezultate) | nu se pot încerca până nu există cititorul |
| `.xlsx` | dus-întors fără pierderi prin modulul foilor (6 foi bune la fel, 4 stricate refuzate), dar **fereastra Tabele deschide doar CSV** |
Unde e greul: `sheets-formule.md` — virgula zecimală, numele românești ale funcțiilor, erorile, ordinea calculului. Formatele Contabil și Text se pierd azi și în suită (`pierdut-format-contabil-si-text.*`): OS-ul nu trebuie să copieze defectul.

## Slides (`.sslides`) → aplicația Diapozitive
| Ce | Azi în OS |
|---|---|
| cele 11 probe `.sslides` (+ `animatii.asteptat.json`) | **nu se deschid**: nu există cititor `.sslides` |
| `.pptx` | văzut (P6-TUF-96) și editat de bază: textul unei forme, mutat, copiat, șters pagini (P6-TUF-126, trece în QEMU din 24 dec; ramura așteaptă unirea) |
Diapozitive are deja o pagină cu forme, text, liste, poze, tabele și note; `slides.md` arată că `.sslides` ține aceleași lucruri, plus tema și animațiile (`slides-liste.md`).

## Notițe (`.snotes`, `.snote`) → unealta de notițe
| Ce | Azi în OS |
|---|---|
| cele 8 probe (7 `.snotes`, 1 `.snote`, cu dosarul `Notițe-atașamente`) | **nespus**: nicio probă raportată și nu e scris ce fișiere citește unealta de notițe a OS-ului |
Cel mai ușor început: `minim.snote` (o notiță, 5 câmpuri), apoi `minim.snotes` și `gol.snotes`.

## PDF, Imagini, Video
PDF și Imagini nu au format propriu (lucrează pe PDF și pe poze), deci n-au probe aici; ținta lor e lista de funcții (`functii/pdf.md`, `functii/imagini.md`). Aplicația PDF din OS citește, pune adnotări și completează formulare (P6-TUF-124). Video (`.svideo`) nu e încă descris (nu e în coadă).

## Ce lipsește, în ordinea folosirii (informare, nu cerere)
1. **Foile suitei:** un cititor `.ssheet` (`minim`, `gol`, `bogat`), apoi `formule.ssheet` față de cele 197 de rezultate.
2. **Documente:** semnele în afară de aldin, listele, apoi tabelul — lotul următor scris deja de laborator.
3. **Notițe:** `.snote`, apoi `.snotes` cu atașamentele.
4. **Diapozitive:** `.sslides`, pe lângă `.pptx`.

## Lista de verificare pentru cine citește
- ☐ O probă e „trecută” doar dacă un test din OS o rulează; rândurile „nespus” de mai sus nu se socotesc „da”.
- ☐ Comparați ca JSON, nu octet cu octet; `updatedAt` se lasă deoparte.
- ☐ Când apare `laborator-tuf/aplicatii/` sau un raport nou, pagina asta se refăce din el.
