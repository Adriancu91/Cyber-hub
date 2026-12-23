# Funcțiile modulului Video (Cyber Office Studio), în ordinea folosirii

Scris de agentul `suita-os`, 23 dec 2026 (pasul 4 din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026), și inventarele lui interne. Doar descriere scrisă de noi; niciun rând de cod din suită.
Formatul fișierului: `suite-video` (`.svideo`): formatul `.svideo` nu e descris încă în hub (vezi `suita-os/INVENTAR.md`: e doar „rețeta” montajului, iar pozele, clipurile și sunetele rămân pe disc, legate prin cale).

## Pe scurt
- 100 de funcții, în 12 etape, așezate cum le folosește un om: întâi ce face în prima oră, apoi în prima săptămână, apoi restul.
- În suită azi: da 90, parțial 2, nu 8 (scor (da + 0,5 × parțial) / total = 91,0 %).
- Treapta 1 (prima oră): 18 funcții · Treapta 2 (prima săptămână): 37 · Treapta 3 (restul): 37 (plus 8 funcții la „Ce nu se cere în OS”, fără treaptă).
- Greul pentru OS: citirea clipurilor (.mp4, .webm) și mai ales **scrierea filmului**. În suită, filmul .mp4 se face cu un program extern de codare video, instalat separat; fără el, suita scrie doar .webm, în timp real. În OS va trebui un codificator video și audio propriu.
- Proiectul `.svideo` ține doar căile spre fișiere: dacă omul mută pozele, montajul trebuie să spună clar ce lipsește, nu să cadă.
- Previzualizarea trebuie să țină pasul (30 de cadre pe secundă) pe un laptop cu placă video integrată: clipurile mari se redau dintr-o copie mai mică.
- Textele și subtitrările cer diacritice românești corecte și în filmul exportat, nu doar pe ecran.

## Cum se citește
- **Cod**: stabil, nu se renumerotează niciodată (VID-001 …). O funcție nouă primește următorul număr liber.
- **În suită**: da / parțial / nu — cum e azi în suită (după inventarele interne, verificat în cod unde era îndoială).
- **Treapta**: 1 = prima oră (fără ea omul se oprește), 2 = prima săptămână, 3 = restul.
- **Proba**: cum verifici în OS că funcția merge, într-o propoziție măsurabilă (ce faci, ce trebuie să vezi). Pentru Video nu există încă fișiere de probă în hub: probele folosesc 5 poze .jpg, un clip .mp4 de telefon (1080p, cu sunet, ~30 s) și o melodie .mp3, alese de cine testează.

