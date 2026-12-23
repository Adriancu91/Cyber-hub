# Funcțiile modulului Slides (Cyber Office Studio), în ordinea folosirii

Scris de agentul `suita-os`, 23 dec 2026 (pasul 4 din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026), și inventarele lui interne. Doar descriere scrisă de noi; niciun rând de cod din suită.
Formatul fișierului: `suita-os/formate/slides.md` (listele lungi de valori: 90 de teme, 175 de forme, 28 de animații, 21 de tranziții, 24 de grafice, în `suita-os/formate/slides-liste.md`).

## Pe scurt
- 209 funcții (200 în etape + 9 care nu se cer în OS), în 14 etape, așezate cum le folosește un om: întâi ce face în prima oră, apoi în prima săptămână, apoi restul.
- În suită azi: da 188, parțial 13, nu 8 (scor (da + 0,5 × parțial) / total = 93,1 %).
- Treapta 1 (prima oră): 31 de funcții · Treapta 2 (prima săptămână): 66 · Treapta 3 (restul): 103.
- Greul pentru OS: **desenarea slide-ului** (175 de forme, text pe mai multe rânduri cu buline și niveluri, fonturile temei cu înlocuitori, diacriticele ș/ț cu virgulă dedesubt) trebuie să arate la fel în editor, în prezentare, în PDF și în poza PNG.
- **Prezentarea pe ecran** cere ecran întreg, al doilea monitor și pași de animație calculați exact ca în suită (`animatii.asteptat.json`); tranzițiile și animațiile cer desenare lină, cu 60 de cadre pe secundă, pe o placă video slabă.
- Pozele, clipurile și sunetele stau în fișier, codate în text: fișierele cresc repede (zeci de MB), iar cititorul din OS trebuie să le decodeze fără să țină totul de două ori în memorie.
- Pozițiile formatării pe bucăți de text se numără în unități UTF-16 (un emoji = două), nu în octeți UTF-8.

## Cum se citește
- **Cod**: stabil, nu se renumerotează niciodată (PRE-001 …). O funcție nouă primește următorul număr liber.
- **În suită**: da / parțial / nu — cum e azi în suită (după inventarele interne, verificat în cod unde era îndoială).
- **Treapta**: 1 = prima oră (fără ea omul se oprește), 2 = prima săptămână, 3 = restul.
- **Proba**: cum verifici în OS că funcția merge, într-o propoziție măsurabilă (ce faci, ce trebuie să vezi). Unde se potrivește, numește un fișier de probă din `suita-os/formate/probe/slides/`.
- „Fila → Grupul → Butonul” sunt numele din interfața suitei, în română. Ctrl+K deschide căutarea de comenzi (acolo se găsesc aproape toate).

## Etapa 1 — Deschiderea, prezentarea nouă și tema
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-001 | Prezentare nouă | Pornește o prezentare goală, cu un slide de titlu gata de scris. | Acasă → Slides; Fișier → Prezentare nouă | — | da | 1 | Prezentare nouă, salvată fără nicio schimbare: același conținut ca `gol.sslides` (în afară de id-uri și dată). |
| PRE-002 | Prezentare din șablon | Alege unul din cele 48 de șabloane românești (oferte, rapoarte, cursuri, ședințe, evenimente…). | Fișier → Din șablon… | — | parțial | 2 | Alegi un șablon: apar slide-urile lui, cu miniaturi, notițe și tema lui, gata de schimbat. |
| PRE-003 | Deschide o prezentare | Deschide un fișier `.sslides` de pe disc. | Fișier → Deschide… | Ctrl+O | da | 1 | Deschizi `minim.sslides`: un slide de titlu cu „Bună ziua!” și „Prima mea prezentare”. |
| PRE-004 | Deschide .pptx / .odp / .ppt | Deschide o prezentare primită de la alții, și din formatul vechi .ppt; fișierul rămâne neatins. | Fișier → Deschide .pptx / .odp… | — | parțial | 2 | Deschizi un .pptx cu titluri, liste, poze și notițe: toate apar la locul lor, cu textul editabil. |
| PRE-005 | Fișiere recente | Redeschide dintr-un clic prezentările lucrate de curând. | Acasă → Recente | — | da | 2 | Salvezi o prezentare, o închizi: apare prima în lista de recente și se redeschide la clic. |
| PRE-006 | Fișiere greșite sau ciudate | Primește un mesaj clar la un fișier care nu e prezentare; cele ciudate se deschid fără să cadă. | la deschidere | — | da | 2 | Cele trei `refuzat-*.sslides` dau un mesaj de refuz; `ciudat.sslides` și `fara-slide-uri.sslides` se deschid. |
| PRE-007 | Tema prezentării | Alege tema (culori și fonturi potrivite) dintre cele 90 de teme. | Proiectare → Teme | — | da | 1 | Alegi altă temă: fundalul, titlurile, textul și bulinele tuturor slide-urilor își schimbă culorile pe loc. |
| PRE-008 | Variantele temei | Alege una din cele 4 variante de culori ale temei. | Proiectare → Variante | — | da | 2 | Varianta 2 pe tema din `bogat.sslides`: culorile se potrivesc cu tabelul variantelor din `slides-liste.md`. |
| PRE-009 | Culorile temei | Pune peste temă unul din cele 10 seturi de culori sau își face setul lui. | Proiectare → Variante → Culorile temei; ＋ Creează culori… | — | da | 2 | Deschizi `bogat.sslides`: se folosesc cele patru culori proprii din fișier; „Ale temei” le readuce pe ale temei. |
| PRE-010 | Fonturile temei | Pune peste temă una din cele 12 perechi de fonturi (titluri + text). | Proiectare → Variante → Fonturile temei | — | da | 2 | Alegi o pereche: toate titlurile și textele își schimbă fontul; casetele cu font ales de om rămân. |
| PRE-011 | Mărimea slide-ului | Alege 16:9, 4:3, A4, pătrat, vertical sau o mărime proprie în cm. | Proiectare → Particularizare → Mărime proprie (cm)… | — | da | 2 | Treci de la 16:9 la 4:3: casetele se reașază în noua pânză, nimic nu iese din slide. |
| PRE-012 | Fundalul slide-ului | Pune culoare, degrade, poză sau unul din 12 stiluri de fundal, pe un slide sau pe toate. | Proiectare → 🎨 Formatare fundal; Variante → 🎨 Stiluri de fundal | — | da | 2 | Slide-ul 3 din `bogat.sslides` are degrade din centru; „La toate” pune fundalul pe fiecare slide. |

