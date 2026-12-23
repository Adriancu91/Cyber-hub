# Funcțiile modulului PDF (Cyber Office Studio), în ordinea folosirii

Scris de agentul `suita-os`, 23 dec 2026 (pasul 4 din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026), și inventarele lui interne. Doar descriere scrisă de noi; niciun rând de cod din suită.
Formatul fișierului: modulul n-are format propriu: lucrează direct pe PDF.

## Pe scurt
- 195 de funcții, în 14 etape, așezate cum le folosește un om: întâi ce face în prima oră, apoi în prima săptămână, apoi restul.
- În suită azi: da 161, parțial 23, nu 11 (scor (da + 0,5 × parțial) / total = 88,5 %).
- Treapta 1 (prima oră): 24 de funcții · Treapta 2 (prima săptămână): 55 · Treapta 3 (restul): 116.
- Totul se face pe fișierul PDF al omului, care vine din alte programe: cititorul din OS trebuie să deschidă PDF-uri reale (fonturi încorporate, pagini rotite, fișiere cu parolă, formulare), nu doar pe cele făcute de el.
- Ce schimbă omul (note, semnături, câmpuri completate) se scrie înapoi ca adnotări PDF standard, adăugate la fișier, ca să se vadă și în alte programe și să nu strice semnăturile digitale de dinainte.
- Româna: căutarea trebuie să găsească „sedinta” în „ședința”, textul scris peste pagină cere fonturi cu ș ț ă î â, iar OCR-ul cere datele limbii române.
- Partea grea pentru OS e desenarea paginilor (fonturi, imagini, culori) și scrierea PDF-ului; restul (pagini, formulare, comprimare) se sprijină pe ele.

## Cum se citește
- **Cod**: stabil, nu se renumerotează niciodată (PDF-001 …). O funcție nouă primește următorul număr liber.
- **În suită**: da / parțial / nu — cum e azi în suită (după inventarele interne, verificat în cod unde era îndoială).
- **Treapta**: 1 = prima oră (fără ea omul se oprește), 2 = prima săptămână, 3 = restul.
- **Proba**: cum verifici în OS că funcția merge, într-o propoziție măsurabilă (ce faci, ce trebuie să vezi). Pentru PDF nu există încă un dosar de probe în `suita-os/formate/probe/`; probele cer PDF-uri obișnuite: „PDF-ul de 3 pagini” (text cu diacritice, pe 3 pagini), „formularul” (câmpuri de text, bife, o listă) și „scanarea” (o pagină fotografiată, fără text).

## Etapa 1 — Deschiderea și citirea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-001 | Deschiderea unui PDF | Deschide un PDF din butoane sau trăgându-l în fereastră. | Acasă → PDF → 📂 Deschide fișier; Începe → Deschide PDF | Ctrl+O | da | 1 | Deschizi PDF-ul de 3 pagini: prima pagină apare cu textul și diacriticele corecte. |
| PDF-002 | Derularea și trecerea la altă pagină | Derulează paginile sau trece la pagina următoare / dinainte ori la un număr anume. | căsuța Pagina, jos | PageDown / PageUp, Ctrl+Shift+N | da | 1 | Scrii 3 în căsuța Pagina: se vede pagina 3; PageUp duce la 2. |
| PDF-003 | Mărire și micșorare | Mărește, micșorează, potrivește pe lățime sau pagina întreagă. | bara de jos → Lățime / Pagină întreagă | Ctrl++ / Ctrl+-, Ctrl+0 / Ctrl+1 / Ctrl+2 | da | 1 | Ctrl+2: pagina umple lățimea; Ctrl+0: pagina întreagă încape pe ecran. |
| PDF-004 | Miniaturile paginilor | Vede paginile mici în stânga și sare la una cu un clic. | Panouri și instantaneu → Miniaturi | — | da | 1 | Clic pe a treia miniatură a PDF-ului de 3 pagini: se vede pagina 3. |
| PDF-005 | Fișiere recente | Redeschide un PDF folosit de curând. | Acasă → Fișiere recente | — | da | 2 | Închizi și redeschizi suita: PDF-ul de 3 pagini e în recente; clic îl deschide. |
| PDF-006 | Mai multe PDF-uri în file | Ține mai multe PDF-uri deschise, fiecare în fila lui, și le regăsește la pornire. | filele de sus | — | da | 2 | Deschizi două PDF-uri: două file; după repornire sunt tot acolo. |
| PDF-007 | Moduri de afișare | Vede o pagină, două alăturate, cu copertă sau derulare continuă. | Vizualizare → Pagini → Afișare | — | da | 2 | „Două pagini”: paginile 1 și 2 stau alături; alegerea rămâne la redeschidere. |
| PDF-008 | Cuprinsul (semnele de carte) | Sare la un capitol din cuprinsul PDF-ului. | Panouri și instantaneu → Cuprins | — | da | 2 | Pe un PDF cu cuprins, clic pe al doilea capitol duce la pagina lui. |
| PDF-009 | Legături în pagină | Dă clic pe o legătură din PDF: duce la pagină sau deschide adresa după întrebare. | clic pe legătură | — | da | 2 | Clic pe o adresă web din pagină: întrebarea „Deschizi legătura?” cu adresa, apoi navigatorul. |
| PDF-010 | Adnotările existente | Vede notele, evidențierile și desenele puse de alte programe. | automat | — | da | 1 | Un PDF cu o notă și o evidențiere de la alt program: amândouă se văd la locul lor. |
| PDF-011 | PDF cu parolă | Deschide un PDF cu parolă, scriind parola cerută. | fereastra care cere parola | — | da | 1 | Un PDF cu parola „1234”: se deschide doar cu ea; altă parolă dă mesaj. |
| PDF-012 | Ecran complet | Vede doar paginile, pe tot ecranul. | Vizualizare → ⛶ | Ctrl+L, Esc | da | 2 | Ctrl+L: paginile umplu ecranul; Esc revine. |
| PDF-013 | Doar pagina | Ascunde barele și lasă numai pagina. | ☰ → Doar pagina | Ctrl+H | da | 3 | Ctrl+H: dispar barele; Ctrl+H din nou le aduce. |
| PDF-014 | Rotirea vederii | Întoarce pagina doar pe ecran, fără să schimbe fișierul. | Vizualizare → ⤾ Rotește vederea | Ctrl+Shift++ / Ctrl+Shift+- | da | 2 | Rotești vederea și salvezi: fișierul salvat are paginile drepte. |
| PDF-015 | Citire noaptea | Vede paginile cu culorile inversate, doar pe ecran. | Vizualizare → Citire → 🌙 | — | da | 3 | 🌙: fundal închis, text deschis; fișierul salvat rămâne neschimbat. |
| PDF-016 | Text reașezat | Citește textul paginii într-o coloană, cu literă mai mare, pe ecran mic. | Vizualizare → Citire → 📰 | Ctrl+4 | da | 3 | Pe PDF-ul de 3 pagini, 📰 arată textul paginii într-o coloană; A+ îl mărește. |
| PDF-017 | Citire cu voce tare | Ascultă pagina citită cu voce. | Vizualizare → Citire → 🔊 | — | da | 3 | 🔊 pe prima pagină: se aude textul ei, în română dacă vocea există. |
| PDF-018 | Lupă și ansamblu | Mărește locul de sub maus sau vede pagina mică cu zona văzută. | Vizualizare → Ajutoare → Lupă / 🗺 | Esc | da | 3 | Lupă ×3: zona de sub maus apare de 3 ori mai mare; clic în 🗺 mută vederea. |
| PDF-019 | Două vederi și ecran împărțit | Vede două PDF-uri alăturate sau două locuri din același PDF. | Vizualizare → ◫ Două vederi | — | da | 3 | ◫: în dreapta se derulează la pagina 3, în stânga rămâne pagina 1. |
| PDF-020 | Rigle, grilă și ghidaje | Pune rigle în cm, grilă și ghidaje de care se lipesc elementele. | Vizualizare → Ajutoare → 📏 Rigle… | — | da | 3 | Tragi un ghidaj din riglă la 5 cm: o semnătură mutată lângă el se lipește de el. |
| PDF-021 | Straturi | Arată sau ascunde straturile unui PDF care le are. | Vizualizare → Panouri → 🗂 Straturi | — | da | 3 | Pe un PDF cu două straturi, debifezi unul: dispare de pe ecran, fișierul neschimbat. |
| PDF-022 | Formularele dinamice (XFA) | Vede formularele dinamice de stat așa cum au fost făcute. | automat la deschidere | — | da | 2 | Un formular dinamic se deschide cu câmpurile și textele lui, nu cu o pagină goală. |