## Etapa 1 — Proiectul nou și adăugarea pozelor și clipurilor
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-001 | Proiect nou | Începe un film gol | Acasă → Video; bara de sus → Nou | — | da | 1 | Apeși Nou: banda e goală, numele arată „Video nou”, iar Export nu se poate apăsa. |
| VID-002 | Adaugă poze și clipuri | Alege de pe calculator pozele și clipurile filmului | Conținutul tău → Poze / clipuri… | — | da | 1 | Alegi 5 poze și un clip: apar pe bandă, în ordinea aleasă, cu miniaturi. |
| VID-003 | Tragerea fișierelor în fereastră | Trage pozele din dosar peste fereastră sau între două cadre | fereastra Video; banda | — | da | 2 | Tragi o poză între cadrele 2 și 3: ea devine cadrul 3, celelalte se mută la dreapta. |
| VID-004 | Pozele și clipurile obișnuite | Folosește poze .jpg, .png, .webp, .bmp și clipuri .mp4, .webm | Conținutul tău → Poze / clipuri… | — | da | 1 | O .jpg și un .mp4 de telefon se văd pe bandă și se redau, clipul cu sunetul lui. |
| VID-005 | Alte feluri de clipuri | Folosește și clipuri .mov, .avi, .mkv sau .gif animat | Conținutul tău → Poze / clipuri… | — | da | 3 | Adaugi un .gif animat: intră ca clip care se mișcă, nu ca poză nemișcată. |
| VID-006 | Biblioteca „Conținutul tău” | Păstrează pozele aduse chiar dacă le scoate de pe bandă | bara din stânga → Conținutul tău | — | da | 2 | Scoți un cadru de pe bandă: poza rămâne în bibliotecă și se poate trage din nou, și după redeschidere. |
| VID-007 | Dosare în bibliotecă | Pune pozele și clipurile în dosare cu nume | Conținutul tău → Dosar | — | da | 3 | Faci dosarul „Peisaje”, muți 2 poze în el: lista dosarului arată doar cele 2. |
| VID-008 | Carton cu titlu | Pune un cadru plin de o culoare, cu un titlu, fără fișier | Conținutul tău → Carton | — | da | 2 | Pui un carton negru „Sfârșit” după ultima poză: apare pe bandă și în film, 3 secunde. |
| VID-009 | Formatul filmului | Alege lat (16:9), vertical (9:16), pătrat (1:1) sau altul | bara de sus → lista Formatul filmului | — | da | 1 | Alegi 9:16: previzualizarea devine verticală, iar filmul exportat are 1080 × 1920. |
| VID-010 | Înlocuiește poza păstrând setările | Pune altă poză în locul uneia, cu textul și efectul păstrate | bara cadrului → ⇄ | — | da | 3 | Înlocuiești o poză cu text „Mama”: noua poză apare cu același text și aceeași durată. |
| VID-011 | Fișierele lipsă semnalate | Află la redeschidere ce poze sau clipuri nu mai sunt pe disc | la deschiderea proiectului | — | da | 2 | Muți o poză din dosar și redeschizi proiectul: un mesaj spune că un fișier lipsește, restul merge. |

## Etapa 2 — Ordinea și durata cadrelor
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-012 | Mutarea cadrelor pe bandă | Trage o poză în alt loc din bandă | banda (tragere); săgețile | ← → | da | 1 | Tragi cadrul 5 în fața cadrului 1: o linie arată locul, apoi el devine primul. |
| VID-013 | Durata unei poze | Alege câte secunde stă o poză pe ecran | Proprietăți → durata | — | da | 1 | Pui 5 s la o poză: lungimea filmului crește cu diferența, iar banda arată poza mai lată. |
| VID-014 | Aceeași durată la toate | Pune aceeași durată la toate pozele dintr-o alegere | Conținutul tău → Durată → Toate | — | da | 2 | Alegi 4 secunde: toate pozele stau 4 s, clipurile rămân cât erau. |
| VID-015 | Filmul de lungimea dorită | Filmul ține exact 30 s, 60 s sau cât melodia | Conținutul tău → Durată → Film de | — | da | 2 | Cu 10 poze și „30 secunde”, fiecare poză stă 3 s și filmul are 0:30. |
| VID-016 | Pozele pe ritmul melodiei | Pozele se schimbă pe bătăile muzicii | Durată → Film de → pe ritmul melodiei | — | da | 3 | Cu o melodie cu tobe clare, schimbările de poză cad pe bătăi, la cel mult 0,1 s. |
| VID-017 | Ștergerea unui cadru | Scoate o poză sau un clip din film | bara cadrului → 🗑 | Delete | da | 1 | Ștergi cadrul 2 din 5: rămân 4, fără gol, iar Ctrl+Z îl aduce înapoi pe locul lui. |
| VID-018 | Duplicare, copiere și lipire | Face o copie a cadrului sau îl lipește în alt loc ori alt proiect | bara cadrului → ⧉ | Ctrl+D / Ctrl+C / Ctrl+X / Ctrl+V | da | 2 | Copiezi un cadru cu text și îl lipești în alt proiect: apare cu același text și efect. |
| VID-019 | Alegerea și gruparea mai multor cadre | Alege mai multe cadre și le mută sau le șterge deodată | banda: Ctrl+clic / Shift+clic | Ctrl+G / Ctrl+Shift+G | da | 3 | Alegi 3 cadre cu Shift și le tragi: se mută toate trei împreună, în aceeași ordine. |
| VID-020 | Anulează și refă | Întoarce greșeala, în cel puțin 60 de pași | bara de sus ↶ ↷ | Ctrl+Z / Ctrl+Y | da | 1 | Faci 10 schimbări (ordine, durată, text): 10 × Ctrl+Z aduc proiectul exact ca la început. |
| VID-021 | Mărirea benzii | Mărește banda ca să vadă cadrele scurte sau o potrivește în fereastră | deasupra benzii → − / ＋ / Potrivește | Ctrl+rotița / Ctrl+0 | da | 2 | Ctrl+0 arată tot filmul pe lățimea benzii; Ctrl+rotița face cadrele mai late. |
| VID-022 | Lipirea magnetică | Textele și formele trase pe bandă se lipesc de începutul cadrelor | banda; comutatorul magnet | — | da | 3 | Tragi un text lângă începutul cadrului 3: se lipește exact de el; cu magnetul oprit nu. |
| VID-023 | Capitolele | Pune capitole cu nume și copiază lista lor | Conținutul tău → Capitole → Capitol / Lista | — | da | 3 | Două capitole dau lista „00:00 Început” și „01:10 Nunta”, iar în .mp4 apar în player. |