## Etapa 2 — Slide-urile: adăugare, așezare, mutare, ștergere
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-013 | Slide nou cu aspect | Adaugă un slide după cel curent, alegând aspectul: titlu, titlu și listă, două coloane, capitol, gol. | Pornire → Diapozitive → Diapozitiv nou ▾ | Ctrl+M | da | 1 | Ctrl+M de trei ori: apar trei slide-uri noi după cel curent, cu titlu și listă la locurile din `slides.md` §3. |
| PRE-014 | Panoul de miniaturi | Vede toate slide-urile în stânga și trece la unul cu un clic. | panoul din stânga | — | da | 1 | Clic pe miniatura 4: slide-ul 4 apare mare; miniatura se schimbă pe loc când scrii pe slide. |
| PRE-015 | Mută slide-ul | Schimbă ordinea slide-urilor trăgând miniatura sau cu săgețile. | panoul de miniaturi; Pornire → Diapozitive → ↑ / ↓ | — | da | 1 | Tragi slide-ul 1 după slide-ul 3: ordinea devine 2, 3, 1 și se păstrează după salvare. |
| PRE-016 | Duplică slide-ul | Face o copie a slide-ului curent, imediat după el. | Diapozitiv nou ▾ → Duplicare | Ctrl+D | da | 1 | Ctrl+D pe un slide cu poză: copia are aceeași poză și același text, cu id-uri noi. |
| PRE-017 | Șterge slide-ul | Scoate slide-ul curent (sau cele alese) din prezentare. | Pornire → Diapozitive → Ștergere diapozitiv | Delete | da | 1 | Delete fără nicio casetă aleasă: slide-ul dispare; Ctrl+Z îl aduce înapoi la locul lui. |
| PRE-018 | Schimbă aspectul | Trece slide-ul la alt aspect; titlul și lista se mută în locurile noi, cu textul lor. | Pornire → ▤ Aspect ▾ | — | da | 2 | Slide „titlu și listă” trecut la „două coloane”: titlul rămâne, lista ajunge în coloana stângă, cu textul întreg. |
| PRE-019 | Reinițializează slide-ul | Readuce casetele aspectului la locul, mărimea și formatarea temei; textul rămâne. | Pornire → ↺ Reinițializare | — | da | 3 | Muți și mărești titlul, apoi ↺: titlul revine la (70, 40, 1140 × 110) cu același text. |
| PRE-020 | Copiază și lipește slide-uri | Copiază slide-uri întregi, și între două prezentări deschise. | panoul de miniaturi | Ctrl+C / Ctrl+V | da | 2 | Copiezi slide-ul 2 dintr-o prezentare și îl lipești în alta: apare cu tot conținutul, în tema celei noi. |
| PRE-021 | Ascunde slide-ul | Păstrează un slide în fișier, dar prezentarea trece peste el. | Pornire → Diapozitive → 🚫 Ascundere diapozitiv | — | da | 2 | În `bogat.sslides`, slide-ul 6 are miniatura estompată și nu apare la F5. |
| PRE-022 | Secțiuni | Împarte prezentarea în capitole cu nume, care se restrâng și se mută împreună. | Pornire → § Secțiune ▾ | — | da | 3 | `bogat.sslides` arată secțiunile „Partea întâi” și „Partea a doua”; restrângerea ascunde miniaturile lor. |
| PRE-023 | Sortare diapozitive | Vede toate slide-urile într-o grilă mare și le reordonează trăgând. | Vizualizare → ▦ Sortare diapozitive | — | da | 2 | Grila arată toate cele 6 slide-uri din `bogat.sslides`; dublu clic pe unul îl deschide în editor. |
| PRE-024 | Vederea Schiță | Scrie titlurile și punctele tuturor slide-urilor ca pe o listă de text. | Vizualizare → ☰ Schiță | — | da | 3 | În Schiță, Ctrl+Enter face un slide nou, Tab coboară un punct cu un nivel; slide-urile se schimbă la fel. |
| PRE-025 | Refolosește slide-uri | Aduce slide-uri din altă prezentare (.sslides, .pptx, .ppt, .odp), în tema lui. | Fișier → Refolosește slide-uri din alt fișier… | — | da | 3 | Refolosești `minim.sslides` în altă prezentare: slide-ul lui apare după cel curent, cu tema prezentării deschise. |
| PRE-026 | Prezentare din document | Face slide-uri dintr-un document Docs: titlurile devin slide-uri, listele puncte. | Fișier → Creează din → Prezentare din document Docs… | — | da | 3 | Un document cu 3 titluri și liste sub ele dă 3 slide-uri, fiecare cu titlul și punctele lui. |

## Etapa 3 — Textul pe slide: casete, liste, formatare
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-027 | Scrie în casetele aspectului | Dă clic în titlu sau în listă și scrie, cu diacritice. | pe slide | — | da | 1 | Scrii „Ședință ăîâșț” în titlu: textul apare cu ș și ț cu virgulă și se vede la fel în miniatură. |
| PRE-028 | Casetă de text nouă | Pune o casetă de text oriunde pe slide. | Inserare → Text → T Text | — | da | 1 | T Text, clic pe slide, scrii două rânduri: caseta crește cu textul și rămâne la locul ales. |
| PRE-029 | Alege, mută și mărește caseta | Alege o casetă, o trage în alt loc și o mărește de mânere. | pe slide | Shift+clic (mai multe) | da | 1 | Tragi caseta 100 de puncte la dreapta: după salvare și redeschidere stă în același loc. |
| PRE-030 | Anulează și refă | Întoarce greșelile pas cu pas și le reface. | bara de sus ↶ / ↷ | Ctrl+Z / Ctrl+Y | da | 1 | Scrii, muți o casetă și ștergi un slide; trei Ctrl+Z readuc totul, trei Ctrl+Y refac totul. |
| PRE-031 | Șterge caseta | Scoate de pe slide caseta aleasă. | pe slide | Delete | da | 1 | Alegi o poză și apeși Delete: dispare; Ctrl+Z o aduce înapoi, la același loc. |
| PRE-032 | Copiază, taie, lipește casete | Copiază casete pe același slide, pe altul sau în altă prezentare; Ctrl+D le dublează. | Pornire → Clipboard | Ctrl+C / Ctrl+X / Ctrl+V / Ctrl+D | da | 2 | Ctrl+C, Ctrl+V pe o formă: copia apare puțin mai încolo, cu același text și aceleași culori. |
| PRE-033 | Fontul | Alege fontul pentru textul selectat sau pentru toată caseta. | Pornire → Font | — | da | 1 | Selectezi un cuvânt și alegi alt font: doar cuvântul se schimbă, restul rândului rămâne. |
| PRE-034 | Mărimea textului | Alege mărimea literelor (8–96 pt) sau o crește și o scade cu A+ / A−. | Pornire → Font | — | da | 1 | Titlul pus la 32 pt: are 32 pt pe slide, în prezentare și în PDF (aceeași înălțime de literă). |
| PRE-035 | Aldin | Îngroașă textul ales sau toată caseta. | Pornire → Font | Ctrl+B | da | 1 | Selectezi „Cartea” și Ctrl+B: doar acel cuvânt e aldin, ca în primul slide din `bogat.sslides`. |
| PRE-036 | Cursiv | Înclină textul ales sau toată caseta. | Pornire → Font | Ctrl+I | da | 1 | Subtitlul din primul slide al `bogat.sslides` apare cursiv; Ctrl+I îl face drept. |
| PRE-037 | Subliniat | Subliniază textul ales sau toată caseta. | Pornire → Font | Ctrl+U | da | 1 | Ctrl+U pe un cuvânt: linia apare doar sub el, și în prezentare, și în PDF. |
| PRE-038 | Tăiat, exponent, indice | Taie textul cu o linie sau scrie m² și H₂O, cu litere mici sus sau jos. | Pornire → Font | Ctrl+Shift+= / Ctrl+= | da | 3 | „2” din „m2” cu Ctrl+Shift+=: apare mai mic, ridicat; Tăiat pe un cuvânt trage linia prin mijloc. |
| PRE-039 | Culoarea textului | Colorează textul ales sau toată caseta, din 8 culori sau din paletă. | Pornire → Font | — | da | 1 | Un cuvânt roșu: rămâne roșu după salvare, în prezentare și în PDF; restul textului nu se schimbă. |
| PRE-040 | Evidențiere | Pune un fundal colorat, ca de marker, pe textul ales. | Pornire → Font | — | da | 3 | Evidențiezi un cuvânt cu galben: fundalul galben stă doar sub el; „Fără evidențiere” îl scoate. |
| PRE-041 | Litere mari și mici | Schimbă textul în propoziție, mici, MAJUSCULE sau Fiecare Cuvânt, cu ș și ț. | Pornire → Font → Aa | — | da | 3 | „ședința de sâmbătă” → MAJUSCULE dă „ȘEDINȚA DE SÂMBĂTĂ”, cu diacriticele păstrate. |
| PRE-042 | Șterge formatarea | Scoate mărimea, culoarea, stilurile și fontul puse de mână. | Pornire → Font → ⌫ Format | — | da | 2 | Pe titlul primului slide din `bogat.sslides`: aldinul și culoarea de pe bucăți dispar, rămâne stilul temei. |
| PRE-043 | Pensula de formatare | Copiază formatarea unei casete și o pune pe alta. | Pornire → Clipboard → 🖌 | Ctrl+Shift+C / Ctrl+Shift+V | da | 2 | Pensula de pe o casetă roșie aldină pe alta: a doua devine roșie aldină; dublu clic o ține pornită. |
| PRE-044 | Listă cu buline | Face din rânduri o listă cu buline în culoarea accentului. | Pornire → Paragraf → • ≡ | — | da | 1 | Trei rânduri în lista aspectului: trei buline, fiecare la începutul rândului ei, în culoarea accentului. |
| PRE-045 | Niveluri în listă | Coboară sau urcă un punct cu un nivel (până la 5). | Pornire → Paragraf → ⇠ ⇢ | Tab / Shift+Tab | da | 1 | Tab pe al doilea punct: se mută mai la dreapta, cu bulină mai mică; în `bogat.sslides` slide-ul 2 are două niveluri. |
| PRE-046 | Listă numerotată | Numerotează punctele: 1. 1) a. A. I., cu „Începe de la”. | Pornire → Paragraf → Felul listei | — | da | 2 | Slide-ul 2 din `bogat.sslides`: numerele încep de la numărul din fișier, iar nivelul 2 folosește litere. |
| PRE-047 | Alinierea textului | Aliniază paragraful la stânga, la centru, la dreapta sau la ambele margini. | Pornire → Paragraf | Ctrl+L / Ctrl+E / Ctrl+R / Ctrl+J | da | 1 | Ctrl+E cu cursorul într-un paragraf: doar acel paragraf se centrează, celelalte rămân la stânga. |
| PRE-048 | Spațierea rândurilor | Alege distanța dintre rânduri (1,0–3,0) și spațiul înainte și după paragraf. | Pornire → Paragraf → ↕ | — | da | 2 | Spațiere 2,0 pe o listă: rândurile se depărtează de două ori, pe slide și în PDF. |
| PRE-049 | Așezarea textului în casetă | Pune textul sus, la mijloc sau jos și alege marginile dinăuntrul casetei. | Pornire → Paragraf → ⇕; Format formă → ▭ | — | da | 3 | Forma „Locul” din slide-ul 3 al `bogat.sslides` are textul așezat și marginile cum spune fișierul. |
| PRE-050 | Subsol, dată și număr | Pune jos pe fiecare slide un text, data (fixă sau a zilei) și numărul slide-ului. | Inserare → Text → ▁ Subsol ▾; Numere | — | da | 2 | `bogat.sslides`: subsolul, data zilei și numărul apar pe slide-urile 2–6, nu pe slide-ul de titlu. |
| PRE-051 | Simboluri | Scrie semne care nu sunt pe tastatură: €, ©, →, ±, litere străine. | Inserare → Simboluri → Ω | — | da | 2 | Alegi „€” din fereastră: semnul apare la cursor, în fontul casetei. |
| PRE-052 | Găsește și înlocuiește | Caută un cuvânt în toate slide-urile și tabelele și îl înlocuiește, o dată sau peste tot. | Pornire → Editare → 🔍 Găsește | Ctrl+F / Ctrl+H | da | 2 | Cauți „lectură” în `bogat.sslides`: Enter sare între potriviri; „Înlocuiește tot” se întoarce cu un Ctrl+Z. |
| PRE-053 | Ortografia | Vede cuvintele greșite subliniate și le corectează cu sugestii, în tot fișierul. | Revizuire → Verificare → ABC Ortografie… | F7 | da | 2 | Scrii „prezentrare”: e subliniat; F7 propune „prezentare”, iar „Schimbă” îl corectează. |
| PRE-054 | Diacritice automate | Pune diacriticele lipsă în toată prezentarea: „sedinta” → „ședința”. | Revizuire → Verificare → Diacritice | — | da | 2 | Pe „sedinta de sambata” dă „ședința de sâmbătă”; cuvintele cu două forme corecte se arată pentru alegere. |
| PRE-055 | Gramatică | Vede cuvintele repetate, spațiile, punctuația și acordurile greșite din slide-uri. | Revizuire → Verificare → ✓ Gramatică | — | da | 3 | Scrii „de de” și „  ” (două spații): fereastra le arată pe amândouă, cu slide-ul lor. |
| PRE-056 | Sinonime | Caută alte cuvinte pentru cuvântul ales. | Revizuire → Verificare → 📚 Sinonime | Shift+F7 | da | 3 | Pe „frumos”: lista are sinonime; clic pe unul îl pune în locul cuvântului. |
| PRE-057 | Corectura la scriere | Corectează singur greșelile obișnuite cât scrii; Backspace anulează corectura. | Fișier → Opțiuni… | — | da | 3 | Scrii o greșeală din lista de corecturi și spațiu: se corectează; Backspace o readuce cum era scrisă. |
| PRE-058 | Limba textului | Alege limba de verificare a casetei sau o lasă să fie detectată. | Revizuire → Limbă | — | da | 3 | O casetă în engleză primește limba engleză la 🌐 Detectează limba; cuvintele ei nu mai sunt subliniate. |
| PRE-059 | Text artistic și efecte | Pune un titlu decorativ (11 stiluri); dă literelor umbră, contur, degrade sau le pune pe curbă. | Inserare → Text → 𝒜 Text artistic ▾; Format formă → Stiluri text artistic | — | da | 3 | Caseta „Răspuns: 42” din `bogat.sslides` are literele în degrade, pe arc, cu efect. |
| PRE-060 | Ecuație | Scrie o formulă matematică pe un rând și o vede desenată frumos. | Inserare → Simboluri → √x Ecuație | — | parțial | 3 | Scrii o fracție cu radical: apare desenată în culoarea textului; ✎ Ecuație o redeschide pentru schimbat. |
| PRE-061 | Text în diagramă | Face dintr-o listă o diagramă: fiecare rând devine o căsuță. | Pornire → Paragraf → ◇ Conversie în diagramă | — | da | 3 | O listă de 4 rânduri devine o diagramă cu 4 căsuțe, cu același text; un Ctrl+Z o readuce listă. |