## Etapa 2 — Căutarea și copierea textului
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-023 | Căutare în PDF | Caută un cuvânt și trece de la o potrivire la alta, fără grijă de diacritice. | Panouri și instantaneu → Caută | Ctrl+F, F3 / Shift+F3 | da | 1 | Cauți „sedinta” în PDF-ul de 3 pagini: găsește „ședința” pe pagina ei, evidențiat. |
| PDF-024 | Căutare exactă | Caută doar cu litere mari exacte și diacritice (Aa) sau cuvinte întregi (ab). | bara de căutare → Aa / ab | — | da | 3 | Cu „ab”, „casa” nu mai găsește „casele”; cu Aa, „Casa” nu găsește „casa”. |
| PDF-025 | Selectarea și copierea textului | Alege text din pagină și îl copiază, cu diacritice. | tragere peste text | Ctrl+C | da | 1 | Copiezi un rând cu „ș” și „ț” și îl lipești în Notițe: aceleași litere. |
| PDF-026 | Instantaneu | Copiază o zonă din pagină ca poză. | Panouri și instantaneu → 📷 | — | da | 2 | Tragi un dreptunghi pe pagină și lipești în Notițe: apare poza zonei, clară. |

## Etapa 3 — Adnotările
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-027 | Evidențiere | Trage peste text ca să-l coloreze galben. | Adăugare comentarii → Comentariu → ▭ Evidențiere | U (dacă e pornită tasta simplă) | da | 1 | Evidențiezi un rând și salvezi: în alt program de PDF apare ca evidențiere. |
| PDF-028 | Subliniere și tăiere | Subliniază sau taie textul de scos. | Adăugare comentarii → Comentariu | U (apăsat din nou) | da | 2 | Tai un cuvânt și salvezi: apare ca tăiere, nu ca desen. |
| PDF-029 | Notă lipicioasă | Lipește un bilețel cu text pe pagină. | Adăugare comentarii → Comentariu → Notă | S (tasta simplă) | da | 1 | Pui o notă „de verificat” și salvezi: la redeschidere nota e la locul ei, cu textul. |
| PDF-030 | Casetă de text | Scrie un comentariu într-o casetă pe pagină. | Adăugare comentarii → Comentariu | X (tasta simplă) | da | 2 | Pui o casetă cu „OK” și salvezi: textul se vede și în alt program. |
| PDF-031 | Casetă cu săgeată | Scrie un comentariu cu o săgeată spre locul arătat. | Adăugare comentarii → ↗ Casetă cu săgeată | — | da | 3 | Muți caseta: săgeata rămâne pe locul arătat. |
| PDF-032 | Corecturi: inserare și înlocuire text | Arată unde lipsește text sau ce text vechi se înlocuiește cu altul. | Adăugare comentarii → ‸ Inserare text / Înlocuire text | — | da | 3 | Înlocuiești „luni” cu „marți”: „luni” tăiat și „marți” într-un singur comentariu. |
| PDF-033 | Desen liber | Desenează cu mausul pe pagină (încercuiri, săgeți). | Adăugare comentarii → Desen | D (tasta simplă) | da | 2 | Încercuiești un cuvânt și salvezi: cercul e acolo la redeschidere. |
| PDF-034 | Radieră pentru desen | Șterge doar bucata atinsă din desenul liber. | Adăugare comentarii → Desen → ⌫ Radieră | — | da | 3 | Treci radiera prin mijlocul unei linii: rămân cele două capete. |
| PDF-035 | Forme simple | Trage dreptunghi, elipsă, linie sau săgeată. | Adăugare comentarii → Desen → Forme | — | da | 2 | Tragi un dreptunghi roșu și salvezi: apare ca dreptunghi în alt program. |
| PDF-036 | Nor, poligon și polilinie | Încercuiește o zonă cu nor sau trage o formă din mai multe colțuri. | Adăugare comentarii → Desen → Forme → ☁ / ⬠ / ⌇ | dublu clic închide | da | 3 | Patru clicuri și dublu clic: un nor cu marginea ondulată. |
| PDF-037 | Ștampile gata făcute | Pune PLĂTIT, PRIMIT, APROBAT…, cu data și, la cerere, ora și numele. | Adăugare comentarii → Ștampile | — | da | 2 | Ștampila PRIMIT cu „ora”: sub ea scrie data și ora punerii. |
| PDF-038 | Ștampile proprii | Face o ștampilă din poza ei și o păstrează pentru data viitoare. | Ștampile → ＋ Ștampilă nouă din imagine… | — | da | 3 | Faci o ștampilă dintr-un PNG transparent: după repornire e în „Ștampilele mele”. |
| PDF-039 | Fișier pe pagină | Pune un fișier la o agrafă pe pagină. | Adăugare comentarii → Text și fișiere → 📎 Fișier pe pagină… | — | da | 3 | Pui un .txt la o agrafă și salvezi: agrafa se vede, fișierul se scoate întreg. |
| PDF-040 | Comentariu audio | Înregistrează un comentariu vorbit pe pagină. | Adăugare comentarii → 🎤 Comentariu audio | — | da | 3 | 5 secunde înregistrate: la agrafă se aude înregistrarea de ~5 s. |
| PDF-041 | Culoare, grosime, opacitate | Alege culoarea, grosimea liniei și cât de opac e comentariul. | Adăugare comentarii → Aspect | — | da | 2 | O evidențiere verde la 60 %: textul de dedesubt se vede prin ea. |
| PDF-042 | Mutarea și ștergerea comentariilor | Mută, mărește sau șterge un comentariu, și pe cele din alte programe. | clic pe comentariu; clic dreapta → 🗑 | Delete | da | 2 | Ștergi nota pusă de alt program și salvezi: nota și răspunsurile ei dispar. |
| PDF-043 | Lista comentariilor | Vede toate comentariile (autor, dată, text), le filtrează și sare la ele. | Panouri și instantaneu → 💬 | — | da | 2 | PDF cu 3 comentarii pe pagini diferite: lista are 3; clic pe ultimul duce la pagina lui. |
| PDF-044 | Răspunsuri și stare | Răspunde la un comentariu și îl marchează acceptat, respins sau bifat. | 💬 → ↩ Răspunde; Stare | — | da | 3 | Răspunzi și pui „Acceptat”: în listă răspunsul stă sub comentariu, cu starea. |
| PDF-045 | Comentarii în fișier separat | Scoate comentariile într-un .xfdf / .fdf și le pune în altă copie a PDF-ului. | 💬 → ⇩ Exportă / ⇧ Importă comentarii… | — | da | 3 | Exporți 3 comentarii și le imporți în copia curată: apar toate 3, fără dubluri. |
| PDF-046 | Rezumatul comentariilor | Face un PDF cu paginile comentate și lista comentariilor alături. | 💬 → 📄 Rezumat PDF… | — | da | 3 | Pentru 3 comentarii: PDF nou cu numerele 1–3 pe pagini și lista lor alături. |