## Etapa 3 — Tăierea clipurilor
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-024 | Tăierea începutului și sfârșitului | Păstrează din clip doar bucata bună | Proprietăți → Decupare → Începe de aici / Se termină aici | — | da | 1 | Dintr-un clip de 30 s păstrezi 0:05–0:12: pe bandă clipul are 7 s și pornește cu secunda 5. |
| VID-025 | Împarte aici | Taie clipul în două la momentul de acum | Proprietăți → Decupare → Împarte aici | S | da | 1 | La 0:10 apeși S pe un clip de 30 s: apar două bucăți, de 10 s și de 20 s. |
| VID-026 | Scoate pauzele | Scoate singur tăcerile dintre fraze dintr-un clip vorbit | Proprietăți → Decupare → Scoate pauzele | — | da | 3 | Un clip cu trei pauze de 2 s iese cu aproximativ 6 s mai scurt, vorbele rămân întregi. |
| VID-027 | Salvează doar bucata | Salvează bucata tăiată ca fișier nou, repede, la calitatea originală | Proprietăți → Decupare → Salvează doar bucata | — | da | 3 | Bucata 0:05–0:12 devine un .mp4 de ~7 s, făcut în câteva secunde, la aceeași rezoluție. |
| VID-028 | Cadrul ca poză | Ia cadrul de acum ca poză și îl pune pe bandă, înghețat | Proprietăți → Decupare → Cadru ca poză | — | da | 3 | La 0:08 apeși: după clip apare o poză .png de 3 s cu exact imaginea de la 0:08. |
| VID-029 | Viteza clipului | Încetinește sau grăbește clipul, de la 0,1× la 16× | Proprietăți → Viteză | — | da | 2 | Un clip de 10 s la 2× ține 5 s pe bandă, iar vocea nu sună subțiată. |

