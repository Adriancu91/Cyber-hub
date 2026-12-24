# Biblioteca lui Kronos — planul (scris de centru, 2026-12-24; cererea lui Adrian de la 15:22, C-212)

## De ce
Adrian: „o bibliotecă uriașă pentru Kronos… toate puse pe categorii și seturi de antrenament, curățate și concentrate… Așa vom putea alege ce vrem să învețe Kronos.” Întâi un model care știe **româna și raționamentul**; peste el, **experți**: Kronos medicină, Kronos mecanică, Kronos programator, Kronos avocat ș.a., fiecare cu setul lui pregătit.

## Cum e făcută biblioteca (trei lucruri despărțite)
1. **Catalogul** (în hub): `biblioteca/CATALOG.md` — un rând pe sursă: raftul, limba, licența (citită în pagina sursei), mărimea, calitatea (proba de 20 de texte), cum se aduce, starea (`de verificat` → `rețetă gata` → `adus pe TUF` → `trecut de Kronos`). Fișele lungi: `biblioteca/rafturi/<raft>.md`. Ce nu se poate lua și de ce: `biblioteca/NU-SE-POATE.md`.
2. **Rețetele** (în hub): `biblioteca/retete/<sursa>/` — programul care aduce și curăță, regulile de curățare scrise, testul, manifestul așteptat.
3. **Datele** (NU în hub): pe laptopul TUF, într-un dosar al bibliotecii în afara hub-ului, aduse de Laborator după rețeta verificată de centru. În hub ajung doar manifestele: `biblioteca/manifeste/<sursa>.json` (adresa, licența, data, octeții, SHA-256, numărători pe raft). Prima limită de loc: **100 GB** pe TUF (o schimbă Adrian).

## Harta întreagă
**`biblioteca/HARTA.md`** — toate categoriile (12 trepte, în ordinea învățării) și cele cinci feluri de text de căutat la fiecare. Tabelul de mai jos e doar lista de pornire a lui Adrian, cu locurile unde se caută întâi; catalogul urmează **harta**, treaptă cu treaptă.

## Rafturile (lista lui Adrian, în vorbele lui, plus unde se caută întâi — toate „de verificat” până citești licența)
| Raft | Ce intră | Unde se caută întâi |
|---|---|---|
| discuții | discuții ale oamenilor, întrebare–răspuns | paginile de discuții ale enciclopediei libere în română (deja scoase pe TUF: 9.230 de fire); arhive de întrebări și răspunsuri publicate cu licență liberă (și în engleză, pe domenii) |
| povești, fabule, proverbe | cărți de povești, fabule, proverbe | biblioteca liberă de texte vechi în română (autori în domeniul public), culegerile libere de citate și proverbe |
| filosofie | cărți de filosofie | texte clasice în domeniul public (română; apoi engleză), manuale libere |
| științe | chimie, biologie, fizică, geografie, matematică, algebră | enciclopedia liberă tăiată pe domenii; manualele libere (cele mai multe sunt în engleză); cărțile-manual libere |
| programare | coding | documentații și cărți cu licență liberă; întrebări și răspunsuri pe domeniu; codul cu licențe permisive (Kronos are deja o parte) |
| fapte | fapte din lumea reală, cultură generală | enciclopedia liberă (articolele „de bază”), baza liberă de fapte (doar catalogată: propoziții din fapte ar cere șabloane scrise de noi — întrebare deschisă la Adrian) |
| legi | legi | textele oficiale ale legislației României (de verificat în lege și pe site ce e liber și cum se poate aduna) |
| business, management | business, management | manuale libere (engleză), enciclopedia liberă pe domeniu |
| mecanică, inginerie | mecanică, inginerie | manuale libere, enciclopedia liberă pe domeniu, întrebări și răspunsuri pe domeniu |
| medicină | medicină (pentru „Kronos medicină”: biologie + chimie + medicină) | enciclopedia liberă pe domeniu, manuale libere de anatomie / biologie |
| planificare, raționament | planning, raționament | manuale libere de logică și rezolvare de probleme; ce a adunat agentul `examene` la `SURSE.md` |
| examene | examene pe diverse domenii | **DOAR PENTRU NOTARE**, separat; ale agentului `examene` și ale lui Kronos; aici doar se trec în catalog |

Limbile: **româna întâi**; engleza al doilea (Kronos citește deja și engleză), pe rafturi separate. Niciodată traduceri automate.

## Seturile (ce alege Adrian)
`biblioteca/seturi/<nume>.md`: din ce rafturi e făcut, în ce părți, cât e, ce lipsește. De pornire:
- **baza** = română (ce are Kronos azi) + raționament + discuții;
- **Kronos programator** = baza + programare + planificare + matematică;
- **Kronos medicină** = baza + biologie + chimie + medicină;
- **Kronos mecanică** = baza + inginerie + fizică + mecanică + planificare;
- **Kronos avocat** = baza + legi + raționament.
Un set e o **propunere**: intră în antrenare doar cu hotărârea lui Adrian, după filtrul lui Kronos față de examene.

## Etapele
- **B0 — ce avem deja:** datele de azi ale lui Kronos, ce a scos Laboratorul pe TUF, uneltele gata.
- **B1 — catalogul:** sursele pe rafturi, cu licența citită; ordinea după (cât ajută acum) × (cât de limpede e licența) × (cât de ușor se aduce).
- **B2 — primele rafturi din ce e deja pe TUF:** enciclopedia liberă tăiată pe domenii (551.002 articole) și discuțiile.
- **B3… — raft cu raft:** rețetă → probă mică → verificarea centrului → aducerea pe TUF → manifest → `PREDARE → kronos`.
- **B9 — seturile:** fișele seturilor, cu mărimi măsurate.