## Etapa 4 — Completarea formularelor
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-047 | Completarea câmpurilor | Scrie în câmpurile formularului, bifează, alege din liste. | clic în câmp | Tab | da | 1 | În formular scrii „Ionescu”, bifezi o căsuță și salvezi: în alt program valorile sunt acolo. |
| PDF-048 | Text oriunde pe pagină | Scrie text pe un formular fără câmpuri (aldin, cursiv, culoare, mărime). | Semnează… → text | X (tasta simplă) | da | 1 | Scrii „Ștefan Țăranu” pe scanare și salvezi: se vede la loc, cu diacritice. |
| PDF-049 | Bifă, X și data | Pune un ✓, un ✗ sau data de azi pe pagină. | Completare și semnare → Completează | — | da | 1 | Pui data pe formular: apare data de azi în forma zz.ll.aaaa. |
| PDF-050 | Completare din profil | Pune singur numele, adresa și celelalte date ale lui, ținute pe calculator. | Completare și semnare → Completează din profil | — | da | 2 | Cu profilul completat, formularul primește numele în câmpul „Nume”. |
| PDF-051 | Calculele și verificarea câmpurilor | Vede totalurile calculate singure și valorile greșite refuzate. | automat la completare | — | da | 2 | Un formular cu două sume și un total: scrii 10 și 5, totalul arată 15. |
| PDF-052 | Golirea formularului | Șterge tot ce a scris în câmpuri. | fila Formular → Golește formularul | Ctrl+Z | da | 3 | Golești formularul completat: câmpurile sunt goale; Ctrl+Z le readuce. |
| PDF-053 | Aplatizarea formularului | Face din câmpuri text fix, care nu se mai poate schimba. | fila Formular → Aplatizează formularul | — | da | 3 | După aplatizare și salvare, alt program nu mai găsește câmpuri, dar textul se vede. |
| PDF-054 | Datele formularului în alt fișier | Salvează valorile în .xfdf / .fdf / .csv și le pune la loc în formularul gol. | fila Formular → ⇩ Datele / ⇧ Importă datele… | — | da | 3 | Exporți datele în .csv și le imporți în formularul gol: aceleași valori. |
| PDF-055 | Formulare dinamice completate | Completează și salvează formulare dinamice, cu datele lor în .xml. | fila Formular | — | parțial | 2 | Completezi un formular dinamic, salvezi și redeschizi: valorile sunt acolo; câmpurile obligatorii goale ies cu roșu. |
| PDF-056 | Formulare adunate într-un tabel | Adună răspunsurile din mai multe formulare completate într-un .csv. | Creare PDF → Adună formulare… | — | da | 3 | Trei formulare completate: un .csv cu 3 rânduri, câte unul pe fișier. |

## Etapa 5 — Semnătura
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-057 | Semnătură desenată | Își desenează semnătura și o pune pe pagină; data viitoare e gata. | Panouri și instantaneu → Semnează… | — | da | 1 | Desenezi semnătura, o pui și salvezi; la al doilea PDF semnătura e gata, fără desenat. |
| PDF-058 | Semnătură scrisă | Își scrie numele cu un font de mână, ca semnătură. | Semnează… → ⌨ Scrie | — | da | 2 | Scrii „Ana Pop”: apare scris de mână pe pagină. |
| PDF-059 | Semnătură din poză | Pune poza semnăturii scanate, cu fundal transparent. | Editare PDF → Conținut → 🖼 Imagine… | — | da | 2 | Un PNG cu semnătură transparentă pus pe text: textul se vede printre litere. |
| PDF-060 | Mutarea și schimbarea semnăturii | Mută, mărește sau scoate semnătura pusă, și după salvare. | clic pe semnătură | Delete | da | 2 | Muți semnătura 2 cm mai jos, salvezi și redeschizi: e la noul loc. |
| PDF-061 | Altă semnătură | Uită semnătura ținută minte și o desenează din nou. | Completare și semnare → Altă semnătură | — | da | 3 | După „Altă semnătură”, Semnează… cere din nou desenul. |
| PDF-062 | Inițiale pe fiecare pagină | Pune inițialele mic în colțul fiecărei pagini (parafare). | Completare și semnare → ✍ Inițiale… | — | da | 3 | Pe PDF-ul de 3 pagini: inițialele apar jos în dreapta pe toate 3, câte o dată. |
| PDF-063 | Semnătură digitală cu certificat | Semnează cu certificatul lui (fișier .pfx / .p12 sau token), vizibil sau nu. | Completare și semnare → 🔏 Semnează digital… | — | da | 2 | Semnezi cu un .pfx de probă: verificarea arată ✓ validă și numele din certificat. |
| PDF-064 | ID digital propriu | Își face un certificat propriu pentru semnat și îl exportă (.cer). | 🔏 Semnează digital… → ID nou | — | da | 3 | Faci un ID cu parolă, semnezi cu el: verificarea arată ✓ și „autosemnat”. |
| PDF-065 | Marca temporală | Adaugă la semnătură ora certă de la un server ales. | 🔏 Semnează digital… → Adaugă marca temporală | — | da | 3 | Cu un server de test, panoul de semnături arată ⏱ ora mărcii, verificată. |
| PDF-066 | Certificarea documentului | Semnează ca autor și spune ce se mai poate schimba după (nimic, formular, comentarii). | 🔏 Semnează digital… → Felul: certifică | — | da | 3 | Certificat cu „nimic”: panoul de semnături arată că nu se mai permit schimbări. |
| PDF-067 | Verificarea semnăturilor | Vede cine a semnat, când, cu ce certificat și dacă PDF-ul s-a schimbat după. | Completare și semnare → Verifică → 🖋 Semnături | — | da | 2 | Schimbi un octet în PDF-ul semnat: verificarea arată ✗ schimbat după semnare. |
| PDF-068 | Semnarea oricărui fișier | Semnează digital un .docx sau o arhivă, cu semnătura în .p7s alături. | Completare și semnare → 🔏 Semnează un fișier (.p7s)… | — | da | 3 | Semnezi un .txt: apare .p7s-ul lângă el; verificarea lui arată ✓. |
| PDF-069 | Verificarea unui fișier semnat primit | Verifică un .p7s sau .p7m primit și scoate fișierul din .p7m. | Completare și semnare → 🔍 Verifică un fișier semnat… | — | da | 3 | Deschizi un .p7m cu un PDF în el: semnătura ✓ și PDF-ul se deschide. |