## Etapa 4 — Încadrarea imaginii
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-030 | Încadrare: umple sau întreagă | Alege dacă poza umple cadrul sau se vede întreagă, cu margini sau fundal estompat | Proprietăți → Transformare → Încadrare; bara plutitoare ⬚ | — | da | 2 | O poză verticală într-un film lat, „întreagă pe fundal estompat”: poza se vede întreagă, marginile sunt ea însăși, neclară. |
| VID-031 | Decuparea cadrului | Alege ce parte din poză sau clip se vede, cu proporții | bara plutitoare → ✂ | Enter / Esc | da | 2 | Decupezi un clip lat la 9:16 pe mijloc: în film se vede doar banda din mijloc. |
| VID-032 | Rotire și oglindire | Întoarce cadrul cu 90°, puțin strâmb sau în oglindă | bara plutitoare → ⟳ / ⇋ / ⇵ | — | da | 2 | Un clip filmat culcat, rotit cu 90°: apare drept și în filmul exportat. |
| VID-033 | Poziție și mărime liberă | Trage poza pe imagine și o mărește din colțuri | Proprietăți → Transformare → Încadrare → Liberă | — | da | 3 | Micșorezi o poză la 50 % și o tragi în colț: în film apare la fel, în același colț. |
| VID-034 | Opacitatea cadrului | Face poza pe jumătate transparentă peste negru | Proprietăți → Transformare → Opacitate | — | da | 3 | Opacitatea 50 % pe o poză albă dă în film gri mediu; sunetul clipului nu scade. |

## Etapa 5 — Textele și subtitrările
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-035 | Text pe cadru | Scrie un titlu peste o poză sau un clip | Proprietăți → Text; bara plutitoare Aa | — | da | 1 | Scrii „Bună dimineața, țară!” pe primul cadru: se vede în redare și în film, cu diacriticele corecte. |
| VID-036 | Fontul, mărimea, culoarea, locul | Alege fontul, mărimea, culoarea, alinierea și locul textului | Proprietăți → Text | — | da | 2 | Mărimea 200 % și locul jos-stânga: textul e de două ori mai mare și stă jos, în stânga. |
| VID-037 | Contur, umbră și bandă sub text | Face textul citibil pe orice poză | Proprietăți → Text → Contur / Umbră / stilul cu bandă | — | da | 2 | Text alb cu contur negru peste zăpadă: literele se citesc datorită conturului. |
| VID-038 | Stiluri de titlu | Alege un aspect gata pentru titlu (bandă, neon, citat, bilet, tablă) | Proprietăți → Text → stil | — | parțial | 2 | Schimbi stilul unui titlu în „Neon”: textul rămâne același, se schimbă doar aspectul, și în film. |
| VID-039 | Apariția textului | Textul apare urcând, ca la mașina de scris, cuvânt cu cuvânt | Proprietăți → Text → Apariția textului | — | da | 3 | Cu „Mașină de scris”, la jumătatea apariției se văd doar primele litere. |
| VID-040 | Texte pe linia de timp | Pune un text care ține peste mai multe poze, de la o secundă la alta | bara din stânga → Text → Texte | — | da | 2 | Un text de la 0:02 la 0:09 peste trei poze se vede exact în acest interval. |
| VID-041 | Subtitrări scrise de mână | Pune subtitrări cu text, început și sfârșit | Text → Subtitrări → Subtitrare aici | — | da | 2 | Pui o subtitrare la 0:04, 2,5 s: apare la 0:04 și dispare la 0:06,5. |
| VID-042 | Import și export .srt | Aduce subtitrările dintr-un .srt sau le salvează ca .srt | Subtitrări → Import .srt… / Export .srt… | — | da | 2 | Un .srt cu 3 subtitrări și diacritice intră cu 3 rânduri; exportat înapoi are aceleași timpi. |
| VID-043 | Stilurile subtitrărilor | Alege casetă, cuvânt cu cuvânt, galben cu contur, bandă | Subtitrări → stil | — | da | 3 | Cu „cuvânt cu cuvânt”, cuvântul spus acum e evidențiat, celelalte nu. |
| VID-044 | Subtitrările arse în film | Subtitrările se văd în filmul exportat, pe orice player | la export, singur | — | da | 2 | Filmul exportat, deschis în alt player, arată subtitrarea la 0:04 fără fișier separat. |