## Etapa 4 — Pozele
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-062 | Pune o poză | Pune pe slide o poză de pe disc; la mărire din colț poza nu se turtește. | Inserare → Imagini → 🖼 Imagine… | — | da | 1 | Pui o poză PNG: apare întreagă, cu proporțiile ei; mărită din colț rămâne neturtită, și după redeschidere. |
| PRE-063 | Lipește sau trage poza | Lipește o poză copiată sau trage un fișier de poză peste slide. | pe slide | Ctrl+V | da | 2 | Copiezi o poză din alt program și Ctrl+V: apare pe slide-ul curent. |
| PRE-064 | Decupează poza | Taie marginile pozei sau o arată într-o formă (cerc, inimă, stea) ori la o proporție. | Format imagine → Dimensiune → ✂ Decupează | — | da | 2 | Poza din slide-ul 4 al `bogat.sslides` se vede doar cu partea rămasă, în elipsă, nu în dreptunghi. |
| PRE-065 | Stilul și chenarul pozei | Pune o ramă gata făcută (17 stiluri) sau un contur cu culoare și grosime. | Format imagine → Stiluri imagine → 🖼 Stil poză | — | da | 3 | Rama albă cu umbră se vede și în prezentare; un chenar albastru de 4 px apare pe toate laturile. |
| PRE-066 | Ajustările pozei | Schimbă luminozitatea, contrastul, saturația, transparența; face poza alb-negru sau sepia. | Format imagine → Ajustare → ☀ Ajustări / ✨ Corecții / Transparență | — | da | 3 | Poza din `bogat.sslides` arată ajustările din fișier; ↺ o readuce la culorile ei. |
| PRE-067 | Efect artistic | Face poza să arate ca schiță, acuarelă, ulei, mozaic (17 efecte). | Format imagine → Ajustare → 🎨 Efect artistic | — | da | 3 | Efectul „schiță” pe o poză colorată: apare în linii de creion; „fără efect” readuce poza de dinainte. |
| PRE-068 | Scoate fundalul | Scoate fundalul pozei, automat sau marcând ce rămâne și ce pleacă. | Format imagine → Ajustare → Fundal… | — | da | 3 | Pe o poză cu un obiect pe fond alb: fondul dispare, obiectul rămâne; Ctrl+Z readuce fondul. |
| PRE-069 | Comprimă pozele | Micșorează pozele prea mari, ca fișierul să fie mai ușor. | Format imagine → Ajustare → 🗜 Comprimare imagini… | — | da | 3 | O poză de 4000 px pusă mică pe slide: după comprimare fișierul e vizibil mai mic, poza arată la fel. |
| PRE-070 | Text alternativ | Scrie ce arată poza, pentru cei care nu văd ecranul. | Format imagine → Accesibilitate | — | da | 2 | Poza din slide-ul 4 al `bogat.sslides` are în câmpul ei textul alternativ din fișier. |
| PRE-071 | Captură de ecran | Pune pe slide o fereastră deschisă sau o bucată tăiată din ecran. | Inserare → Imagini → 📸 Captură… | — | da | 3 | Alegi o fereastră: poza ei apare pe slide la mărimea potrivită. |
| PRE-072 | Album foto | Face slide-uri noi din mai multe poze: câte 1, 2, 3 sau 4 pe slide, cu titlu. | Inserare → Imagini → 📷 Album foto… | — | da | 3 | 8 poze, câte 4 pe slide: apar 2 slide-uri noi, fiecare cu 4 poze în ramă și titlu. |
| PRE-073 | Pictograme | Pune pictograme simple (346, desenate de noi), în culoarea aleasă. | Inserare → Ilustrații → ☺ Pictograme | — | parțial | 3 | Cauți „casă”: alegi o pictogramă, apare pe slide și se colorează cu culoarea aleasă. |
| PRE-074 | Cod QR | Pune pe slide un cod QR cu o adresă sau un text scurt. | Inserare → ▣ Cod QR | — | da | 3 | Codul pentru o adresă web, citit cu camera telefonului, dă exact adresa scrisă. |
| PRE-075 | Modele 3D | Pune un model 3D (.obj, .stl, .glb, .ply) și îl rotește. | Inserare → Ilustrații → 🧊 Modele 3D | — | parțial | 3 | Un cub .obj apare pe slide; rotirea din fereastră îl arată din alt unghi. |

