# L1 — ce se pierde la „deschis și salvat” (documente și foi), lista laboratorului

Scrisă pentru rândul L1 din `COADA-UNELTE.md`. Se ține la zi la fiecare lot. Ordinea reparării e ordinea folosirii.

## Documentele suitei (`.sdoc`) în Documente — P6-TUF-121, `wip/tuf-sdoc`
**Proba e verde:** cele 9 fișiere bune din `suita-os/formate/probe/docs/` ies la fel după salvare. Cele 3 greșite sunt refuzate și rămân nescrise. După editarea unui titlu diferă doar blocul acela.
**Nu se pierde nimic.** Fereastra nu poate însă edita tot ce arată:
| Ce | Azi | De ce / când |
|---|---|---|
| Textul cu cursiv, subliniat, culoare, font, legături, comentarii | arătat cu gri, păstrat; nu se editează | semnele în afară de aldin: lotul următor |
| Listele (cu buline, numerotate) | arătate, păstrate; nu se editează | după semne |
| Tabelele, pozele, casetele, cuprinsul, notele | arătate ca text, păstrate | mai târziu; doar dacă le cere folosirea |
| `updatedAt` | rămâne cel vechi la salvare | ceasul în format ISO |
| Completarea atributelor implicite (proba §10 p. 16) | nu se face; fișierul rămâne exact cum a venit | motivat: mai strict pentru „fără pierderi” |
| Semnul „·” | apare ca pătrat | litera lipsește din fontul OS-ului |

## Foile `.xlsx` — P6-TUF-122, `wip/tuf-foi`
**Proba e verde:** cele 6 foi bune de probă K.G.B. (`office/kgb/testdata/etapa3/files/xlsx`) ies la fel după salvarea prin modulul `kgb-sheets`, în OS: foile, fiecare valoare, fiecare formulă și părțile fișierului. Cele 4 stricate sunt refuzate și nu se scrie nimic pentru ele.
| Ce | Azi | De ce / când |
|---|---|---|
| `.xlsx` deschis în fereastra Tabele | nu încă: Tabele deschide doar CSV | lotul următor de la foi |
| Foile suitei (format propriu) | formatul nu e încă descris de `suita-os` | când apare `suita-os/formate/` |
| Stilurile celulelor (culori, fonturi) | nu sunt în comparație | modulul le păstrează; de adăugat la probă |
## `.docx` — partea 3, după foi