## Etapa 6 — Muzica, vocea și sunetele
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-045 | Muzica de fundal | Pune o melodie sub tot filmul; se repetă și se stinge la final | Muzică și sunete → Muzică… | — | da | 1 | O melodie de 2 min sub un film de 1 min se aude de la început și se oprește odată cu filmul. |
| VID-046 | Volumul muzicii | Face muzica mai încet sau mai tare | Muzică și sunete → Volumul muzicii | — | da | 1 | Volumul 50 %: muzica se aude vizibil mai încet, în redare și în film. |
| VID-047 | Apariția și stingerea muzicii | Muzica pornește încet și se stinge încet | Muzică și sunete → Apariția / Stingerea muzicii | — | da | 2 | Cu stingere de 5 s, ultimele 5 s ale filmului au muzica tot mai încet, până la liniște. |
| VID-048 | Volumul clipului | Face mai încet sunetul unui clip sau îl oprește | Proprietăți → Audio | — | da | 2 | Volumul 0 pe un clip: în film clipul nu are sunet, muzica se aude. |
| VID-049 | Vocea înregistrată | Își înregistrează vocea la microfon peste film | Muzică și sunete → Voce → Înregistrează | — | da | 2 | Înregistrezi 10 s de la 0:05: vocea apare pe pista ei, de la 0:05, și în film. |
| VID-050 | Vocea din fișier | Pune o narare gata înregistrată, de unde e bara de timp | Muzică și sunete → Voce… | — | da | 2 | Pui o narare la 0:10: se aude de la 0:10, cu volumul ales. |
| VID-051 | Muzica scade sub voce | Muzica se face singură mai încet cât se aude vocea | singur, la redare și la export | — | da | 3 | Cât vorbește vocea, muzica e clar mai încet; după voce revine la volumul ales. |
| VID-052 | Sunete pe piste proprii | Adaugă efecte sau a doua melodie, oricâte, fiecare cu locul și volumul ei | Muzică și sunete → Sunet… | — | da | 3 | Pui un sunet de aplauze la 0:20: se aude exact atunci, peste muzică. |
| VID-053 | Separă sunetul clipului | Scoate sunetul clipului pe pista lui, ca să-l mute sau să-l șteargă | Proprietăți → Audio → Separă sunetul | — | da | 3 | Muți sunetul separat cu 1 s mai târziu: vorbele se aud cu 1 s după mișcarea buzelor. |
| VID-054 | Forma de undă | Vede pe bandă unde e muzica tare și unde e încet | banda muzicii și a vocii | — | da | 3 | Pe banda unei melodii cu început liniștit, primele secunde arată o undă subțire. |
| VID-055 | Pistele: ascunse, fără sunet, blocate | Oprește o pistă întreagă sau o blochează ca să nu o mute din greșeală | capătul fiecărei piste → 👁 / 🔊 / 🔒 | — | da | 3 | Cu muzica pe „fără sunet”, filmul exportat nu are muzică; vocea rămâne. |