## Etapa 5 — Formele, liniile, desenul și diagramele
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-076 | Pune o formă | Pune dreptunghiuri, cercuri, săgeți, stele, bule de dialog (175 de forme). | Inserare → Ilustrații → ◼ Formă ▾ | — | da | 2 | Slide-ul 3 din `bogat.sslides`: dreptunghiul rotunjit, steaua și norul se desenează cu forma lor, nu ca dreptunghiuri. |
| PRE-077 | Text în formă | Scrie direct într-o formă; textul se centrează și ia culoare potrivită fundalului. | dublu clic pe formă | — | da | 2 | O formă galbenă primește text închis, una albastru închis text alb (regula din `slides.md` §4.3). |
| PRE-078 | Linie și săgeată | Trage o linie sau o săgeată, cu grosime, culoare și săgeți la capete. | Inserare → Ilustrații → ◼ Formă ▾ → Săgeată | — | da | 2 | Tragi o săgeată: vârful e la capătul unde ai lăsat mausul; grosimea aleasă se vede și în PDF. |
| PRE-079 | Conectori | Lipește capetele liniei de forme; linia le urmează când le muți. | capetele liniei, pe marginea formei | — | da | 3 | Muți forma „Eroul” din `bogat.sslides`: linia lipită de ea se mută și ea, cu capătul pe margine. |
| PRE-080 | Formă liberă | Desenează o formă din puncte, clic cu clic. | Inserare → Ilustrații → ✍ Formă liberă | — | da | 3 | Cinci clicuri și închiderea formei: apare un poligon umplut cu culoarea accentului. |
| PRE-081 | Umplerea formei | Colorează forma cu o culoare, degrade sau poză, cu transparență. | Format formă → Stiluri formă | — | da | 2 | Steaua din `bogat.sslides` are degrade; forma „Locul” lasă fundalul să se vadă prin ea, cu textul opac. |
| PRE-082 | Conturul formei | Alege culoarea, grosimea și felul conturului (continuu, întrerupt, punctat). | Format formă → Stiluri formă | — | da | 2 | Dreptunghiul rotunjit din `bogat.sslides` are conturul întrerupt, cu grosimea din fișier. |
| PRE-083 | Stiluri rapide și efecte | Alege un aspect gata făcut (48) sau pune umbră, strălucire, reflexie, teșire, rotire 3-D. | Format formă → Stiluri formă → ✦ Stiluri rapide ▾ / Efect | — | da | 3 | Umbra pe o formă se vede jos-dreapta pe slide, în prezentare și în PDF. |
| PRE-084 | Schimbă forma și punctele | Trece o formă în alta păstrând textul, sau îi mută punctele ca s-o facă oricum. | Format formă → Inserare forme → Schimbă forma / ✎ Editare puncte | — | da | 3 | Dreptunghi trecut în elipsă: textul și culoarea rămân; un colț tras face un patrulater strâmb, păstrat la salvare. |
| PRE-085 | Unește formele | Face o formă nouă din mai multe: uniune, combinare, fragmentare, intersecție, scădere. | Format formă → Inserare forme → ⧉ Unire forme | — | da | 3 | Două cercuri suprapuse, „Scădere”: rămâne primul cerc cu o scobitură unde era al doilea. |
| PRE-086 | Desen cu mâna | Desenează cu creionul sau markerul, cu radieră și riglă; liniile se pot îndrepta în forme. | Inserare → ✏ Desenează | S (în formă), L (lasou), R (riglă) | da | 3 | Desenezi un cerc strâmb cu „În formă”: devine elipsă adevărată; Gata lasă desenul ca poză care se mută. |
| PRE-087 | Diagrame | Pune o diagramă gata făcută: listă, proces, ciclu, ierarhie, organigramă (161 de feluri). | Inserare → Ilustrații → ◇ Diagramă ▾ | — | parțial | 3 | Alegi un proces cu 3 pași: apar 3 căsuțe legate cu săgeți, cu textul editabil. |
| PRE-088 | Editează diagrama | Adaugă sau scoate căsuțe, schimbă nivelul, culorile și stilul; o face forme obișnuite. | Proiectare diagramă (la căsuță) → Creare grafic / Culori și stiluri / Resetare | — | da | 3 | ＋ Adăugare formă după căsuța 2: diagrama are 4 căsuțe reașezate, cu textele vechi la locul lor. |