## Etapa 6 — Salvarea și tipărirea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-070 | Salvare | Salvează peste fișier, cu o copie de siguranță a variantei de dinainte. | 💾 / Salvează | Ctrl+S | da | 1 | Pui o notă, Ctrl+S, redeschizi: nota e acolo; în Versiuni e varianta fără notă. |
| PDF-071 | Salvează ca | Salvează ca fișier nou, originalul rămânând neschimbat. | Salvează ca… | Ctrl+Shift+S | da | 1 | Salvezi ca „copie.pdf”: originalul are aceeași mărime și dată ca înainte. |
| PDF-072 | Anulare și refacere | Anulează ultima schimbare (pagini, comentarii, text) și o reface. | ↶ / ↷ | Ctrl+Z / Ctrl+Y | da | 1 | Ștergi pagina 2, Ctrl+Z: sunt din nou 3 pagini; Ctrl+Y: iar 2. |
| PDF-073 | Tipărire | Tipărește tot, doar pagina curentă sau un interval, cu sau fără comentarii. | Tipărește | Ctrl+P | da | 1 | Tipărești „2-3” din PDF-ul de 3 pagini: ies 2 foi, paginile 2 și 3. |
| PDF-074 | Pagini pe foaie, broșură și poster | Pune 2–16 pagini pe o foaie, face broșură de îndoit sau un poster pe mai multe foi. | Organizare pagini → Formă → Pagini pe foaie… | — | da | 3 | 4 pe foaie din PDF-ul de 3 pagini: o pagină A4 cu cele 3 micșorate. |
| PDF-075 | Comprimare | Micșorează PDF-ul (pozele, scanările) pe niveluri sau sub o mărime aleasă. | Comprimă… | — | da | 2 | O scanare de 8 MB cu ținta „sub 2 MB”: rezultatul are sub 2 MB și se citește. |
| PDF-076 | Optimizarea structurii | Scoate fonturile și obiectele nefolosite și dublurile, fără să schimbe ce se vede. | Comprimă… → 🧹 Optimizează structura | — | parțial | 3 | PDF cu aceeași siglă pe 3 pagini în trei copii: după optimizare, mai mic, aceleași pagini. |
| PDF-077 | Ce ocupă loc | Vede din ce e făcută mărimea fișierului (poze, fonturi, atașamente), cu sfat. | Comprimă… → 📊 Ce ocupă loc? | — | da | 3 | O scanare: raportul arată pozele ca partea cea mai mare. |
| PDF-078 | Optimizare pentru web | Face PDF-ul să se deschidă repede, pagină cu pagină, de pe internet. | Comprimă… → 🌐 Optimizează pentru web | — | da | 3 | Rezultatul e marcat ca liniarizat și se deschide la fel, cu aceleași pagini. |
| PDF-079 | Trimitere prin e-mail | Deschide un mesaj nou cu PDF-ul atașat, gata de trimis. | ✉ Trimite prin e-mail… | — | da | 2 | Mesaj nou cu PDF-ul atașat, cu notele puse, fără destinatar; nimic nu pleacă singur. |

## Etapa 7 — Paginile
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-080 | Rotirea paginilor | Întoarce pagina sau paginile alese cu 90°. | Organizare pagini → Rotire → ⟲ / ⟳ | Ctrl+Shift+R | da | 1 | Rotești pagina 2 și salvezi: în alt program pagina 2 e culcată, celelalte drepte. |
| PDF-081 | Ștergerea paginilor | Scoate pagina curentă sau paginile alese. | Organizare pagini → Șterge pagina | Ctrl+Shift+D | da | 1 | Ștergi pagina 2 din PDF-ul de 3 pagini: rămân 2, fostele 1 și 3. |
| PDF-082 | Mutarea paginilor | Schimbă ordinea paginilor trăgând miniaturile sau cu ↑ ↓. | miniaturi; Organizare pagini → ↑ / ↓ | — | da | 1 | Tragi pagina 3 înaintea paginii 1: ordinea devine 3, 1, 2 și rămâne după salvare. |
| PDF-083 | Alegerea mai multor pagini | Alege mai multe pagini deodată, ca să le rotească, șteargă sau extragă. | miniaturi | Ctrl+clic, Shift+clic | da | 2 | Shift+clic pe 1 și 3: trei pagini alese; ⟳ le rotește pe toate. |
| PDF-084 | Pagină goală | Pune o pagină albă după pagina curentă. | Organizare pagini → ＋ Pagină goală | Ctrl+Shift+I | da | 2 | Pe pagina 1, Ctrl+Shift+I: 4 pagini, a doua albă. |
| PDF-085 | Duplicarea paginilor | Face o copie a paginii chiar după ea. | Organizare pagini → ⧉ Duplică | — | da | 3 | Duplici pagina 1: paginile 1 și 2 sunt la fel, 4 în total. |
| PDF-086 | Pagini din alt PDF | Adaugă paginile alese din alt PDF, la sfârșit, înainte sau după pagina curentă, ori le înlocuiește. | Organizare pagini → Adaugă / Înlocuiește din PDF… | — | da | 2 | Pui pagina 1 din alt PDF după pagina 2: 4 pagini, a treia cea nouă. |
| PDF-087 | Extragerea paginilor | Salvează doar unele pagini ca PDF nou. | Organizare pagini → Extrage / Împarte… | — | da | 1 | Extragi „2-3”: PDF nou cu 2 pagini; originalul are tot 3. |
| PDF-088 | Împărțirea PDF-ului | Taie PDF-ul în bucăți: la fiecare N pagini, pe capitole sau după mărime. | Organizare pagini → Extrage / Împarte… | — | da | 2 | „La fiecare 1 pagină” pe PDF-ul de 3 pagini: 3 fișiere, câte o pagină. |
| PDF-089 | Unirea PDF-urilor | Pune mai multe PDF-uri unul după altul, în ordinea aleasă. | Creare PDF → ⧉ Combină… | — | da | 1 | Uniți PDF-ul de 3 pagini cu altul de 2: un PDF de 5, în ordinea din listă. |
| PDF-090 | Unirea cu alegerea paginilor | La unire alege ordinea fișierelor și paginile din fiecare. | Creare PDF → ⧉ Combină… | — | da | 2 | La primul PDF scrii „1, 3”: rezultatul începe cu paginile 1 și 3. |
| PDF-091 | Decuparea paginilor | Lasă din pagină doar o zonă (fără marginile negre ale scanării). | Organizare pagini → ✂ Decupează | Ctrl+Shift+T | da | 2 | Decupezi jumătatea de sus a scanării: pagina arată doar acea jumătate. |
| PDF-092 | Mărimea paginilor | Aduce toate paginile la A4, A5, A3, Letter sau Legal, cu conținutul potrivit. | Organizare pagini → Formă → Mărimea paginilor… | — | da | 3 | Un PDF cu o pagină A3 și una A5, la A4: amândouă A4, conținutul centrat. |
| PDF-093 | Etichetele paginilor | Numerotează paginile cu i, ii, iii pentru început și 1, 2, 3 apoi. | Organizare pagini → Formă → Etichete de pagină… | — | da | 3 | Pagina 1 = „i”, de la 2 „1”: căsuța Pagina arată „i” pe prima pagină. |
| PDF-094 | Scoaterea paginilor goale | Scoate paginile albe dintr-o scanare. | Organizare pagini → ⌫ Elimină paginile goale | — | da | 3 | Un PDF de 4 pagini cu a treia albă: rămân 3. |