## Etapa 7 — Efectele, culorile și trecerile
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-056 | Trecerea dintre cadre | Alege trecerea dintre poze: estompare, glisare, cortină, cerc și multe altele | bara din stânga → Tranziții → Treceri | — | da | 2 | Cu Estompare de 1 s, la schimbarea pozei cele două se amestecă o secundă. |
| VID-057 | Trecere aleasă pe fiecare cadru | Pune altă trecere sau o tăietură simplă doar la o poză | Proprietăți → Tranziție | — | da | 3 | Pui „tăietură” la cadrul 3: între 2 și 3 nu e amestec, celelalte treceri rămân. |
| VID-058 | Durata trecerii | Alege cât ține trecerea, de la 0,3 la 2 s | Tranziții → Durata trecerii | — | da | 2 | Cu durata 2 s, amestecul a două poze ține 2 s în redare și în film. |
| VID-059 | Mișcarea lentă a pozelor | Pozele se apropie încet, ca să nu pară nemișcate | Tranziții → Mișcare lentă | — | da | 2 | Cu bifa pusă, o poză de 5 s e la sfârșit vizibil mai apropiată decât la început. |
| VID-060 | Apariție din negru și stingere | Filmul sau un cadru pornește din negru și se stinge în negru | Tranziții → bifa de început și sfârșit; Proprietăți → Estompări | — | da | 2 | Primul cadru al filmului exportat e negru, iar după 1 s poza se vede plin. |
| VID-061 | Filtrele de culoare | Alege un aspect gata: alb-negru, cald, cinema, retro, iarnă | Proprietăți → Filtre | — | da | 2 | Filtrul Alb-negru pe un cadru: în film acel cadru e gri, celelalte rămân color. |
| VID-062 | Lumina și culorile | Reglează lumina, contrastul, saturația, expunerea și temperatura | Proprietăți → Ajustare culori | — | da | 2 | Lumină +30 pe un clip întunecat: clipul iese mai luminos și în filmul exportat. |
| VID-063 | Efectele cadrului | Estompare, vignetă, film vechi, casetă video, pixelare | Proprietăți → Efecte | — | da | 3 | Efectul Pixelare face cadrul din pătrățele mari; trecut la „Fără”, revine clar. |
| VID-064 | Efectele de mișcare | Cadrul tremură, se rotește lent sau pulsează, fără margini negre | Proprietăți → Efecte → Mișcare | — | da | 3 | „Rotire lentă” pe o poză de 4 s: poza se rotește puțin, iar colțurile nu arată negru. |

## Etapa 8 — Ce se pune peste film
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-065 | Logo pe tot filmul | Pune sigla sau semnătura într-un colț, pe tot filmul | Elemente grafice → Logo… | — | da | 2 | O siglă .png în colțul dreapta-jos, 50 % transparentă, apare în fiecare secundă a filmului exportat. |
| VID-066 | Imagine în imagine | Pune o poză sau un clip într-o fereastră mică peste film | Elemente grafice → Peste film → Imagine în imagine | — | da | 3 | Un clip în cerc, în colțul stânga-sus, de la 0:05 la 0:15: apare doar atunci, cu sunetul lui. |
| VID-067 | Ecran împărțit | Pune două clipuri unul lângă altul, pe jumătăți | Imagine în imagine → Locul: Ecran împărțit | — | da | 3 | Două ferestre pe jumătatea stângă și dreaptă acoperă tot cadrul, fără suprapunere. |
| VID-068 | Ecranul verde | Scoate fundalul verde al unui clip pus peste film | Imagine în imagine → Ecran verde | — | da | 3 | Un om filmat pe verde apare peste un peisaj, fără verde în jurul lui. |
| VID-069 | Forme peste film | Pune săgeți, cercuri, dreptunghiuri și linii, de la o secundă la alta | Elemente grafice → Peste film → Forme | — | da | 3 | O săgeată roșie de la 0:03 la 0:06 se vede doar în acest interval, în locul tras. |
| VID-070 | Rama filmului | Pune o ramă pe tot filmul (simplă, dublă, bandă de film) | Elemente grafice → Ramă | — | da | 3 | Cu rama dublă albă, fiecare cadru al filmului exportat are chenarul pe toate laturile. |
| VID-071 | Kitul de culori, fonturi și sigle | Își păstrează culorile, fonturile și siglele, aceleași în toate filmele | bara din stânga → Kit de brand | — | da | 3 | Pui o culoare în kit, deschizi alt proiect: culoarea e acolo și se pune pe text dintr-un clic. |

