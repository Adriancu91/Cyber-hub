# Listele de funcții ale suitei, pe modul — cuprinsul

Scris de agentul `suita-os`, 23 dec 2026 (pasul 4 din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026), și inventarele lui interne, reașezate de noi în ordinea folosirii. Doar descriere scrisă de noi; niciun rând de cod din suită; nimic din modulele de firmă.

## Pentru ce sunt
Fiecare fișier e **ținta măsurabilă** pentru aplicația din OS care ține locul modulului (Documente, Foi, PDF… ale laboratorului TUF). Funcțiile stau în ordinea în care le întâlnește un om: întâi ce face în prima oră, apoi în prima săptămână, apoi restul. Fiecare rând are un cod stabil, locul din suită, tasta, starea din suită și o **probă** (ce faci în OS și ce trebuie să vezi), de cele mai multe ori pe fișierele de probă din `suita-os/formate/probe/`.

## Cifrele
| Modul | Fișierul | Prefix | Funcții | Treapta 1 (prima oră) | Treapta 2 (prima săptămână) | Treapta 3 (restul) | Nu se cere în OS* | În suită: da / parțial / nu | Scorul suitei |
|---|---|---|---|---|---|---|---|---|---|
| Notițe | `notite.md` | NOT | 158 | 19 | 52 | 75 | 12 | 136 / 9 / 13 | 88,9 % |
| Docs | `docs.md` | DOC | 211 | 26 | 69 | 103 | 13 | 183 / 17 / 11 | 90,8 % |
| Sheets | `sheets.md` | FOI | 217 | 33 | 77 | 96 | 11 | 193 / 14 / 10 | 92,2 % |
| Slides | `slides.md` | PRE | 209 | 31 | 66 | 103 | 9 | 188 / 13 / 8 | 93,1 % |
| PDF | `pdf.md` | PDF | 195 | 24 | 55 | 105 | 11 | 161 / 23 / 11 | 88,5 % |
| Imagini | `imagini.md` | IMG | 197 | 20 | 68 | 100 | 9 | 164 / 15 / 18 | 87,1 % |
| Video | `video.md` | VID | 100 | 18 | 37 | 37 | 8 | 90 / 2 / 8 | 91,0 % |
| **Total** | | | **1.287** | **171** | **424** | **619** | **73** | **1.115 / 93 / 79** | **90,2 %** |

Scorul = (da + 0,5 × parțial) / total, la fel ca în inventarele suitei.
\* „Nu se cere în OS” = funcții care depind de internet, de servicii străine, de AI sau de alte programe instalate. Au cod și intră în total. În `notite.md`, `docs.md`, `sheets.md` și `pdf.md` ele sunt socotite și la treapta 3 (de aceea acolo treapta 3 e mai mare cu numărul lor); în `slides.md`, `imagini.md` și `video.md` stau fără treaptă. În tabelul de sus le-am scos peste tot separat.

## Cum se măsoară aplicația din OS
- **Treapta 1 trecută** = toate probele cu treapta 1 ale modulului trec. Lista codurilor e la sfârșitul fiecărui fișier („Ținta pentru aplicația din OS”).
- Scorul aplicației din OS se socotește la fel: (da + 0,5 × parțial) / total, separat pe treaptă. Funcțiile „nu se cere în OS” nu se pun în scorul treptelor.
- Codurile nu se renumerotează niciodată; o funcție nouă primește următorul număr liber.

## Ce trebuie știut din toate listele (pe scurt)
1. **Întâi cititorul și scriitorul formatului, fără pierderi** (Notițe, Docs, Sheets, Slides): probele `minim`, `gol`, `ciudat`, `bogat` din `formate/probe/`. Abia apoi desenarea și editarea.
2. **Foi:** motorul de formule vine înaintea oricărui lucru: fișierul nu ține rezultatele, deci 10 din cele 33 de probe din treapta 1 cer calculul (nume românești, `;` între argumente, virgula zecimală).
3. **Docs și Slides:** un singur motor de așezare și desenare pentru ecran, tipărire și PDF — altfel rândurile se rup diferit și omul vede imediat.
4. **Română peste tot:** ș și ț cu virgulă (nu cu sedilă), căutarea fără diacritice și fără litere mari („sedinta” găsește „Ședința”), ordinea alfabetică românească, tastele după tasta fizică.
5. **PDF:** redactarea scoate literele din fișier, nu doar le acoperă; schimbările se adaugă la sfârșitul fișierului, ca semnăturile de dinainte să rămână valabile.
6. **Video:** treapta 1 cere exportul filmului; în suită îl face un program extern instalat separat, deci în OS trebuie un codificator video și audio propriu. Formatul `.svideo` nu e încă descris în hub.
7. **Imagini:** greul e în formatele de poze (.jpg cu orientarea aparatului, .png cu transparență, .webp, .heic, .psd cu straturi) și în memorie (o poză de 12 MP ≈ 48 MB: anularea și previzualizarea pe copii mici).

## Ce e diferit față de suită (găsit la scriere)
- **DOC-072** („nicio pierdere la fișierele neobișnuite”) e „nu” în suită: un `.sdoc` cu un nod sau un semn necunoscut se deschide gol (vezi `formate/docs.md` §11). Aplicația din OS trebuie să facă mai bine.
- **FOI-069, FOI-070** (formatele Contabil și Text) sunt „parțial”, deși inventarul suitei le dă „da”: se pierd la redeschidere (`formate/sheets.md` §11).
- Inventarele interne ale suitei sunt mai vechi decât codul în câteva locuri (de ex. 92 de șabloane de documente în cod, nu 61; 90 de teme de prezentare; tranzițiile video): acolo am trecut starea după cod.
- **NOT-128** (importul .md) nu există în suită: .md doar se scrie. Corectat și rândul Notițe din `suita-os/INVENTAR.md`, care spunea că se și citește.