## Etapa 6 — Așezarea pe slide
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-089 | Ghidaje inteligente | Caseta trasă se lipește de marginile și mijlocul celorlalte, cu o linie de ajutor. | pe slide, la mutare | Alt = fără lipire | da | 2 | Tragi o casetă lângă mijlocul slide-ului: apare linia de ajutor și caseta se centrează exact. |
| PRE-090 | Aliniere față de slide | Pune caseta la stânga, la centru, sus, jos sau la mijlocul slide-ului. | Format formă → Aranjare → Așază ▾ | — | da | 2 | „La centru” pe o casetă: distanța până la marginea stângă e egală cu cea până la dreapta. |
| PRE-091 | Aliniere și distribuire | Aliniază mai multe casete între ele sau le pune la distanțe egale. | Format formă → Aranjare → Aliniază ▾ | — | da | 3 | Trei casete distribuite pe orizontală: golurile dintre ele sunt egale; „Sus” le dă aceeași margine de sus. |
| PRE-092 | Ordinea casetelor | Aduce o casetă în față sau o trimite în spatele celorlalte. | Format formă → Aranjare → Așază ▾ → Ordine | Ctrl+] / Ctrl+[ (cu Shift: de tot) | da | 2 | Ctrl+Shift+[ pe o formă de deasupra unui text: textul se vede acum peste formă. |
| PRE-093 | Grupare | Leagă mai multe casete, ca să se mute și să se mărească împreună. | Format formă → Aranjare → Aliniază ▾ → ▣ Grupează | Ctrl+G / Ctrl+Shift+G | da | 2 | Steaua și dreptunghiul rotunjit din `bogat.sslides` sunt grupate: un clic le alege pe amândouă. |
| PRE-094 | Rotire și oglindire | Rotește caseta cu mânerul sau cu 90°, o oglindește orizontal sau vertical. | Format formă → Aranjare → ⟳ Rotire ▾ | Alt+← / Alt+→ | da | 2 | Steaua din `bogat.sslides` e întâi oglindită, apoi rotită, cu unghiul din fișier. |
| PRE-095 | Mutare fină | Mută caseta aleasă cu săgețile, câte puțin. | pe slide | săgeți (Shift = mai mult) | da | 2 | O săgeată la dreapta mută caseta 1 punct, cu Shift 10 puncte. |
| PRE-096 | Poziție și mărime exacte | Scrie lățimea, înălțimea și locul casetei în cm, cu proporții păstrate. | Format formă → Dimensiune → 📐 Poziție și mărime | — | da | 3 | Lățime 10 cm: caseta are exact 10 cm pe rigla slide-ului; cu proporții, înălțimea se schimbă la fel. |
| PRE-097 | Panoul Obiecte | Vede lista casetelor slide-ului, le alege, le schimbă ordinea, le ascunde. | Pornire → Desen → ☰ Obiecte ▾ | — | da | 3 | O casetă ascunsă din panou nu se vede nici pe slide, nici în prezentare; „Arată tot” o readuce. |
| PRE-098 | Grila și ghidajele | Arată linii la fiecare centimetru sau ghidaje trase de mână, de care se lipesc casetele. | Vizualizare → Afișare → # Grilă / ┼ Ghidaje | Shift+F9 / Alt+F9 | da | 3 | `bogat.sslides` arată ghidajele lui la pozițiile din fișier; nici grila, nici ghidajele nu apar în prezentare. |
| PRE-099 | Rigla | Vede centimetrii slide-ului sus și în stânga, cu locul casetei alese colorat. | Vizualizare → Afișare → 📏 Riglă | — | da | 3 | O casetă la 5 cm de marginea stângă: rigla colorează zona începând de la 5. |
| PRE-100 | Zoom | Mărește sau micșorează slide-ul în editor (25–300 %) sau „Potrivit”. | Vizualizare → Zoom; bara de jos | — | da | 2 | Zoom 200 %: slide-ul se mărește și apar barele de derulare; ⤢ Potrivire îl aduce cât încape. |

## Etapa 7 — Salvarea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-101 | Salvează | Salvează prezentarea; prima dată alege locul și numele (propus din titlu). | Fișier → Salvează; 💾 sus | Ctrl+S | da | 1 | Deschizi `minim.sslides`, Ctrl+S: fișierul scris are același conținut JSON (fără data salvării). |
| PRE-102 | Salvează ca | Salvează o copie cu alt nume sau în alt loc. | Fișier → Salvează ca… | Ctrl+Shift+S | da | 1 | Salvezi ca „copie.sslides”: originalul rămâne neschimbat, iar fereastra lucrează pe copie. |
| PRE-103 | Păstrează tot la salvare | Tot ce a pus omul se regăsește la redeschidere: teme, animații, tabele, sunete. | la salvare | — | da | 2 | `bogat.sslides` deschis și salvat: același conținut JSON ca originalul (fără data salvării). |
| PRE-104 | Salvare automată | Prezentarea se salvează singură la scurt timp după fiecare schimbare. | Fișier → Opțiuni… | — | da | 2 | Schimbi un titlu și închizi aplicația forțat după 3 secunde: la redeschidere titlul e cel nou. |
| PRE-105 | Recuperează nesalvatele | Regăsește prezentările nesalvate din ultimele 7 zile. | Fișier → Recuperează prezentările nesalvate… | — | da | 2 | Prezentare nouă nesalvată, aplicația închisă forțat: la repornire prezentarea apare în listă și se deschide. |
| PRE-106 | Versiuni mai vechi | Vede și readuce variantele salvate înainte, cu comparare. | Fișier → Versiuni mai vechi… | — | da | 3 | Salvezi de trei ori cu titluri diferite: lista are variantele, iar readucerea uneia îi pune titlul vechi. |
| PRE-107 | Salvează înapoi în .pptx | O prezentare deschisă din .pptx se salvează la loc în același .pptx. | Fișier → Salvează (întreabă o dată) | Ctrl+S | da | 3 | Deschizi un .pptx, schimbi un titlu, Ctrl+S „În .pptx”: redeschis, .pptx-ul are titlul nou și restul neschimbat. |
| PRE-108 | Proprietățile fișierului | Scrie titlul, subiectul, autorul și clasificarea prezentării. | Fișier → Proprietăți… | — | parțial | 3 | Proprietățile din `bogat.sslides` apar în fereastră; eticheta de clasificare se vede lângă numele fișierului. |
| PRE-109 | Opțiunile modulului | Alege ortografia la scris, salvarea automată, grila și ghidajele. | Fișier → Opțiuni… | — | da | 3 | Oprești ortografia la scris: sublinierile dispar; repornești aplicația și alegerea rămâne. |

## Etapa 8 — Prezentarea pe ecran
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-110 | Prezintă de la început | Pornește prezentarea pe tot ecranul, de la primul slide. | Expunere diapozitive → ▶ De la început | F5 | da | 1 | F5 pe `minim.sslides`: slide-ul de titlu ocupă tot ecranul, fără bare și fără cursor rămas pe el. |
| PRE-111 | Înainte și înapoi | Trece la slide-ul sau pasul următor și înapoi, cu mausul sau tastele. | în prezentare | clic, → ↓ Spațiu Enter PageDown / ← ↑ Backspace PageUp | da | 1 | Pe 3 slide-uri fără animații: două apăsări pe → ajung la al treilea, o apăsare pe ← revine la al doilea. |
| PRE-112 | Ieșire din prezentare | Iese din prezentare înapoi în editor, la slide-ul unde era. | în prezentare | Esc | da | 1 | Esc pe slide-ul 3: editorul se redeschide cu slide-ul 3 ales. |
| PRE-113 | Notițele vorbitorului | Scrie sub slide ce are de spus; nu le vede publicul. | Vizualizare → ▭ Normal (panoul de sub slide) | — | da | 1 | `bogat.sslides` slide 1: notițele lui apar sub slide în editor și la prezentator, nu pe ecranul publicului. |
| PRE-114 | Prezintă de la slide-ul curent | Pornește prezentarea de la slide-ul pe care lucrează. | Expunere diapozitive → ▷ Din diapozitivul curent | Shift+F5 | da | 2 | Pe slide-ul 3, Shift+F5: prezentarea începe cu slide-ul 3. |
| PRE-115 | Vederea prezentatorului | Vede slide-ul, următorul, notițele (mărite sau micșorate) și cronometrul. | Expunere diapozitive → 🗒 Prezentator | Alt+F5 | da | 2 | Alt+F5 pe `bogat.sslides`: se văd slide-ul curent, cel următor, notițele lui și ceasul care merge. |
| PRE-116 | Al doilea ecran | Publicul vede slide-ul pe proiector, omul vederea prezentatorului pe laptop. | Expunere diapozitive → 🖵 Ecran (Automat / Doar ecranul acesta / un monitor) | — | da | 2 | Cu proiector legat, F5: proiectorul arată doar slide-ul, laptopul vederea prezentatorului; → le mută pe amândouă. |
| PRE-117 | Salt la un slide | Sare la orice slide (număr și Enter, grila tuturor), la primul sau la ultimul. | în prezentare | număr + Enter; G; Home / End | da | 2 | Scrii 4 și Enter: apare slide-ul 4; End arată ultimul slide vizibil, cu animațiile lui terminate. |
| PRE-118 | Ecran negru sau alb | Face ecranul negru sau alb ca să atragă atenția la vorbitor. | în prezentare | B / W | da | 2 | B: ecranul publicului e negru; încă un B readuce slide-ul exact la pasul la care era. |
| PRE-119 | Avans automat | Slide-ul trece singur după un număr de secunde. | Tranziții → Temporizare → Avans automat | — | da | 2 | Slide-ul 3 din `bogat.sslides` trece singur la următorul după 8 secunde. |
| PRE-120 | Legături | Pune pe text sau formă o legătură spre o adresă web sau un e-mail. | Inserare → Linkuri → 🔗 Link | — | da | 2 | Clic în prezentare pe forma „Eroul” din `bogat.sslides`: se urmează legătura din fișier. |
| PRE-121 | Acțiuni la clic | Un clic pe casetă sare la alt slide, redă un sunet sau pornește la trecerea mausului. | Inserare → Linkuri → 🔗 Link | — | da | 3 | O formă cu „sari la ultimul slide”: un clic pe ea în prezentare duce direct la ultimul slide. |
| PRE-122 | Zoom de slide | Pune miniatura altui slide; clic pe ea sare acolo, apoi revine. | Inserare → Linkuri → 🔍 Zoom de slide… | — | da | 3 | Clic pe miniatura slide-ului 5 de pe slide-ul 1: apare 5, iar după el se revine la slide-ul 1. |
| PRE-123 | Laser și creion | Arată cu un punct roșu sau scrie pe slide în prezentare, apoi păstrează desenul sau nu. | în prezentare | Ctrl+L / Ctrl+P / Ctrl+I; E șterge | da | 3 | Desenezi un cerc, Esc, „Păstrezi desenele?” Da: cercul apare ca poză pe slide-ul din editor. |
| PRE-124 | Vedere de citire | Rulează prezentarea într-o fereastră, cu ◀ ▶ și „Slide x din n”. | Vizualizare → 📖 Vizualizare citire | — | da | 3 | Vederea de citire arată „Slide x din n” în fereastră; ◀ ▶ trec prin slide-uri, Esc o închide. |
| PRE-125 | Prezentări personalizate și interval | Face variante cu nume, cu slide-urile alese, sau prezintă doar de la un slide la altul. | Expunere diapozitive → ☰ Personalizată; Configurare | — | da | 3 | Prezentarea personalizată din `bogat.sslides` arată doar slide-urile ei, în ordinea din fișier. |
| PRE-126 | Buclă și chioșc | Prezentarea o ia de la capăt după ultimul slide; în chioșc merge singură, fără clicuri. | Expunere diapozitive → Configurare → 🔁 Buclă / 🖥 Chioșc | — | da | 3 | `bogat.sslides` (cu buclă): după ultimul slide vizibil revine primul; în chioșc un clic nu schimbă slide-ul. |
| PRE-127 | Repetă cu cronometru | Repetă prezentarea cu ceasul pe fiecare slide; timpii devin avans automat. | Expunere diapozitive → ⏱ Repetă | — | da | 3 | Stai 6 secunde pe slide-ul 1 și „Păstrează”: slide-ul 1 are avans automat de 6 secunde. |
| PRE-128 | Narațiunea înregistrată | Înregistrează vocea pe fiecare slide, cu timpii lui; alege dacă se redă și dacă se folosesc timpii. | Expunere diapozitive → 🎙 Înregistrează; 🔊 Redă narațiunile; ⏲ Folosește duratele | — | da | 3 | Înregistrezi 5 secunde pe slide-ul 1: la F5 vocea pornește singură, slide-ul stă cel puțin 5 secunde. |

## Etapa 9 — Tranziții și animații
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-129 | Tranziția slide-ului | Alege cum intră slide-ul: estompare, împingere, ștergere, cub… (21). | Tranziții → Tranziție la acest diapozitiv | — | da | 2 | La F5 pe `bogat.sslides`, slide-ul 2 intră împins de jos, iar slide-ul 5 șters pe diagonală. |
| PRE-130 | Tranziția pe toate | Pune aceeași tranziție pe toate slide-urile. | Tranziții → Temporizare → La toate | — | da | 2 | „La toate” după Estompare: fiecare slide din prezentare intră estompat. |
| PRE-131 | Previzualizarea tranziției | Vede tranziția o dată pe slide-ul mare, fără să pornească prezentarea. | Tranziții → Examinare → ▶ | — | da | 3 | ▶: slide-ul intră o dată cu tranziția lui, apoi editorul rămâne cum era. |
| PRE-132 | Direcția și durata tranziției | Alege din ce parte intră slide-ul și cât ține tranziția (0,1–10 s). | Tranziții → Opțiuni efect; Temporizare → Durata tranziției | — | da | 3 | Slide-ul 1 din `bogat.sslides` intră în 1,25 secunde; slide-ul 2 urcă de jos. |
| PRE-133 | Sunetul tranziției | Alege un sunet care se aude la intrarea slide-ului (8 gata făcute sau unul propriu). | Tranziții → Temporizare → Sunet | — | da | 3 | La intrarea slide-ului 2 din `bogat.sslides` se aude clicul. |
| PRE-134 | Transformarea | Casetele comune a două slide-uri alunecă din locul vechi în cel nou. | Tranziții → Tranziție la acest diapozitiv → Transformare | — | da | 3 | Slide duplicat cu titlul mutat jos: la tranziție titlul alunecă din locul vechi în cel nou, fără să dispară. |
| PRE-135 | Animație de intrare | Face o casetă să apară la clic: apare, se estompează, urcă, zboară… | Animații → Animație | — | da | 2 | Slide-ul n1 din `animatii.sslides`: pașii și ce e ascuns după fiecare clic sunt exact ca în `animatii.asteptat.json`. |
| PRE-136 | Când pornește animația | La clic, odată cu cea de dinainte sau după ea; prima poate porni singură. | Animații → Temporizare → Pornire | — | da | 2 | Slide-ul n2 din `animatii.sslides`: titlul intră singur, apoi încă 2 clicuri, ca în `animatii.asteptat.json`. |
| PRE-137 | Punctele pe rând | Punctele unei liste intră câte unul la clic, cu subpunctele lor. | Animații → Animație → pe paragrafe | — | da | 2 | Slide-ul n3 din `animatii.sslides`: 3 clicuri, câte un punct de prim nivel la fiecare, rândul gol sărit. |
| PRE-138 | Accent și ieșire | Face o casetă să pulseze, să se rotească sau să plece de pe slide. | Animații → Animație | — | da | 3 | Caseta „Cinci” din slide-ul n1 dispare la al treilea clic și nu mai apare pe slide. |
| PRE-139 | Căi de mișcare | Mută caseta pe un drum: linie, arc, cerc, zigzag, buclă sau desenat de mână. | Animații → Animație → Cale; ✏ Desenează calea | — | da | 3 | Caseta „A” din slide-ul n2 se mișcă pe drumul din fișier și rămâne la capătul lui. |
| PRE-140 | Durata, întârzierea și ordinea | Alege cât ține animația, după cât pornește și ordinea lor, în panoul de animații. | Animații → Temporizare; Animație complexă → ✦ Panou animație | — | da | 3 | „Trei” din slide-ul n1 pornește la 1,5 s; slide-ul n2 urmează ordinea din fișier, ca în `animatii.asteptat.json`. |
| PRE-141 | Mai multe animații pe casetă | Pune pe aceeași casetă intrare, mișcare și ieșire, una după alta. | Animații → Animație complexă → ＋ Adaugă animație | — | da | 3 | Steaua din slide-ul n4 face cele trei animații ale ei la rând, în ordinea din `animatii.asteptat.json`. |
| PRE-142 | Declanșator | Animația pornește la clic pe o anumită casetă, nu la clicul obișnuit. | Animații → Animație complexă → ⚡ Declanșator | — | da | 3 | Slide-ul n4: un clic pe „Arată” pornește cele două texte, unul după altul, ca în `animatii.asteptat.json`. |
| PRE-143 | Pensula de animație | Copiază animația unei casete pe alta. | Animații → Animație complexă → 🖌 | — | da | 3 | Pensula de pe o casetă cu „Urcă”, 1 s: a doua casetă primește aceeași animație, cu aceeași durată. |
| PRE-144 | Previzualizarea animațiilor | Vede animațiile slide-ului rulând în editor, pas cu pas. | Animații → Examinare → ▶ | — | da | 3 | ▶ pe slide-ul n1: cele cinci casete apar și pleacă în ordinea pașilor, apoi editorul revine. |

## Etapa 10 — Tabele și grafice
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-145 | Pune un tabel | Alege din grilă câte rânduri și coloane vrea (până la 8 × 8, apoi crește). | Inserare → Tabele → ▦ Tabel ▾ | — | da | 2 | Alegi 3 × 4: apare un tabel cu 3 rânduri și 4 coloane, cu primul rând colorat ca antet. |
| PRE-146 | Scrie în tabel | Scrie în celule și trece de la una la alta cu Tab. | în tabel | Tab / Shift+Tab | da | 2 | Scrii în prima celulă, Tab, scrii: textul ajunge în celula a doua din același rând. |
| PRE-147 | Rânduri și coloane | Adaugă sau scoate rânduri și coloane față de celula curentă. | Aspect (la tabel) → Rânduri și coloane | — | da | 2 | „Rând dedesubt” în rândul 1: tabelul are un rând nou gol între rândurile 1 și 2. |
| PRE-148 | Îmbinare, lățimi, înălțimi | Unește sau împarte celule; trage marginile coloanelor și rândurilor sau le face egale. | Aspect (la tabel) → Rânduri și coloane; ⇹ / ⇳ | — | da | 3 | Tabelul din `bogat.sslides` arată celula îmbinată și lățimile coloanelor din fișier. |
| PRE-149 | Stilul tabelului | Alege stilul și culoarea lui, antetul, rândurile alternate, prima coloană, rândul de total. | Proiectare tabel → Stiluri tabel / Opțiuni stil tabel | — | da | 3 | Debifezi „Rânduri alternate”: rândurile au același fundal; stilul „întunecat” dă fundal închis cu text deschis. |
| PRE-150 | Chenarele tabelului | Alege ce linii se văd (toate, contur, interior, orizontale, fără), grosimea și culoarea lor. | Proiectare tabel → Desenare borduri | — | da | 3 | Tabelul din `bogat.sslides` are doar chenarele alese în fișier. |
| PRE-151 | Formatul celulelor | Aliniază și rotește textul în celule, pune fundal, culoare, aldin pe celule anume. | Aspect (la tabel) → Aliniere; Proiectare tabel | — | da | 3 | Celula colorată din tabelul din `bogat.sslides` are fundalul și textul din fișier. |
| PRE-152 | Lipește celule dintr-o foaie | Lipește celule copiate dintr-o foaie de calcul; tabelul crește cât trebuie. | în tabel | Ctrl+V | da | 3 | Copiezi 4 × 3 celule din Sheets și le lipești în tabel: apar în celulele lor, tabelul crește. |
| PRE-153 | Foaie de calcul pe slide | Pune o foaie din .xlsx / .ods / .csv ca tabel, cu valorile calculate, legată de fișier. | Inserare → Tabele → ▦ Foaie de calcul… | — | parțial | 3 | Un .csv cu 5 rânduri: apare un tabel cu 5 rânduri; după schimbarea fișierului, ↻ aduce valorile noi. |
| PRE-154 | Pune un grafic | Pune un grafic cu date de început, pe care le schimbă. | Inserare → Ilustrații → 📊 Grafic | — | da | 2 | Graficul din slide-ul 4 al `bogat.sslides` se desenează din datele lui, cu titlul „Note pe capitole”. |
| PRE-155 | Datele graficului | Schimbă cifrele și numele, adaugă rânduri și serii, lipește din Sheets. | Proiectare diagramă → Date → ✎ Date | — | da | 2 | Schimbi o valoare din 9 în 20: coloana ei se înalță pe loc, axa se reface. |
| PRE-156 | Tipul graficului | Alege coloane, bare, linie, arie, plăcintă, inel, puncte, combinat (24 de tipuri). | Proiectare diagramă → Tip | — | da | 3 | Același set de date ca „linie” și ca „plăcintă”: valorile se văd corect în amândouă. |
| PRE-157 | Elementele graficului | Pune titlu, titlurile axelor, valorile pe grafic, legenda (unde vrea) și grila. | Proiectare diagramă → Aspecte diagramă | — | da | 3 | Graficul din `bogat.sslides` are titlurile axelor, valorile scrise și legenda la locul din fișier. |
| PRE-158 | Culorile și formatul graficului | Alege una din 6 palete, umplerea, conturul, fontul și culoarea textului graficului. | Proiectare diagramă → Stiluri diagramă; Format (la grafic) | — | da | 3 | Graficul din `bogat.sslides` are paleta și fundalul din fișier, pe slide și în PDF. |
| PRE-159 | Seriile graficului | Ascunde serii și schimbă rândurile cu coloanele. | Proiectare diagramă → Date → ☑ Serii / ⇆ Rânduri ↔ coloane | — | da | 3 | Graficul din `bogat.sslides` nu arată seria ascunsă, nici în legendă; datele ei rămân în tabel. |

## Etapa 11 — Tipărirea și exportul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-160 | Export PDF | Face un PDF cu un slide pe pagină, de trimis pe e-mail. | Fișier → Export → Export PDF… | — | da | 1 | PDF din `bogat.sslides`: 5 pagini (fără slide-ul ascuns), cu textul care se poate selecta și căuta. |
| PRE-161 | Tipărește | Tipărește slide-urile la imprimantă, câte unul pe pagină. | Fișier → Tipărește… | Ctrl+P | da | 1 | Ctrl+P pe `minim.sslides`: fereastra de tipărire arată o pagină cu slide-ul de titlu întreg. |
| PRE-162 | Pagini de notițe | Tipărește sau face PDF cu slide-ul sus și notițele dedesubt, pe A4. | Fișier → PDF cu notițe… / Tipărește paginile de notițe… | — | da | 2 | PDF cu notițe din `bogat.sslides`: pagina 1 are slide-ul de titlu sus și notițele lui dedesubt. |
| PRE-163 | Pliante | Pune 2, 3, 4, 6 sau 9 slide-uri pe o pagină A4, ca PDF sau la imprimantă. | Fișier → Pliante PDF / Tipărește pliante | — | da | 2 | Pliante cu 3 pe pagină din cele 5 slide-uri vizibile ale `bogat.sslides`: 2 pagini, cu rânduri de notițe lângă fiecare slide. |
| PRE-164 | Schița tipărită | Tipărește sau face PDF doar cu titlurile și textul slide-urilor. | Fișier → PDF cu schița… / Tipărește schița… | — | da | 3 | PDF cu schița din `bogat.sslides`: titlurile slide-urilor în ordine, cu punctele pe nivelurile lor. |
| PRE-165 | Export .pptx | Salvează o copie .pptx, cu text editabil, poze, notițe, animații și tranziții. | Fișier → Export → Export .pptx… | — | da | 2 | `bogat.sslides` exportat .pptx și redeschis în suită: aceleași slide-uri, texte, notițe și tranziții. |
| PRE-166 | Export .pptx cu parolă | Salvează un .pptx care se deschide doar cu parola. | Fișier → Export → Export .pptx cu parolă… | — | da | 3 | .pptx cu parola „abc”: la deschidere se cere parola; cu altă parolă nu se deschide. |
| PRE-167 | Export .pptx cu semnătură digitală | Salvează un .pptx cu semnătura omului în el, din certificatul lui. | Fișier → Export (.pptx cu semnătura ta digitală) | — | da | 3 | Fișierul ieșit arată semnătura ca validă; schimbat cu un octet, semnătura apare ca stricată. |
| PRE-168 | Export .odp | Salvează o copie .odp, cu texte, liste, forme, poze, tabele și notițe. | Fișier → Export → Export .odp… | — | da | 3 | `bogat.sslides` exportat .odp și redeschis: aceleași titluri, liste și notițe pe aceleași slide-uri. |
| PRE-169 | Prezentare de rulat și șablon | Salvează .ppsx (pornește direct pe tot ecranul) sau șablon .potx pentru prezentări noi. | Fișier → Export → .ppsx… / Export șablon (.potx)… | — | da | 3 | .ppsx deschis în suită pornește direct prezentarea; din .potx iese o prezentare nouă, fără nume. |
| PRE-170 | Slide-urile ca poze | Salvează slide-ul curent sau toate slide-urile ca poze PNG. | Fișier → Export → Export imagine PNG… / toate slide-urile ca PNG… | — | da | 2 | PNG din `minim.sslides`: 1280 × 720 (sau mai mare, la aceleași proporții), cu titlul citibil. |
| PRE-171 | GIF animat | Face un GIF care trece prin slide-uri, de pus pe un site sau într-un mesaj. | Fișier → Export → Export GIF animat… | — | da | 3 | GIF din `bogat.sslides`: 640 × 360, 5 cadre (fără cel ascuns), se repetă la nesfârșit. |
| PRE-172 | Video din prezentare | Face un film MP4 din slide-uri, cu tranziții și cu narațiunea înregistrată. | Fișier → Export → Fă video din prezentare (MP4)… | — | parțial | 3 | Video din 3 slide-uri fără avans: filmul ține 15 secunde, câte 5 pe slide. |
| PRE-173 | Împachetează prezentarea | Pune într-un dosar sau într-un .zip prezentarea, copiile .pptx / .odp și o pagină care o rulează în browser. | Fișier → Export → Împachetează prezentarea… / într-o arhivă .zip… | — | da | 3 | În dosar apar cele 4 fișiere; pagina .html deschisă în browser rulează slide-urile cu → și ←. |
| PRE-174 | Trimite în Docs | Deschide în Docs schița prezentării sau pliantele cu poza slide-ului și notițele. | Fișier → Export → Docs: schița / pliante cu notițe | — | da | 3 | „Pliante cu notițe” din `bogat.sslides`: documentul are câte o poză de slide urmată de notițele lui. |
| PRE-175 | Verifică compatibilitatea | Vede dinainte ce se pierde sau se schimbă la salvarea în .pptx sau .odp. | Revizuire → ⚖ Compatibilitate | — | da | 3 | Pe `bogat.sslides`, pentru .odp: lista numește clipul și animațiile, cu slide-ul fiecăruia. |

## Etapa 12 — Coordonatorul (modelele slide-urilor) și paginile tipărite
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-176 | Coordonatorul slide-urilor | Pune o siglă sau un text o singură dată, ca să apară pe toate slide-urile. | Vizualizare → Vizualizări coordonator → ▣ Coordonator diapozitive | — | da | 3 | `bogat.sslides`: casetele coordonatorului apar în spatele slide-urilor 1–5, dar nu pe slide-ul 6. |
| PRE-177 | Coordonatorul pe aspecte | Pune casete doar pe slide-urile cu un aspect; le ascunde pe un slide anume. | Coordonator diapozitive → lista aspectelor; Ascundere grafică de fundal | — | da | 3 | Slide-ul 6 din `bogat.sslides` nu are nicio casetă a coordonatorului. |
| PRE-178 | Coordonatorul paginilor tipărite | Alege ce apare pe pliante și pe paginile de notițe: antet, subsol, dată, număr. | Vizualizare → ▤ Coordonator documente / 🗒 Coordonator notițe | — | da | 3 | Pliantele din `bogat.sslides` au câte 6 slide-uri pe pagină, antetul și data din fișier în colțuri. |
| PRE-179 | Pagina de note | Vede fiecare slide pe o pagină A4 și scrie notițele direct sub el. | Vizualizare → 🗒 Pagină de note | — | da | 3 | Scrii pe pagina de note a slide-ului 2: textul apare și în panoul de notițe din vederea Normal. |

## Etapa 13 — Sunet și clipuri
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-180 | Pune un clip video | Pune pe slide un clip de pe disc (MP4, WebM). | Inserare → Media → 🎬 Video / sunet… | — | da | 2 | Pui un MP4 scurt: apare pe slide cu butoane de redare și rulează la clic pe ▶. |
| PRE-181 | Pune un sunet | Pune pe slide muzică sau voce (MP3, WAV, OGG, FLAC). | Inserare → Media → 🎬 Video / sunet… | — | da | 2 | Slide-ul 5 din `bogat.sslides`: sunetul se aude doar pe bucata păstrată, la volumul din fișier. |
| PRE-182 | Redare și pauză | Pornește și oprește clipul pe slide, în editor și în prezentare. | Redare (la clip) | — | da | 2 | În prezentare, clic pe clip îl oprește; încă un clic îl continuă de unde era. |
| PRE-183 | Pornește singur | Clipul sau sunetul pornește când apare slide-ul. | Redare (la clip) → Pornește singur | — | da | 3 | Clip cu „Pornește singur”: la intrarea slide-ului în prezentare rulează fără niciun clic. |
| PRE-184 | Clipul în ordinea clicurilor | Pornește, pune pauză sau oprește clipul la un anumit pas de animație. | Animații → Media: Redare / Pauză / Oprire | — | da | 3 | Clip cu „Redare” la pasul 2: primul clic arată doar o casetă, al doilea pornește clipul. |
| PRE-185 | Repetare și volum | Clipul o ia de la capăt; volumul e tare, mediu, încet sau fără sunet. | Redare (la clip) → Repetă / Volum | — | da | 3 | Clip de 3 secunde cu Repetă rulează încă după 10 secunde; „Fără sunet” nu se aude. |
| PRE-186 | Pe tot ecranul sau ascuns | Clipul acoperă ecranul cât rulează sau nu se vede decât cât rulează. | Redare (la clip) → Pe tot ecranul / Ascuns cât nu rulează | — | da | 3 | Sunet ascuns cu Pornește singur: difuzorul nu se vede în prezentare, dar sunetul se aude. |
| PRE-187 | Decupare, apariție, stingere | Alege de unde pornește și unde se oprește clipul; sunetul crește și scade lin. | Redare (la clip) → ⇤ / ⇥; Apariție / Stingere | — | da | 3 | Sunetul din `bogat.sslides` pornește la timpul din fișier și crește încet, în timpul de apariție. |
| PRE-188 | Semne în clip | Pune semne la momente din clip și sare la ele. | Redare (la clip) → 🔖 Semn aici | Alt+End / Alt+Home (în prezentare) | da | 3 | Sunetul din `bogat.sslides` are un semn; Alt+End în prezentare sare la el. |
| PRE-189 | Coperta clipului | Alege cadrul care se vede înainte de pornirea clipului. | Format video → 🖼 Coperta | — | da | 3 | Coperta pusă la secunda 2: pe slide și în miniatură se vede cadrul de la secunda 2. |
| PRE-190 | Muzică peste slide-uri | Sunetul continuă și pe slide-urile următoare, până la sfârșit. | Redare (la sunet) → Continuă pe slide-urile următoare | — | da | 3 | Muzică pornită pe slide-ul 1: se aude neîntrerupt până la slide-ul 4. |
| PRE-191 | Înregistrează sunet | Înregistrează vocea de la microfon și o pune pe slide. | Inserare → Media → 🎙 Înregistrează | — | da | 3 | Înregistrezi 3 secunde: pe slide apare un sunet de 3 secunde care se aude la redare. |
| PRE-192 | Înregistrare de ecran | Filmează tot ecranul sau o zonă și pune filmul pe slide. | Inserare → Media → 🖵 Înregistrare ecran | — | da | 3 | Filmezi o zonă 5 secunde: pe slide apare un clip de 5 secunde cu doar zona aleasă. |
| PRE-193 | Camera pe slide | Arată imaginea camerei în direct într-un cerc pe slide, în prezentare. | Inserare → Media → 📷 Cameo | — | parțial | 3 | Cu camera pornită, cercul arată imaginea ei în editor și în prezentare; camera se oprește la ieșire. |

## Etapa 14 — Lucrul cu alții și restul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| PRE-194 | Comentarii | Lasă comentarii pe slide-uri, cu răspunsuri și „Rezolvat”, fără să schimbe slide-ul. | Revizuire → Comentarii; Inserare → 💬 Comentariu nou | Ctrl+Enter (trimite) | da | 3 | Slide-ul 1 din `bogat.sslides` are comentariul cu răspunsul lui; miniatura poartă semnul de comentariu. |
| PRE-195 | Compară prezentările | Compară cu altă versiune și acceptă sau respinge fiecare diferență. | Revizuire → ⇄ Compară… | — | da | 3 | `bogat.sslides` comparat cu o copie cu un titlu schimbat: o singură diferență, „Acceptă” o aduce. |
| PRE-196 | Verifică accesibilitatea | Găsește poze fără text alternativ, slide-uri fără titlu, contrast slab. | Revizuire → Verifică accesibilitatea… | — | da | 3 | O poză fără text alternativ și un slide fără titlu: amândouă apar în listă; clic duce la slide. |
| PRE-197 | Căutarea comenzilor | Scrie ce vrea să facă și găsește comanda, fără să caute prin file. | oriunde în modul | Ctrl+K | da | 2 | Ctrl+K, scrii „slide nou”: comanda apare prima; Enter adaugă slide-ul. |
| PRE-198 | Macrocomenzi | Înregistrează pași repetați și îi rulează cu o scurtătură. | Vizualizare → Macrocomenzi → ⏺ Înregistrează | Ctrl+Shift+literă | parțial | 3 | Macrocomanda din `bogat.sslides` apare în listă și se păstrează la salvare, chiar dacă nu o rulezi. |
| PRE-199 | Mai multe ferestre | Deschide două prezentări alăturate, mută una în fereastră nouă, aranjează ferestrele. | Vizualizare → Fereastră → 🗗 Aranjează toate | — | parțial | 3 | Două prezentări „alăturate”: fiecare ocupă jumătate de ecran și se lucrează independent. |
| PRE-200 | Tonuri de gri și alb-negru | Vede în editor cum arată slide-urile tipărite fără culori. | Vizualizare → Color / Tonuri de gri | — | da | 3 | ◐ Tonuri de gri: editorul e gri; prezentarea și PDF-ul rămân colorate. |

## Ce nu se cere în OS
| Cod | Funcția | De ce nu |
|---|---|---|
| PRE-201 | Partajare și lucru deodată cu alții | cere un serviciu de pe internet; nici suita nu o are (nu) |
| PRE-202 | Dictare și subtitrări automate | cer recunoaștere de vorbire printr-un serviciu (nu) |
| PRE-203 | Ajutor AI: idei de așezare, asistent, antrenor pentru vorbire | cer AI (nu) |
| PRE-204 | Programe suplimentare instalate în modul | depind de magazinul altor programe (nu) |
| PRE-205 | Poze din biblioteci de pe internet | cere internet și biblioteci străine (nu) |
| PRE-206 | Clip de pe internet | suita pune doar coperta cu legătura, clipul se vede în browser (parțial) |
| PRE-207 | Formulare online și bucăți legate între programe | cer un serviciu de pe internet (nu) |
| PRE-208 | Prezentare prin internet | cere un server de difuzare (nu) |
| PRE-209 | Căutare pe internet a cuvântului ales | cere internet (nu) |

## Ținta pentru aplicația din OS
- **Treapta 1 trecută** = toate probele cu treapta 1 trec. Lista codurilor: PRE-001, PRE-003, PRE-007, PRE-013…017, PRE-027…031, PRE-033…037, PRE-039, PRE-044…045, PRE-047, PRE-062, PRE-101…102, PRE-110…113, PRE-160…161 (31 de coduri).
- Scorul aplicației din OS se socotește la fel ca al suitei: (da + 0,5 × parțial) / total, separat pe treaptă. Suita azi: treapta 1 = 100 %, treapta 2 = 98,5 %, treapta 3 = 95,1 % (cele 9 funcții care nu se cer în OS n-au treaptă și intră doar în total).
- **Ordinea care merită**: cititorul și scriitorul `.sslides` (cu `minim`, `gol`, `ciudat`, `bogat`) → desenarea slide-ului (tema, text, liste, poze, 4–5 forme simple) → editarea casetelor (alege, mută, scrie, aldin, culoare) → F5 pe tot ecranul → PDF. Abia apoi animațiile (cu `animatii.asteptat.json`) și .pptx.
- **Un singur desenator de slide** pentru editor, miniaturi, prezentare, PDF, PNG și tipărire: altfel apar diferențe de un rând sau de un pixel între ele, pe care omul le vede imediat.
- **Textul**: rândurile se rup la lățimea casetei cu aceeași regulă peste tot; fonturile temei au înlocuitori, deci OS-ul trebuie să aibă cel puțin un font cu și unul fără serife cu ș, ț, ă, î, â (cu virgulă dedesubt, nu cu sedilă).
- **Prezentarea** trebuie să răspundă la tastă sub 100 ms și să nu sară pași: pașii la clic se calculează din fișier exact ca în `animatii.asteptat.json`, iar slide-urile ascunse se sar.
- **Memoria**: pozele și clipurile sunt în fișier; decodează-le doar la nevoie și ține miniaturile mici: o prezentare cu 30 de poze mari nu trebuie să umple memoria unui calculator cu 8 GB.
- **Nu pierde ce nu înțelegi**: câmpurile necunoscute se păstrează și se scriu înapoi neatinse (`slides.md` §8), aici putem fi mai buni decât suita.