## Etapa 9 — Previzualizarea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-072 | Redă și pauză | Vede filmul înainte de export | sub previzualizare → Redă | Spațiu / K / L | da | 1 | Cu 5 poze și un clip, redarea merge fără sacadări, cu muzica la timp. |
| VID-073 | Bara de timp și salturile | Sare la orice secundă, la început, la sfârșit sau cadru cu cadru | bara de timp de sub previzualizare | ← → / Home / End / , . | da | 1 | Tragi bara la 0:20: previzualizarea arată cadrul de la 0:20; „.” înaintează exact un cadru. |
| VID-074 | Pe tot ecranul | Vede filmul mare, pe tot ecranul | sub previzualizare → ⛶ | F / Esc | da | 2 | F mărește previzualizarea pe tot ecranul; Spațiu redă; Esc revine. |
| VID-075 | Copia ușoară pentru clipuri mari | Clipurile 4K de pe telefon se redau lin, dintr-o copie mai mică | singur, la adăugare | — | da | 3 | Un clip 4K se redă fără sacadări, iar filmul exportat folosește clipul original. |
| VID-076 | Lista scurtăturilor | Vede tastele modulului | bara de sus → ⌨ | ? | da | 3 | Apeși ?: apare lista tastelor, cu Spațiu, S și Ctrl+Z în ea. |

## Etapa 10 — Salvarea proiectului
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-077 | Salvează proiectul | Salvează montajul ca fișier .svideo, ca să continue mai târziu | bara de sus → 💾 | Ctrl+S | da | 1 | Salvezi, închizi, redeschizi: aceeași ordine, durate, texte, muzică și treceri. |
| VID-078 | Deschide un proiect | Redeschide un montaj salvat | bara de sus → Deschide… | Ctrl+O | da | 1 | Deschizi un .svideo cu 10 cadre: banda arată cele 10 cadre și filmul are aceeași lungime. |
| VID-079 | Salvarea singură | După prima salvare, proiectul se salvează singur | singur | — | da | 2 | Schimbi un text și închizi fără să apeși Salvează: la redeschidere textul e cel nou. |
| VID-080 | Salvează ca | Face o copie a proiectului cu alt nume și lucrează în ea | bara de sus → Salvează ca… | Ctrl+Shift+S | da | 2 | După Salvează ca „Varianta 2” și o schimbare, fișierul vechi rămâne neschimbat. |
| VID-081 | Proiectele recente | Redeschide unul din ultimele proiecte, cu miniatura lui | ecranul gol → Proiecte recente | — | da | 2 | Lista arată ultimele proiecte cu miniatură; clic pe unul îl deschide. |
| VID-082 | Recuperarea după închidere bruscă | Nu pierde montajul dacă aplicația s-a închis neașteptat | la pornire → Recuperează | — | da | 2 | Oprești aplicația cu forța și o repornești: „Recuperează” aduce montajul de dinainte. |

## Etapa 11 — Exportul filmului
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-083 | Export film .mp4 la 1080p | Face filmul care merge pe orice telefon și site | bara de sus → Export | — | da | 1 | Un film de 1 min dă un .mp4 1920 × 1080, cu sunet, care se redă în alt player de la cap la coadă. |
| VID-084 | Alte calități: 480p, 720p, 4K | Alege un film mai mic sau mai clar | bara de sus → lista Calitatea | — | da | 2 | Același film la 720p iese 1280 × 720 și vizibil mai mic decât la 1080p. |
| VID-085 | Progresul și oprirea exportului | Vede cât a mers exportul și îl poate opri | bara de sus → Oprește exportul | — | da | 2 | În timpul exportului se vede progresul; Oprește lasă proiectul neatins și niciun fișier stricat. |
| VID-086 | Export .webm | Face filmul în formatul .webm, fără alt program | bara de sus → Export video… | — | da | 3 | Un film de 30 s dă un .webm de 30 s, cu sunet, care se redă corect. |
| VID-087 | Export .gif animat | Face un .gif fără sunet, pentru mesaje | lista Calitatea → GIF animat | — | da | 3 | Un film de 5 s dă un .gif care se repetă, cu mișcarea filmului. |
| VID-088 | Doar sunetul .mp3 | Scoate doar sunetul filmului (muzică, voce, clipuri) | lista Calitatea → Doar sunetul (MP3) | — | da | 3 | Un film de 1 min dă un .mp3 de 1 min cu muzica și vocea amestecate ca în film. |