## Etapa 8 — Crearea PDF-urilor
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-095 | Poze → PDF | Face un PDF din poze sau scanări (JPG, PNG, TIFF, HEIC, BMP, GIF). | Creare PDF → Imagini → PDF… | — | da | 1 | Trei poze JPG: PDF de 3 pagini, câte o poză pe pagină, în ordinea aleasă. |
| PDF-096 | PDF nou gol | Începe un PDF cu o pagină A4 albă, pe care scrie. | Începe → PDF nou | — | da | 2 | PDF nou: o pagină A4 albă, gata de scris cu Semnează…. |
| PDF-097 | Din clipboard | Face un PDF din poza sau textul copiat. | Începe → Din clipboard | Ctrl+V (fără PDF deschis) | da | 3 | Copiezi o captură de ecran, Ctrl+V în PDF gol: PDF nou cu poza. |
| PDF-098 | Din scanner | Scanează o pagină direct într-un PDF nou sau la capătul celui deschis. | Creare PDF → 📠 Din scanner… | — | parțial | 2 | Scanezi două foi, una după alta: PDF de 2 pagini. |
| PDF-099 | Text → PDF | Face PDF dintr-un .txt sau .rtf, cu diacritice și formatare. | Creare PDF → Text → PDF… | — | da | 3 | Un .txt cu „ș ț ă î â”: PDF cu aceleași litere. |
| PDF-100 | Documente → PDF | Face PDF din .docx, .odt sau .doc. | Creare PDF → ⧉ Combină… / ⚙ Lot… | — | parțial | 2 | Un .docx cu titlu și tabel: PDF cu titlul aldin și tabelul cu chenar. |
| PDF-101 | Tabele → PDF | Face PDF din foile unui .xlsx, .ods sau .csv, ca pe ecran. | Creare PDF → ⧉ Combină… / ⚙ Lot… | — | da | 3 | Un .xlsx cu o celulă îmbinată și un total: PDF cu îmbinarea și totalul calculat. |
| PDF-102 | Prezentări → PDF | Face PDF din .pptx / .odp, câte o pagină pe slide. | Creare PDF → ⧉ Combină… / ⚙ Lot… | — | da | 3 | Un .pptx cu 4 slide-uri: PDF cu 4 pagini de mărimea slide-ului. |
| PDF-103 | Pagini web → PDF | Face PDF dintr-o pagină .html / .mht de pe calculator sau de la o adresă. | Creare PDF → Web → PDF… / Adresă web → PDF… | — | parțial | 3 | Un .html cu o poză alături: PDF A4 cu textul și poza. |
| PDF-104 | E-mailuri → PDF | Face PDF din e-mailuri salvate (.eml, .msg), cu antetul și atașamentele. | Creare PDF → ⧉ Combină… / ⚙ Lot… | — | parțial | 3 | Un .eml cu un atașament: PDF cu De la, Către, Subiect, textul, și atașamentul în 📎. |
| PDF-105 | Factura electronică → PDF | Vede o factură electronică primită (XML sau ZIP) ca factură obișnuită. | Creare PDF → e-Factura… | — | da | 2 | Un XML de factură inventat: PDF cu furnizorul, produsele și totalul din XML. |
| PDF-106 | Portofoliu | Pune mai multe fișiere de orice fel într-un PDF, cu o pagină de cuprins. | Creare PDF → 📁 Portofoliu… | — | parțial | 3 | Un .docx și un .xlsx: PDF cu cuprinsul lor; din 📎 fiecare se scoate întreg. |

## Etapa 9 — Scanările și OCR-ul în română
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-107 | Text din scanare (OCR) | Citește textul dintr-o scanare, ca să-l copieze. | Scanare și OCR → Text din scanare… | — | da | 2 | Pe scanarea unui text tipărit în română: textul recunoscut are diacriticele corecte în peste 9 din 10 cuvinte. |
| PDF-108 | PDF căutabil | Pune textul recunoscut invizibil peste scanare, pe o pagină sau pe toate. | Text din scanare… → Fă PDF-ul căutabil | — | da | 2 | După OCR, Ctrl+F găsește un cuvânt din scanare, iar pagina arată la fel. |
| PDF-109 | Limba textului | Alege limba OCR: română, română și engleză, engleză, maghiară, germană, franceză. | Text din scanare… → Limba textului | — | da | 3 | Cu limba română, „ședință” e recunoscut cu ș și ț; alegerea rămâne și în Imagini. |
| PDF-110 | Corectarea cuvintelor nesigure | Vede cuvintele recunoscute nesigur, cu bucata de pagină, și le corectează. | Text din scanare… → Verifică întâi cuvintele nesigure | — | da | 3 | Prag 90 %: lista arată cuvintele sub prag; corectezi unul, apoi Ctrl+F îl găsește corectat. |
| PDF-111 | Curățarea scanării | Albește fundalul, scoate umbrele, mărește contrastul. | Scanare și OCR → Curăță scanarea | — | da | 2 | O poză de foaie cu umbră: după curățare fundalul e alb, textul negru. |
| PDF-112 | Îndreptarea scanării | Îndreaptă pagina scanată strâmb (până la 6°). | Curăță scanarea | — | da | 3 | O scanare strâmbă cu 4°: după îndreptare rândurile sunt orizontale. |
| PDF-113 | Scanare făcută text editabil | Face din literele sigure ale scanării text pe care îl poate schimba. | Text din scanare… → Text editabil | — | parțial | 3 | După „Text editabil”, ✎ Editează text schimbă un cuvânt din scanare. |