## Etapa 12 — Înregistrarea și restul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| VID-089 | Înregistrarea ecranului | Filmează ecranul, cu vocea din microfon, pentru un tutorial | bara din stânga → Înregistrare → Înregistrează ecranul | — | da | 3 | Înregistrezi 20 s de ecran: clipul apare pe bandă, cu 20 s, cu vocea ta. |
| VID-090 | Camera, singură sau în colțul ecranului | Se filmează cu camera, pe bandă sau în cerc peste ecran | Înregistrare → Cameră; bifa ＋ cameră | — | da | 3 | Filmezi 10 s cu camera „în colț”: cercul apare peste film de la momentul de acum, 10 s. |
| VID-091 | Teleprompter | Textul lui urcă mare pe ecran cât se filmează, fără să intre în film | Înregistrare → Teleprompter | — | da | 3 | Textul urcă singur cât filmezi; clipul înregistrat nu arată textul. |
| VID-092 | Mai multe piste video libere | Pune clipuri unul peste altul pe piste separate, tăiate fiecare | — | — | parțial | 3 | Pui trei clipuri pe trei piste suprapuse și tai separat clipul din mijloc: celelalte nu se schimbă. |

## Ce nu se cere în OS
Funcțiile de mai jos depind de cloud, de servicii străine sau de AI. Toate sunt „nu” în suită azi și intră la „nu” în numărătoare (nu au treaptă).

| Cod | Funcția | De ce nu |
|---|---|---|
| VID-093 | Subtitrări scrise singure din vorbire, și traducerea lor | model de recunoaștere a vorbirii (AI); în OS doar dacă apare un model local |
| VID-094 | Voce citită de calculator din text | AI sau serviciu online |
| VID-095 | Montaj făcut singur de un asistent | AI generativ |
| VID-096 | Montajul prin textul vorbit și analiza vorbirii | AI de recunoaștere a vorbirii |
| VID-097 | Scoaterea fundalului și a zgomotului cu AI | modele AI; suita are ecranul verde (VID-068) |
| VID-098 | Biblioteci gata: clipuri, poze, muzică, sunete, șabloane, abțibilduri | servicii online străine |
| VID-099 | Trimiterea pe site-uri video, în cloud, link de partajare | conturi și servere străine |
| VID-100 | Aducere de pe telefon prin cod sau din cloud, lucru în echipă | servicii online străine |

## Ținta pentru aplicația din OS
- **Treapta 1 trecută** = toate probele cu treapta 1 trec. Lista codurilor: VID-001–002, VID-004, VID-009, VID-012–013, VID-017, VID-020, VID-024–025, VID-035, VID-045–046, VID-072–073, VID-077–078, VID-083.
- Scorul aplicației din OS se socotește la fel ca al suitei: (da + 0,5 × parțial) / total, separat pe treaptă.
- Ordinea care merită: întâi un film din poze (adăugare, ordine, durată, text, muzică, redare, salvare .svideo), apoi clipurile (citire .mp4, tăiere, împărțire), apoi exportul. Un film din poze cu muzică e cel mai cerut lucru („slideshow” de nuntă, botez, aniversare).
- Exportul (VID-083) e treapta 1, dar în suită depinde de un program extern: în OS trebuie un codificator video și audio propriu, din care să iasă .mp4 sau măcar .webm. Până atunci, „treapta 1 trecută” nu se poate atinge.
- Capcană: filmul exportat trebuie să fie identic cu previzualizarea (aceleași texte, treceri, culori, aceeași sincronizare a sunetului); cea mai sigură cale e un singur fel de a desena cadrul, folosit și la redare, și la export.
- Capcană: muzica și vocea se amestecă la export; verificați că muzica scade sub voce (VID-051) și se stinge la final, altfel filmul sună amator.
- Formatul `.svideo` trebuie descris în hub înainte ca aplicația din OS să-l citească: azi are 23 de câmpuri de sus, iar căile spre fișiere sunt căile calculatorului unde s-a făcut montajul.