## Etapa 10 — Schimbarea conținutului paginii
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-114 | Editarea textului existent | Dă clic pe un rând sau paragraf, îl schimbă, iar textul se reașază. | Editare PDF → Text → ✎ Editează text | Enter, Shift+Enter, Esc | da | 2 | Schimbi „luni” în „marți” într-un paragraf: textul vechi dispare, cel nou e în același font. |
| PDF-115 | Fontul, mărimea și culoarea textului existent | Schimbă fontul, mărimea, culoarea, aldinul sau cursivul unui rând existent. | ✎ Editează text → bara de deasupra | — | da | 3 | Faci un rând roșu și de 14 pt: după salvare e roșu, de 14 pt. |
| PDF-116 | Găsește și înlocuiește | Înlocuiește un cuvânt în tot PDF-ul, cu text adevărat. | Caută → ⇄ Înlocuiește | Ctrl+Shift+F, Ctrl+Enter | da | 2 | Înlocuiești „2025” cu „2026” peste tot: Ctrl+F nu mai găsește „2025”. |
| PDF-117 | Ortografia la editare | Vede greșelile subliniate în textul pe care îl editează și alege sugestia. | ✎ Editează text; note | — | da | 3 | Scrii „sedinta” într-o notă: e subliniat; clic dreapta propune „ședința”. |
| PDF-118 | Imagine pe pagină | Pune o poză (siglă, semnătură scanată) pe pagină. | Editare PDF → Conținut → 🖼 Imagine… | — | da | 2 | Pui o siglă PNG în colț și salvezi: se vede în alt program, la același loc. |
| PDF-119 | Schimbarea pozelor existente | Mută, mărește, decupează, înlocuiește sau șterge o poză din pagină. | ✎ Editează text → clic pe poză | Delete, Ctrl+Z | da | 3 | Înlocuiești poza din pagină cu alta: noua stă în același loc, cu proporțiile ei. |
| PDF-120 | Schimbarea desenelor existente | Mută, recolorează sau șterge o linie ori un chenar din pagină. | ✎ Editează text → clic pe formă | Delete | parțial | 3 | Faci verde un chenar negru: după salvare chenarul e verde. |
| PDF-121 | Legături | Pune sau schimbă o legătură spre o adresă web, un e-mail sau o pagină. | Semnează… → 🔗 Legătură; clic dreapta → 🔗 Editează legătura… | — | da | 3 | Legătură spre pagina 3: clic pe ea duce la pagina 3, și în alt program. |
| PDF-122 | Numere de pagină | Scrie numărul pe fiecare pagină. | Editare PDF → Pe toate paginile → Numere de pagină… | — | da | 2 | Pe PDF-ul de 3 pagini: jos scrie 1, 2, 3; Ctrl+F găsește „3”. |
| PDF-123 | Antet și subsol | Scrie sus sau jos text liber, data, numele fișierului, numărul paginii. | Editare PDF → Pe toate paginile → Antet și subsol… | — | da | 3 | Subsol „Pagina {n} din {N}”: pe a doua pagină scrie „Pagina 2 din 3”. |
| PDF-124 | Numerotare pentru dosare | Pune pe pagini un număr continuu cu prefix (DOS-000001), și peste mai multe PDF-uri. | Antet și subsol… | — | da | 3 | Prefix „DOS-”, 6 cifre, de la 1: ultima pagină are „DOS-000003”; următorul PDF continuă cu 4. |
| PDF-125 | Filigran | Scrie pe diagonală un text, o poză sau o pagină PDF pe toate paginile. | Editare PDF → Pe toate paginile → Filigran… | — | da | 2 | Filigran „COPIE” la 30 %: pe toate 3 paginile, textul de dedesubt citeț. |
| PDF-126 | Fundal | Pune o culoare sau o poză sub conținutul paginilor. | Editare PDF → Pe toate paginile → Fundal… | — | da | 3 | Fundal crem pe toate paginile: textul rămâne deasupra, se poate copia. |
| PDF-127 | Facerea cuprinsului | Adaugă, mută, redenumește și șterge semne de carte. | Cuprins → + Semn de carte | — | da | 3 | Adaugi „Capitolul 2” la pagina 2 și salvezi: în alt program cuprinsul îl are. |
| PDF-128 | Atașarea fișierelor | Pune un fișier în PDF și vede, salvează sau deschide atașamentele lui. | 📎 → ＋ Atașează fișier… / Salvează… | — | da | 3 | Atașezi un .xlsx și salvezi: 📎 îl arată cu mărimea; Salvează… dă fișierul întreg. |
| PDF-129 | Cod QR pe pagină | Pune un cod QR cu o adresă, un telefon sau un text scurt. | Editare PDF → Conținut → ▣ Cod QR… | — | da | 3 | Cod QR cu o adresă: un cititor de coduri arată exact adresa. |
| PDF-130 | Fire de articol | Leagă casetele unui articol pe mai multe coloane și pagini și le citește pe rând. | Cuprins → Articole | → / ← / Esc | da | 3 | Un articol cu 3 casete: ▶ trece de la prima la a treia, pe paginile lor. |
| PDF-131 | Sunet și video în pagină | Pune un film sau un sunet care se redă cu clic pe pagină. | Adăugare comentarii → 🎬 Sunet / video… | — | da | 3 | Un .mp4 pus pe pagină: clic îl pornește în pagină; și la redeschidere. |
| PDF-132 | Model 3D ca poză | Rotește un model .obj / .stl și îl pune pe pagină ca poză. | Editare PDF → Conținut → 🧊 Model 3D… | — | parțial | 3 | Un cub .obj rotit: pe pagină apare poza cubului, nu un model care se rotește. |

## Etapa 11 — Exportul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-133 | Pagina ca JPG | Salvează pagina curentă sau cele alese ca poză JPG. | Conversie → Export → Pagina ca JPG… | — | da | 2 | Pagina 1 ca JPG: o poză cu textul citeț, de mărimea paginii. |
| PDF-134 | PNG și TIFF | Salvează paginile ca PNG sau toate într-un TIFF cu mai multe pagini. | Conversie → Export → PNG… / TIFF… | — | da | 3 | TIFF din PDF-ul de 3 pagini: un fișier cu 3 pagini, fără pierderi. |
| PDF-135 | Text simplu (.txt) | Salvează textul PDF-ului cu paragrafe, liste și tabele. | Conversie → Export → Ca text… → .txt | — | da | 2 | PDF-ul de 3 pagini ca .txt: tot textul, cu diacritice, câte un salt între pagini. |
| PDF-136 | Text formatat și pagină web | Salvează textul ca .rtf sau .html, cu titluri, aldin, liste și tabele. | Conversie → Export → Ca text… → .rtf / .html | — | da | 3 | Ca .html: titlurile sunt titluri, tabelul e tabel, fără poze. |
| PDF-137 | XML | Salvează textul ca .xml structurat sau tabelele ca tabel .xml. | Conversie → Export → Ca text… → .xml | — | da | 3 | Un PDF cu un tabel de 3 × 3: .xml-ul are 3 rânduri cu câte 3 celule. |
| PDF-138 | PDF → .docx | Face din PDF un document de lucru, cu paragrafe, titluri, liste, tabele și poze. | Conversie → → Docs | — | da | 2 | PDF-ul de 3 pagini ca .docx: paragrafele se pot edita, tabelul e tabel. |
| PDF-139 | PDF → .xlsx | Scoate tabelele din PDF într-un .xlsx, cu numerele ca numere. | Conversie → Export → Tabele .xlsx…; → Sheets | — | da | 2 | Un extras cu un tabel de sume: în .xlsx suma coloanei se calculează. |
| PDF-140 | PDF → .pptx | Face din fiecare pagină un slide, cu textul în casete și tabelele ca tabele. | Conversie → Export → Prezentare .pptx…; → Slides | — | da | 3 | PDF-ul de 3 pagini: 3 slide-uri, cu titlul fiecărei pagini într-o casetă de schimbat. |
| PDF-141 | Pozele din PDF | Salvează toate pozele din PDF, la mărimea lor reală, într-un dosar. | Conversie → Export → Imaginile din PDF… | — | da | 3 | Un PDF cu 2 poze diferite, una repetată: în dosar apar 2 fișiere. |

## Etapa 12 — Securitatea și ascunderea datelor
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-142 | Parolă de deschidere | Pune o parolă fără de care PDF-ul nu se deschide (AES-256). | Protejare PDF → Pune parolă… | — | da | 2 | Pui parola „1234”: alt program o cere; fără ea nu arată nimic. |
| PDF-143 | Restricții | Lasă PDF-ul deschis tuturor, dar fără tipărire, copiere sau schimbări. | Protejare PDF → Pune parolă… → Doar restricții | — | da | 3 | Cu „fără copiere”: se deschide fără parolă, dar copierea textului e oprită. |
| PDF-144 | Scoaterea parolei | Scoate parola dintr-un PDF căruia îi știe parola. | bara PDF-ului deschis cu parolă → Elimină parola | — | da | 2 | Scoți parola „1234” și salvezi: PDF-ul se deschide fără parolă. |
| PDF-145 | Criptare cu certificat | Criptează PDF-ul pentru anumite certificate; se deschide doar cu ID-ul lor. | Protejare PDF → 🔐 Criptează cu certificat… | — | parțial | 3 | Criptezi pentru certificatul tău de probă: se deschide cu .pfx-ul lui, altfel nu. |
| PDF-146 | Politici de protecție | Ține minte, sub un nume, felul protecției și restricțiile, fără parolă. | Pune parolă… → Salvează ca politică | — | da | 3 | Salvezi politica „Banca”: la alt PDF o alegi și primește aceleași restricții. |
| PDF-147 | Redactare | Acoperă cu negru date personale și le scoate de-adevăratelea din fișier. | Protejare PDF → ■ Redactează | — | da | 2 | Redactezi un CNP și salvezi: Ctrl+F și copierea nu-l mai găsesc, restul paginii rămâne text. |
| PDF-148 | Caută și redactează | Găsește și ascunde toate CNP-urile, e-mailurile, telefoanele, IBAN-urile sau un cuvânt. | Protejare PDF → 🔍 Caută și redactează… | — | da | 3 | Pe un PDF cu 3 CNP-uri inventate valide: toate 3 găsite și scoase. |
| PDF-149 | Redactarea paginilor întregi | Ascunde de tot paginile alese. | 🔍 Caută și redactează… → pagini întregi | — | da | 3 | Redactezi pagina 2: rămâne neagră, fără text care să se poată copia. |
| PDF-150 | Culoarea și textul redactării | Alege culoarea acoperirii și un text scris peste ea. | bara de sub redactare | — | da | 3 | Redactare albă cu textul „ascuns”: peste zonă scrie „ascuns”. |
| PDF-151 | Scoaterea informațiilor ascunse | Scoate metadatele, scripturile, atașamentele, textul ascuns și straturile ascunse. | Protejare PDF → Elimină informațiile ascunse… | — | da | 2 | Pe un PDF cu autor și un atașament: după curățare nu mai au autor și atașament. |

## Etapa 13 — Căutarea în dosar, compararea și proprietățile
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-152 | Căutare în dosar | Caută un cuvânt în toate PDF-urile dintr-un dosar și din subdosare. | Acasă → PDF → 🔎 Căutare în dosar; bara Caută → 🗂 În dosar… | — | da | 2 | Dosar cu 3 PDF-uri, cuvântul într-unul: rezultatul arată fișierul și pagina; clic îl deschide acolo. |
| PDF-153 | Index pentru dosar | Ține textul PDF-urilor într-un catalog, ca a doua căutare să fie imediată. | 🔎 Căutare în dosar → ⚡ Index pentru dosar | — | da | 3 | A doua căutare citește doar PDF-ul schimbat între timp; mesajul arată câte au venit din index. |
| PDF-154 | Index în PDF | Pune textul paginilor în PDF, ca să fie găsit repede și pe alt calculator. | Panouri și instantaneu → 🗂 Încorporează index | — | da | 3 | După index, căutarea în dosar găsește cuvântul fără să citească paginile. |
| PDF-155 | Compararea textului | Vede ce s-a schimbat în text între două PDF-uri, cu rezumat și raport PDF. | Verificare și comparare → Compară cu PDF… | — | da | 2 | Două variante cu un cuvânt schimbat: 1 modificare, pe pagina ei; raportul o arată. |
| PDF-156 | Compararea vizuală | Vede cu roșu ce diferă între două PDF-uri, punct cu punct, și la scanări. | Verificare și comparare → Compară vizual… | — | da | 3 | O ștampilă în plus pe pagina 2: pagina 2 are roșu peste ștampilă, restul 0 %. |
| PDF-157 | Proprietățile documentului | Schimbă titlul, autorul, subiectul, cuvintele cheie și limba. | ⓘ Proprietăți | Ctrl+D | da | 3 | Pui titlul „Contract” și salvezi: alt program arată „Contract” ca titlu. |
| PDF-158 | Cum se deschide | Alege pagina, mărirea și panoul cu care se deschide PDF-ul. | ⓘ Proprietăți → La deschidere | — | da | 3 | Alegi „pagina 2, pe lățime”: PDF-ul se deschide la pagina 2, pe lățime. |
| PDF-159 | Fonturile folosite | Vede ce fonturi are PDF-ul și dacă sunt încorporate. | ⓘ Proprietăți → Fonturi folosite | — | da | 3 | Un PDF cu un font neîncorporat: lista îl arată cu ⚠. |
| PDF-160 | Drepturi de autor | Scrie în PDF starea drepturilor (protejat, domeniu public) și mențiunea. | ⓘ Proprietăți → Drepturi de autor | — | parțial | 3 | Pui „protejat” și o mențiune: la redeschidere apar la fel. |

## Etapa 14 — Restul: formulare noi, accesibilitate, tipar, măsurare, loturi
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PDF-161 | Câmpuri găsite singure | Face câmpuri din liniile „____” și căsuțele goale ale unui formular plat. | Pregătire formular → ⚙ Câmpuri automate | — | da | 3 | Un formular plat cu 3 linii „____” și o căsuță ☐: 3 câmpuri de text și o bifă. |
| PDF-162 | Câmp de text nou | Trage un câmp în care oricine poate scrie, pe unul sau mai multe rânduri. | Semnează… → ▭ Câmp de completat | — | da | 3 | Faci câmpul „Nume” și salvezi: alt program îl completează. |
| PDF-163 | Bifă, butoane radio și listă | Face căsuțe de bifat, butoane cu o singură alegere sau liste derulante. | ▭ Câmp de completat → tipul câmpului | — | da | 3 | Butoane radio „Da, Nu”: alegi Da, apoi Nu; rămâne alesă doar Nu. |
| PDF-164 | Câmp de dată și câmp cu total | Face un câmp pentru dată (zz.ll.aaaa) sau unul care adună alte câmpuri. | ▭ Câmp de completat → 📅 Dată / Σ Total | — | da | 3 | Câmpul total peste două câmpuri: 10 și 5 dau 15. |
| PDF-165 | Buton cu acțiune | Face un buton care golește formularul, tipărește, deschide o adresă sau duce la o pagină. | ▭ Câmp de completat → ▭ Buton | — | da | 3 | Butonul „Golește” pe formularul completat: câmpurile se golesc. |
| PDF-166 | Câmp cu cod QR | Face un cod QR care ține datele formularului și se reface la salvare. | ▭ Câmp de completat → ▣ Cod de bare | — | da | 3 | Completezi „Nume” și salvezi: un cititor de coduri arată „Nume” și valoarea. |
| PDF-167 | Câmp de semnătură | Pune un loc gol unde altcineva să semneze digital. | ▭ Câmp de completat → ✍ Semnătură | — | da | 3 | Panoul 🖋 Semnături arată câmpul gol, cu pagina lui. |
| PDF-168 | Proprietățile câmpurilor și ordinea Tab | Schimbă numele, fontul, culoarea, obligatoriu, formatul și ordinea câmpurilor la Tab. | Pregătire formular → ⚙ Câmpuri și ordinea Tab… | Alt+↑ / Alt+↓ | da | 3 | Muți al treilea câmp primul: Tab din primul câmp duce în fostul al doilea. |
| PDF-169 | Scripturile din PDF | Vede, scrie, schimbă și șterge scripturile PDF-ului (fără să le ruleze). | Pregătire formular → { } Scripturi… | — | parțial | 3 | Un formular cu un script de calcul: lista arată scriptul la câmpul lui. |
| PDF-170 | Verificarea accesibilității | Află ce face PDF-ul greu de citit cu cititoare de ecran: titlu, limbă, etichete, contrast. | Verificare și comparare → ♿ Accesibilitate | — | parțial | 3 | Un PDF fără titlu și fără limbă: raportul arată două ✗, cu explicația lor. |
| PDF-171 | Etichetare automată | Pune etichete (titluri, paragrafe, liste, tabele, poze) unui PDF care nu le are. | ♿ Accesibilitate → 🏷 Etichetează automat | — | parțial | 3 | Pe PDF-ul de 3 pagini fără etichete: după, verificarea arată etichete și titluri. |
| PDF-172 | Ordinea de citire și etichetele | Vede ordinea în care se citește pagina și schimbă felul sau locul unei bucăți. | ♿ Accesibilitate → ☰ Ordinea de citire | — | parțial | 3 | Muți un paragraf mai sus cu ▲: numărul lui pe pagină scade cu 1. |
| PDF-173 | Text alternativ pentru poze | Scrie descrierea fiecărei poze, pentru cine nu vede. | ♿ Accesibilitate → 🛠 Repară | — | da | 3 | Scrii „sigla firmei” la poză: verificarea nu mai arată poza fără descriere. |
| PDF-174 | PDF/UA | Verifică regulile standardului de accesibilitate și declară PDF-ul conform. | ♿ Accesibilitate → PDF/UA | — | parțial | 3 | „Declară PDF/UA-1” apare doar când toate regulile verificabile trec. |
| PDF-175 | PDF/A și PDF/E pentru arhivare | Face PDF-ul potrivit pentru arhivare pe termen lung și verifică regulile. | Verificare și comparare → 🗄 PDF/A | — | parțial | 3 | După „Fă-l PDF/A”, verificarea arată nivelul PDF/A-2b, fără scripturi. |
| PDF-176 | Preflight pentru tipografie | Află înainte de tipar ce nu e bine: fonturi, rezoluția pozelor, culori, sângerare. | Producție pentru imprimare → ✈ Preflight… | — | parțial | 3 | Un PDF cu o poză de 72 ppi: profilul Tipografie arată poza cu rezoluție mică, pe pagina ei. |
| PDF-177 | Culori pentru tipar | Trece culorile în CMYK sau în tonuri de gri și vede separările și cernelurile. | Producție pentru imprimare → ◑ În CMYK / ◐ Tonuri de gri / 🎨 Separări… / 🖌 Cerneluri… | — | parțial | 3 | Tonuri de gri pe un PDF color: nicio culoare nu mai e colorată, textul rămâne text. |
| PDF-178 | Aplatizarea transparenței | Face paginile cu transparență poze, cu textul căutabil peste ele. | Producție pentru imprimare → ◩ Aplatizează transparența… | — | parțial | 3 | O pagină cu o formă la 50 %: după aplatizare arată la fel și Ctrl+F găsește textul. |
| PDF-179 | Semne de tipar, casete și linii subțiri | Pune semne de tăiere și sângerare, casetele paginii și îngroașă liniile prea subțiri. | Producție pentru imprimare → Semne de tipar… / Casetele paginii… / Linii subțiri… | — | da | 3 | Sângerare 3 mm: pagina crește cu 3 mm la fiecare margine, cu semne de tăiere la colțuri. |
| PDF-180 | PDF/X pentru tipografie | Face un PDF/X-1a cu condiția de tipar aleasă. | Producție pentru imprimare → 🖨 PDF/X-1a… | — | parțial | 3 | După conversie, preflight-ul recunoaște PDF-ul ca PDF/X-1a. |
| PDF-181 | Măsurare | Măsoară distanțe, perimetre și arii pe un plan, la scara lui sau calibrat. | Vizualizare → Ajutoare → 📐 Măsoară | — | da | 3 | Pe un plan 1:100, o linie de 5 cm măsurată arată 5 m. |
| PDF-182 | Coordonate pe hărți | Vede latitudinea și longitudinea de sub maus pe o hartă PDF. | 📐 Măsoară → 🌐 Coordonate | — | da | 3 | Pe o hartă PDF cu coordonate, colțul hărții arată latitudinea scrisă pe hartă. |
| PDF-183 | Lot | Face aceeași operație (OCR, filigran, numere, comprimare, PDF/A…) pe multe PDF-uri și documente. | Creare PDF → ⚙ Lot… | — | da | 3 | Trei PDF-uri cu „numere de pagină” și „comprimare”: trei fișiere noi în dosarul ales. |
| PDF-184 | Acțiuni gata făcute și salvate | Alege o acțiune de lot gata făcută sau își salvează una, sub un nume. | ⚙ Lot… → Acțiune; 💾 Salvează acțiunea | — | parțial | 3 | Salvezi acțiunea „Arhivă” cu OCR și PDF/A: la repornire o găsești în listă. |

## Ce nu se cere în OS
Funcțiile de mai jos depind de cloud, de servicii străine, de AI sau de alte programe. Nici suita nu le are: intră în total ca „nu”, la treapta 3.

| Cod | Funcția | De ce nu |
|---|---|---|
| PDF-185 | Partajare spre revizuire, comentarii în timp real, mențiuni | cer un serviciu online cu conturi |
| PDF-186 | Trimitere spre semnare la mai mulți oameni (ordine, urmărire, mementouri) | cere un serviciu online de semnături |
| PDF-187 | Formulare web pentru semnare și trimitere în masă | cer un serviciu online de semnături |
| PDF-188 | Șabloane de acorduri și pista de audit a semnării | cer un serviciu online de semnături |
| PDF-189 | Semnătură calificată în cloud, de la furnizor | cere serviciul furnizorului de certificate |
| PDF-190 | Protecție cu drepturi gestionate de server | cere un server de drepturi al firmei |
| PDF-191 | Distribuirea formularelor și strângerea răspunsurilor online | cere un serviciu online |
| PDF-192 | Partajare prin link, stocare online, sincronizare | cer un serviciu de stocare online |
| PDF-193 | Asistent AI: întrebări, rezumat, rescriere | cere un model AI |
| PDF-194 | Prezentare audio generată din document | cere un model AI |
| PDF-195 | Imprimantă „PDF” pentru orice program | e o funcție a sistemului de tipărire, nu a aplicației PDF |

## Ținta pentru aplicația din OS
- **Treapta 1 trecută** = toate probele cu treapta 1 trec. Lista codurilor: PDF-001–004, PDF-010–011, PDF-023, PDF-025, PDF-027, PDF-029, PDF-047–049, PDF-057, PDF-070–073, PDF-080–082, PDF-087, PDF-089, PDF-095 (24 de coduri).
- Scorul aplicației din OS se socotește la fel ca al suitei: (da + 0,5 × parțial) / total, separat pe treaptă.
- Ordinea care merită: întâi cititorul (paginile desenate corect, cu fonturi încorporate și diacritice), apoi textul selectabil și căutarea, apoi scrierea PDF-ului înapoi (salvare adăugată la capăt), apoi paginile (rotire, ștergere, mutare, unire), apoi adnotările și formularele.
- Capcană: o salvare care rescrie tot fișierul strică semnăturile digitale de dinainte; schimbările se adaugă la sfârșitul fișierului.
- Capcană: adnotările și câmpurile trebuie scrise cu aspectul lor desenat, altfel alte programe le arată goale.
- Capcană: redactarea trebuie să scoată literele din fișier, nu doar să le acopere; proba e copierea textului după salvare.
- Testează pe PDF-uri reale, nu doar pe ale tale: cu parolă, cu pagini rotite, scanate, cu formulare dinamice de stat și semnate de alții.
