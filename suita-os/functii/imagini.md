# Funcțiile modulului Imagini (Cyber Office Studio), în ordinea folosirii

Scris de agentul `suita-os`, 23 dec 2026 (pasul 4 din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026), și inventarele lui interne. Doar descriere scrisă de noi; niciun rând de cod din suită.
Formatul fișierului: modulul n-are format propriu: lucrează direct pe poze (.jpg, .png, .webp, .gif, .bmp, .tiff…) și păstrează straturile în .psd; are doar formatul mic `suite-image-actions` (`.sactions`, acțiunile înregistrate), nedescris încă în hub (vezi `suita-os/INVENTAR.md`).

## Pe scurt
- 197 de funcții, în 14 etape, așezate cum le folosește un om: întâi ce face în prima oră, apoi în prima săptămână, apoi restul.
- În suită azi: da 164, parțial 15, nu 18 (scor (da + 0,5 × parțial) / total = 87,1 %).
- Treapta 1 (prima oră): 20 de funcții · Treapta 2 (prima săptămână): 68 · Treapta 3 (restul): 100 (plus 9 funcții la „Ce nu se cere în OS”, fără treaptă).
- Greul pentru OS: citirea și scrierea formatelor publice de poze (.jpg cu calitate, .png cu transparență, .webp, .heic, .psd cu straturi) fără biblioteci străine, plus orientarea pozei după datele aparatului.
- Pozele de telefon au 12–50 de milioane de pixeli: ajustările trebuie să se vadă pe loc pe o copie mică și să se aplice apoi pe poza mare, ca laptopul de 8 GB să nu se blocheze.
- Diacriticele românești trebuie să meargă în textul pus pe poză (ș, ț cu virgulă), în numele straturilor și în numele fișierelor salvate.
- Câteva funcții citesc text din poză (ascunderea datelor personale, PDF cu text căutabil, extragerea textului): în OS cer un motor propriu de recunoaștere a textului, cu limba română.

## Cum se citește
- **Cod**: stabil, nu se renumerotează niciodată (IMG-001 …). O funcție nouă primește următorul număr liber.
- **În suită**: da / parțial / nu — cum e azi în suită (după inventarele interne, verificat în cod unde era îndoială).
- **Treapta**: 1 = prima oră (fără ea omul se oprește), 2 = prima săptămână, 3 = restul.
- **Proba**: cum verifici în OS că funcția merge, într-o propoziție măsurabilă (ce faci, ce trebuie să vezi). Pentru Imagini nu există încă fișiere de probă în hub: probele folosesc o poză obișnuită de telefon (.jpg, 12 MP) și o poză .png cu fundal transparent, făcute de cine testează.

## Etapa 1 — Deschiderea pozei și privitul ei
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-001 | Deschide o poză | Alege o poză de pe calculator și o vede întreagă pe ecran | Acasă → Imagini; Fișier → Deschide poză | Ctrl+O | da | 1 | Deschizi o .jpg de 12 MP: apare întreagă, în cel mult 3 secunde, cu mărimea în pixeli în bara de jos. |
| IMG-002 | Formatele obișnuite la deschidere | Deschide poze .jpg, .png, .webp, .bmp, .gif și .tiff | Fișier → Deschide poză | Ctrl+O | da | 1 | Deschizi câte o poză din fiecare format: toate apar cu culorile corecte, iar transparența .png rămâne transparentă. |
| IMG-003 | Poza întoarsă după aparat | Poza făcută cu telefonul ținut vertical apare dreaptă, nu culcată | la deschidere, singur | — | da | 1 | Deschizi o .jpg pozată vertical cu telefonul: apare în picioare, fără să apeși nimic. |
| IMG-004 | Tragerea pozei în fereastră | Trage o poză din dosar peste fereastră și se deschide | fereastra Imagini | — | da | 2 | Tragi o .png din dosar peste fereastră: se deschide într-un tab nou dacă era deja o poză deschisă. |
| IMG-005 | Deschiderea unei capturi de ecran | Lipește din clipboard o captură de ecran și o editează | fereastra Imagini, fără poză deschisă | Ctrl+V | da | 2 | Faci o captură de ecran, apeși Ctrl+V în Imagini goală: captura se deschide ca poză nouă, nesalvată. |
| IMG-006 | Poze recente | Redeschide una din ultimele poze lucrate | Fișier → Recente ▾ | — | da | 2 | Deschizi trei poze, le închizi: lista Recente le arată pe toate trei, cea mai nouă prima. |
| IMG-007 | Mai multe poze în taburi | Ține deschise mai multe poze și trece de la una la alta | taburile de sus | — | da | 2 | Deschizi două poze: apar două taburi; închizi și redeschizi aplicația și ambele revin. |
| IMG-008 | Poză nouă, goală | Începe o poză goală cu o mărime gata aleasă (A4, ecran, siglă) | Fișier → Poză nouă… | Ctrl+N | da | 2 | Alegi „A4 300 dpi” cu fundal alb: apare o poză albă de 2480 × 3508 pixeli. |
| IMG-009 | Mărire și micșorare | Mărește sau micșorează vederea, în jurul mouse-ului | bara de jos; Vizualizare | Ctrl++ / Ctrl+− / Ctrl+rotița | da | 1 | Ții mouse-ul pe un ochi și dai Ctrl+rotița: ochiul rămâne sub mouse cât vederea crește până la 800 %. |
| IMG-010 | Potrivire în fereastră și mărime reală | Vede toată poza sau pixelii la 100 % | bara de jos | Ctrl+0 / Ctrl+1 | da | 1 | Ctrl+1 arată 100 % în bara de jos; Ctrl+0 face poza să încapă întreagă în fereastră. |
| IMG-011 | Mutarea vederii (mâna) | Trage de poza mărită ca să vadă altă parte | Spațiu ținut apăsat, tragere, rotița apăsată | Spațiu | da | 1 | La 400 %, ții Spațiu și tragi: poza se mută sub mouse, iar unealta aleasă nu pictează nimic. |
| IMG-012 | Navigator | Vede miniatura pozei și dreptunghiul zonei mărite | bara de jos → Navigator | — | da | 3 | La 400 %, tragi dreptunghiul din miniatură în colț: vederea mare arată același colț. |
| IMG-013 | Ecran complet | Vede doar poza, fără meniuri; ascunde panourile | Vizualizare; tasta | F / Tab | da | 2 | Apeși F de trei ori: obișnuit → ecran complet → doar poza pe negru → obișnuit; Esc iese oricând. |
| IMG-014 | Informații în bara de jos | Vede mărimea pozei, zoomul, locul și culoarea pixelului de sub mouse | bara de jos | — | da | 2 | Pui mouse-ul pe un pixel roșu curat: bara arată X / Y corecte și codul #ff0000. |
| IMG-015 | Datele pozei (aparat, dată, loc) | Vede aparatul, obiectivul, data, expunerea și locul pozei | Editare → Informații despre poză | — | da | 3 | Deschizi o poză de telefon cu loc: fereastra arată modelul aparatului, data pozei și coordonatele. |
| IMG-016 | Căutarea unei comenzi | Scrie numele unei comenzi și o pornește | Ajutor → Caută o comandă… | Alt+Q | da | 2 | Scrii „curbe” și apeși Enter: se deschide fereastra Curbe. |
| IMG-017 | Scurtăturile proprii | Vede lista tastelor și își pune tastele lui pe orice comandă | Ajutor → Scurtături de la tastatură… | Ctrl+Alt+Shift+K | da | 3 | Pui Ctrl+Alt+9 pe „Desaturare”, repornești: tasta face poza gri. |

## Etapa 2 — Anularea și istoricul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-018 | Anulează și refă | Întoarce greșeala și o refacere în mai mulți pași | bara rapidă ↶ ↷ | Ctrl+Z / Ctrl+Y | da | 1 | Faci 10 modificări pe o poză de 12 MP: 10 × Ctrl+Z aduc poza exact ca la deschidere, Ctrl+Y le refac. |
| IMG-019 | Panoul Istoric și instantaneele | Vede pașii făcuți cu nume, sare înapoi la oricare, păstrează instantanee | Fereastră → Istoric | — | da | 2 | Faci decupare, apoi luminozitate: lista arată doi pași cu nume; clic pe primul anulează luminozitatea. |
| IMG-020 | Atenuează ultima modificare | Pune un filtru prea tare doar pe jumătate | Editare → Atenuează… | — | da | 3 | După un filtru Alb-negru, Atenuează la 50 %: culorile sunt la jumătatea drumului spre gri. |
| IMG-021 | Înainte și după | Ține apăsat și vede poza de dinainte de ajustări | panoul Ajustări → Ține apăsat: înainte / după | — | da | 2 | Cu luminozitatea +50, ții butonul apăsat: se vede poza veche; îl lași și revine cea luminată. |

## Etapa 3 — Decuparea, rotirea și mărimea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-022 | Decupare cu raporturi | Păstrează doar o parte din poză, liber sau la 1:1, 4:5, 16:9, 3:2, A4 | bara din stânga → Decupează | C, Enter | da | 1 | Alegi 1:1 pe o poză 4000 × 3000 și apeși Enter: rămâne un pătrat de 3000 × 3000. |
| IMG-023 | Rotire cu 90° | Întoarce poza spre stânga sau spre dreapta | Imagine → Rotire 90° spre stânga / dreapta | — | da | 1 | O poză 4000 × 3000 rotită spre dreapta are 3000 × 4000, iar sus e fosta latură stângă. |
| IMG-024 | Oglindire | Întoarce poza stânga-dreapta sau sus-jos | Imagine → Oglindire orizontală / verticală | — | da | 1 | Un text din poză oglindit orizontal se citește invers; a doua oglindire îl aduce înapoi exact. |
| IMG-025 | Îndreptare | Îndreaptă orizontul strâmb cu un unghi mic, cu grilă sau după o linie trasă cu rigla | bara din stânga → Îndreaptă; Riglă → Îndreaptă după riglă | — | da | 2 | Îndrepți cu −3,5°: orizontul înclinat devine paralel cu grila, iar colțurile goale sunt tăiate. |
| IMG-026 | Mărimea pozei | Micșorează poza în pixeli sau procente, cu proporțiile păstrate | Imagine → Mărime… | Alt+Ctrl+I | da | 1 | Scrii lățimea 1600 la o poză 4000 × 3000: iese 1600 × 1200, fără margini strâmbe. |
| IMG-027 | Mărimea pânzei | Adaugă margini în jurul pozei sau taie din ea, fără s-o micșoreze | Imagine → Mărimea pânzei… | Alt+Ctrl+C | da | 2 | Adaugi 100 px albi cu ancora în mijloc: poza crește cu 200 px pe fiecare latură, pozele vechi rămân la mijloc. |
| IMG-028 | Pregătește pentru… | Alege „poză de act 3 × 4” sau „anunț online” și poza ia mărimea potrivită | Imagine → Pregătește pentru… | — | da | 2 | Alegi „Poză 3 × 4 cm”: iese o .jpg de 354 × 472 pixeli, decupată din mijloc. |
| IMG-029 | Decupare în perspectivă | Pune 4 colțuri pe o foaie pozată strâmb și o scoate dreaptă | Decupează ◢ → Decupare în perspectivă… | — | da | 3 | Pozezi o foaie A4 din lateral, pui colțurile pe ea: iese un dreptunghi drept, cu rândurile orizontale. |
| IMG-030 | Mărime și margini după conținut | Lărgește poza cu margini care continuă fundalul sau o îngustează fără să turtească oamenii | Mărimea pânzei → după conținut; Mărime… → După conținut | — | da | 3 | Lărgești o poză cu cer cu 200 px: marginile noi sunt albastre ca cerul, fără bandă albă. |
| IMG-031 | Pozele scanate decupate și îndreptate | Scanează mai multe poze pe o foaie și le primește separat, drepte | Imagine → Pozele scanate | — | da | 3 | O scanare cu trei poze puse strâmb dă trei taburi, fiecare cu o poză dreaptă, fără alb în jur. |

## Etapa 4 — Ajustările de lumină și culoare
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-032 | Îmbunătățire automată | Un clic și poza ștearsă capătă lumină, contrast și culori fără tentă | Ajustări → Ajustări → Automat; Culoare automată | — | da | 1 | Pe o poză ștearsă, Automat întinde tonurile: cel mai închis 1 % e aproape negru, cel mai deschis aproape alb. |
| IMG-033 | Luminozitate și contrast | Luminează sau întunecă poza și îi dă contrast | Ajustări → Ajustări (glisoare) | — | da | 1 | Luminozitatea +40 face mai deschisă o poză întunecată; previzualizarea se schimbă cât tragi, sub o jumătate de secundă. |
| IMG-034 | Saturație și vibranță | Face culorile mai vii sau mai șterse, fără să înroșească pielea | Ajustări → Ajustări (glisoare) | — | da | 1 | Saturația −100 lasă poza în tonuri de gri; Vibranța +50 schimbă mai puțin o față decât un cer șters. |
| IMG-035 | Temperatura | Face poza mai caldă sau mai rece | Ajustări → Ajustări (glisor Temperatură) | — | da | 2 | Temperatura spre cald pe o poză albă cu tentă albastră o aduce spre alb neutru. |
| IMG-036 | Expunerea | Corectează o poză prea întunecată sau arsă, în trepte foto | Ajustări → Ajustări (glisor Expunere) | — | da | 2 | Expunerea +1 face tonurile de mijloc aproximativ de două ori mai luminoase. |
| IMG-037 | Umbre și lumini | Scoate detaliile din umbră și recuperează cerul ars | Ajustări → Ajustări (glisoare Umbre, Lumini) | — | da | 2 | Umbrele +50 pe o poză în contralumină arată fața, iar cerul nu se schimbă vizibil. |
| IMG-038 | Claritatea | Face poza mai clară sau mai moale | Ajustări → Ajustări (glisor Claritate) | — | da | 2 | Claritatea +50 pe un text pozat neclar face marginile literelor mai tari. |
| IMG-039 | Stiluri gata și presetări proprii | Alege un aspect gata (viu, cald, alb-negru, document) sau își salvează glisoarele sub un nume | Ajustări → Repede → Stiluri; Salvează presetarea | — | da | 2 | Alegi „Document” pe o foaie pozată: hârtia devine aproape albă, literele negre. |
| IMG-040 | Niveluri | Alege punctul negru, albul și tonurile de mijloc pe histogramă | Ajustări → Niveluri… | Ctrl+L | da | 2 | Muți negrul de intrare la 30: pixelii cu luminozitatea sub 30 devin negri. |
| IMG-041 | Curbe | Trage curba tonurilor, pe toate canalele sau pe unul | Ajustări → Curbe… | Ctrl+M | da | 2 | Faci o curbă în S: umbrele se închid, luminile se deschid, iar negrul și albul rămân pe loc. |
| IMG-042 | Nuanță și saturație | Schimbă toate culorile deodată sau colorează poza într-o singură nuanță | Ajustări → Nuanță/Saturație… | Ctrl+U | da | 2 | Nuanța +120 face roșul verde; „Colorare” face toată poza într-o singură nuanță. |
| IMG-043 | Alb-negru și desaturare | Face poza alb-negru, simplu sau cu mixer pe culori | Ajustări → Desaturare; Ajustări → Alb-negru | Ctrl+Shift+U | da | 2 | Desaturarea lasă R = G = B la fiecare pixel; mixerul cu roșu +100 face roșul mai deschis. |
| IMG-044 | Balans de culoare | Mută culoarea separat în umbre, tonuri medii și lumini | Ajustări → Balans de culoare… | Ctrl+B | da | 3 | Albastru +50 doar în umbre: umbrele devin albăstrui, luminile rămân la fel. |
| IMG-045 | Schimbarea unei singure culori | Schimbă doar verdele copacilor, albastrul cerului sau o culoare aleasă cu pipeta | Ajustări → Amestec HSL; Culoare selectivă; Înlocuiește culoarea | — | da | 3 | Saturația albastrului −100: cerul devine gri, iarba rămâne verde. |
| IMG-046 | Ajustările speciale | Negativ, filtru foto, mixer de canale, hartă de gradient, posterizare, prag, egalizare, tabele .cube | Ajustări → (fiecare în listă); Inversare | Ctrl+I | da | 3 | Pragul la 128 lasă doar pixeli negri și albi; Inversarea făcută de două ori aduce poza exact înapoi. |
| IMG-047 | Culoarea potrivită după altă poză | Dă unei poze culorile și lumina altei poze | Ajustări → Potrivește culoarea → Din altă poză… | — | da | 3 | Potrivești o poză rece după un apus: media culorilor iese aproape de media apusului. |
| IMG-048 | Profilul de culoare | Aduce corect pe ecran o poză făcută cu un profil de culoare larg | Imagine → Mărime… → Profilul de culoare… | — | parțial | 3 | O poză cu profil larg încorporat arată la fel de vie ca în programul aparatului, după conversia în sRGB. |
| IMG-049 | Modul culorilor | Face poza în tonuri de gri, cu paletă mică, alb-negru pe 1 bit sau bicoloră | Imagine → Mărime… → Modul culorilor… | — | parțial | 3 | Alegi paleta cu 16 culori: poza salvată ca .png are cel mult 16 culori distincte. |
| IMG-050 | 16 și 32 de biți pe canal | Lucrează cu mai multe nuanțe pe canal, fără trepte în degradeuri | — | — | nu | 3 | Deschizi o .tiff pe 16 biți, faci Curbe tari și salvezi pe 16 biți: cerul nu arată trepte. |
| IMG-051 | Ajustările ca strat separat | Pune o ajustare pe un strat, ca s-o schimbe sau s-o scoată mai târziu | Ajustări → Ca strat | — | da | 3 | Pui Curbe ca strat, salvezi .psd, redeschizi: stratul de ajustare se schimbă încă din panou. |

## Etapa 5 — Salvarea, exportul și tipărirea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-052 | Salvează | Salvează poza peste fișierul deschis, cu o copie a celui vechi păstrată | Fișier → Salvează; bara rapidă 💾 | Ctrl+S | da | 1 | Modifici o .jpg și apeși Ctrl+S: fișierul e schimbat, iar o copie a celui vechi se poate recupera. |
| IMG-053 | Salvează ca .jpg, cu calitate | Alege numele, formatul .jpg și calitatea (30–100) | Fișier → Salvează ca… | Ctrl+Shift+S | da | 1 | Aceeași poză la calitate 60 iese de cel puțin două ori mai mică decât la 95 și se redeschide corect. |
| IMG-054 | Salvează ca .png, cu transparență | Păstrează fundalul transparent al unei sigle | Fișier → Salvează ca… → PNG | Ctrl+Shift+S | da | 1 | Salvezi o siglă pe fundal transparent ca .png, o pui în Docs: se vede pagina albă prin fundal. |
| IMG-055 | Salvează ca .webp | Salvează mai mic pentru internet, cu calitate | Fișier → Salvează ca… → WEBP | Ctrl+Shift+S | da | 2 | La aceeași calitate, .webp iese mai mic decât .jpg și se redeschide cu aceleași culori. |
| IMG-056 | Întrebare la închiderea cu modificări | Nu pierde munca: e întrebat dacă salvează înainte de închidere | la închiderea tabului sau deschiderea altei poze | — | da | 1 | Modifici o poză și închizi tabul: apare întrebarea; „Anulează” lasă poza deschisă, cu modificările. |
| IMG-057 | Mărimea fișierului estimată | Vede cât va avea fișierul și compară alăturat trei calități | Salvează ca… (sub calitate); Compară 4 variante | — | da | 2 | Muți calitatea de la 90 la 50: estimarea scade, iar fișierul salvat are mărimea estimată ± 10 %. |
| IMG-058 | Datele autorului la salvare | Pune autorul și drepturile, scoate locul și datele aparatului | Informații despre poză; Salvează ca… → Metadate | — | da | 3 | Salvezi cu „fără metadate”: fișierul redeschis nu mai arată nici aparatul, nici locul. |
| IMG-059 | Salvează ca .gif, .tiff, .bmp, .tga, .ico | Salvează în formatele mai rare, inclusiv pictograme | Fișier → Salvează ca… | Ctrl+Shift+S | da | 3 | Salvezi .ico dintr-o siglă pătrată: fișierul are mărimile 16 … 256 px, fiecare cu transparență. |
| IMG-060 | Salvează ca .heic | Salvează poza în formatul telefoanelor, mai mic | — | — | nu | 3 | Salvezi .heic și îl redeschizi: poza are aceeași mărime și culori, iar fișierul e mai mic decât .jpg. |
| IMG-061 | Salvează ca PDF | Face din poză un PDF cât poza sau pe foaie A4 | Fișier → Salvează ca… → PDF | Ctrl+Shift+S | da | 2 | Salvezi pe A4: PDF-ul are o pagină A4 cu poza la mijloc, cu margini. |
| IMG-062 | PDF cu text căutabil din poza unui document | Pozează o foaie și primește un PDF în care se poate căuta textul | Salvează ca… → PDF → Căutabil / Editabil | — | da | 3 | O foaie pozată cu telefonul dă un PDF drept, alb, în care căutarea găsește un cuvânt românesc cu diacritice. |
| IMG-063 | Copiază poza | Copiază poza ca s-o lipească într-un mesaj sau document | Editare → Copiază | Ctrl+C | da | 2 | Ctrl+C în Imagini, Ctrl+V într-un document din Docs: poza apare cu adnotările ei. |
| IMG-064 | Tipărește | Tipărește poza cât încape pe foaie | Fișier → Tipărește | Ctrl+P | da | 2 | O poză lată se tipărește pe foaie culcată, întreagă, cu straturile și textele puse pe ea. |
| IMG-065 | Felii | Taie poza în bucăți și salvează fiecare bucată ca fișier | Fișier → Felii… | — | da | 3 | O grilă 2 × 3 salvează 6 fișiere, cu rândul și coloana în nume, care puse la loc refac poza. |

## Etapa 6 — Selecțiile
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-066 | Selecție dreptunghi și elipsă | Alege o zonă dreptunghiulară sau rotundă; ajustările lucrează doar acolo | bara din stânga → Marcaj | M | da | 2 | Selectezi un dreptunghi și pui Saturație −100: doar dreptunghiul devine gri, cu margini drepte. |
| IMG-067 | Lasou liber, poligonal și magnetic | Înconjoară zona cu mâna, din colț în colț sau lipit singur de margine | bara din stânga → Lasou | L / Shift+L | da | 2 | Desenezi un lasou în jurul unui măr și îl umpli cu alb: albul nu iese din contur. |
| IMG-068 | Baghetă | Un clic alege culoarea apropiată de lângă (cerul, un perete) | Selecție rapidă ◢ → Baghetă | W / Shift+W | da | 2 | Clic pe cerul senin: tot cerul e selectat, copacii nu; Shift+clic adaugă, Alt+clic scoate. |
| IMG-069 | Selecție rapidă cu pensula | Pictează peste obiect și selecția se oprește la marginile lui | bara din stânga → Selecție rapidă | W | da | 3 | Pictezi peste o minge pe iarbă: selecția acoperă mingea și se oprește la marginea ei. |
| IMG-070 | Tot, nimic, înapoi, invers | Selectează tot, deselectează, readuce ultima selecție, inversează | Selectare → Alege | Ctrl+A / Ctrl+D / Ctrl+Shift+D / Ctrl+Shift+I | da | 2 | Selectezi un cerc, Ctrl+D, apoi Ctrl+Shift+D: cercul revine; Ctrl+Shift+I alege tot în afară de el. |
| IMG-071 | Adaugă la selecție și scoate din ea | Lipește sau scoate zone cu Shift și Alt | toate uneltele de selecție | Shift / Alt | da | 2 | Două dreptunghiuri cu Shift dau o selecție unită; un al treilea cu Alt taie o gaură în ea. |
| IMG-072 | Modificarea selecției | Margine moale, extinde, restrânge, bandă, netezește, extinde după culoare | Selectare → Modifică; bara Selecție | — | da | 3 | Extinzi cu 10 px un pătrat de 100 px: devine 120 × 120 px. |
| IMG-073 | Gamă de culori | Selectează după o culoare, lumini, umbre sau tonuri de piele | Selectare → Păstrează → Gamă de culori… | — | da | 3 | Alegi „Tonuri de piele”: fețele sunt selectate, cerul și hainele albastre nu. |
| IMG-074 | Zonă de focalizare | Selectează singur partea clară, fără fundalul încețoșat | Selectare → Păstrează → Zonă de focalizare… | — | da | 3 | Pe un portret cu fundal neclar, selecția acoperă persoana și lasă fundalul afară. |
| IMG-075 | Selectează și maschează | Rafinează marginea selecției (păr, blană) cu previzualizare | Selectare → Modifică → Selectează și maschează… | — | da | 3 | Pictezi Rafinează marginea peste păr: firele ies pe stratul nou, fundalul de între ele dispare. |
| IMG-076 | Mască rapidă | Pictează selecția cu pensula, cu roșu peste ce nu e ales | Selectare → Mască rapidă | Q | da | 3 | Q, pictezi un cerc, Q din nou: cercul pictat a devenit selecție cu furnici. |
| IMG-077 | Salvează și încarcă selecția | Păstrează o selecție grea ca s-o folosească din nou | Selectare → Păstrează → Salvează selecția | — | da | 3 | Salvezi selecția, deselectezi, o încarci: aceeași zonă; după salvare .psd ea rămâne în fișier. |
| IMG-078 | Folosirea selecției | Decupează la selecție, o umple cu culoare, o face transparentă, îi trage contur | Selectare → Folosește | Shift+Backspace / Delete | da | 2 | Selectezi o zonă și „Fă transparent”: zona salvată ca .png e transparentă. |
| IMG-079 | Taie, copiază și lipește bucăți | Copiază o bucată și o lipește ca strat, în același loc sau în altă selecție | Editare → Lipește (meniu) | Ctrl+X / Ctrl+C / Ctrl+V / Ctrl+Shift+V | da | 2 | Copiezi un pătrat și dai Ctrl+Shift+V: stratul nou stă exact peste locul de unde ai copiat. |

## Etapa 7 — Straturile și măștile
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-080 | Panoul Straturi | Vede straturile cu miniaturi și alege pe care lucrează | Fereastră → Straturi | — | da | 2 | Cu trei straturi, clic pe cel din mijloc: pensula pictează doar pe el. |
| IMG-081 | Strat nou și ștergerea lui | Pune un strat transparent deasupra sau șterge unul | Strat → Nou / Șterge | Ctrl+Shift+N | da | 2 | Strat nou, pictezi, îl ștergi: poza arată ca înainte; Ctrl+Z aduce stratul înapoi. |
| IMG-082 | Copia stratului | Copiază stratul sau doar ce e în selecție, pe strat nou | Strat → Copie | Ctrl+J | da | 2 | Cu o selecție, Ctrl+J face un strat doar cu bucata aleasă, în același loc. |
| IMG-083 | Ochi, opacitate, redenumire | Ascunde un strat, îl face pe jumătate transparent, îi dă nume | panoul Straturi | — | da | 2 | Opacitatea 50 % pe un strat alb peste unul negru dă gri; numele cu diacritice rămâne după salvare .psd. |
| IMG-084 | Ordinea straturilor | Mută stratul mai sus sau mai jos | Strat → Ordine → Sus / Jos | Ctrl+] / Ctrl+[ | da | 2 | Muți textul sub fotografie: textul nu se mai vede; îl muți înapoi și reapare. |
| IMG-085 | Poză din fișier pe strat nou | Pune o siglă sau altă poză peste poza deschisă | Strat → Din fișier… | — | da | 2 | Pui o .png cu siglă: apare ca strat nou la mijloc, cu transparența păstrată. |
| IMG-086 | Mutarea stratului | Trage stratul în alt loc, cu lipire de margini și mijloc | bara din stânga → Mutare | V, săgețile | da | 2 | Tragi sigla spre mijloc: se lipește de centru; săgeata o mută cu exact 1 pixel, Shift+săgeata cu 10. |
| IMG-087 | Transformare liberă | Mărește, micșorează sau rotește stratul ales | Editare → Transformare liberă | Ctrl+T, Enter | da | 2 | Micșorezi sigla la 50 % cu proporții: lățimea și înălțimea scad amândouă la jumătate. |
| IMG-088 | Unește și aplatizează | Unește stratul cu cel de jos sau face din toate unul | Strat → Unire | Ctrl+E / Ctrl+Shift+E | da | 2 | Aplatizezi trei straturi: rămâne unul singur, iar poza arată exact ca înainte. |
| IMG-089 | Moduri de amestec | Alege cum se amestecă stratul cu cele de dedesubt (27 de moduri) | panoul Straturi → Mod de amestec | — | da | 3 | „Înmulțire” cu un strat alb nu schimbă nimic, iar „Ecran” cu un strat negru nu schimbă nimic. |
| IMG-090 | Grupuri de straturi | Strânge straturile în dosare, cu ochi și opacitate pe tot grupul | Strat → Ordine → Grup | Ctrl+G | da | 3 | Ascunzi grupul: toate straturile din el dispar; salvat .psd și redeschis, grupul e tot acolo. |
| IMG-091 | Straturi legate, aliniere și distribuire | Leagă straturi, le aliniază și le pune la distanțe egale | panoul Straturi → lanț; Aliniază; Distribuie | — | da | 3 | Trei straturi legate, distribuite pe orizontală: au spații egale între ele, cu o toleranță de 1 pixel. |
| IMG-092 | Măști de strat | Ascunde părți din strat pictând cu negru, fără să le șteargă | Strat → Adaugă mască / Mască din selecție | — | da | 3 | Pictezi negru pe mască: locul devine transparent; pictezi alb peste: revine exact cum era. |
| IMG-093 | Mască de decupare | Arată stratul doar în forma stratului de dedesubt (poză în text) | panoul Straturi → Decupează pe stratul de dedesubt | Ctrl+Alt+G | da | 3 | O poză decupată pe un text se vede doar în litere. |
| IMG-094 | Straturi de umplere | Strat de culoare, degrade sau model, schimbat oricând | Strat → Strat nou → Culoare / Gradient / Model | — | da | 3 | Pui un strat Culoare roșu și îl schimbi în albastru din panou: poza se schimbă fără pas nou de pictură. |
| IMG-095 | Stiluri de strat | Umbră, contur, strălucire, relief, satin, culoare / degrade / model peste | panoul Straturi → fx Stil de strat | — | da | 3 | Pui umbră pe un text: umbra îl urmează când îl muți și se schimbă din fereastra stilului. |
| IMG-096 | Straturi legate de un fișier | Sigla de pe strat se aduce singură la zi când fișierul ei se schimbă | Strat → Din fișier legat… | — | parțial | 3 | Schimbi culoarea siglei în fișier și revii în fereastră: stratul arată sigla nouă, în același loc. |
| IMG-097 | Obiecte inteligente | Mărește și micșorează de multe ori fără să piardă claritate; filtre care se pot schimba | — | — | nu | 3 | Micșorezi un strat la 10 % și îl mărești înapoi: e la fel de clar ca la început. |
| IMG-098 | Straturile ca fișiere | Salvează fiecare strat ca .png separat | Strat → Unire → Straturile ca fișiere… | — | da | 3 | O poză cu 4 straturi dă 4 fișiere .png numerotate, fiecare cu transparența lui. |
| IMG-099 | O poză pentru fiecare rând dintr-un tabel | Face ecusoane sau diplome dintr-un .csv cu nume | Strat → Unire → Din tabel (.csv)… | — | da | 3 | Un .csv cu 3 rânduri și un strat de text „Nume” dă 3 .png, fiecare cu alt nume scris pe el. |
| IMG-100 | Canalele de culoare | Vede și modifică doar roșul, verdele sau albastrul | Fereastră → Canale | — | da | 3 | Alegi doar canalul roșu și umpli cu negru: poza rămâne cu verde și albastru, fără roșu. |
| IMG-101 | Aplică imaginea și calcule | Amestecă un strat sau un canal peste altul, sau face din ele o selecție | Imagine → Mărime… → Aplică imaginea… / Calcule… | — | da | 3 | Aplici canalul albastru în modul Înmulțire: rezultatul e mai închis acolo unde albastrul e închis. |
| IMG-102 | Planșe | Mai multe pânze (de exemplu ecrane diferite) în aceeași poză | — | — | nu | 3 | Faci două planșe de mărimi diferite în același fișier și le salvezi ca două fișiere separate. |

## Etapa 8 — Pensula, radiera, umplerea și culorile
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-103 | Pensula | Pictează liber pe poză; cu o selecție, doar în ea | bara din stânga → Pensulă | B | da | 2 | Pictezi o linie pe o poză de 12 MP: urma ține pasul cu mouse-ul, iar un Ctrl+Z o scoate întreagă. |
| IMG-104 | Mărimea și opacitatea pensulei | Mărește pensula cu parantezele și alege opacitatea din cifre | bara Pensulă | [ / ], 1 … 0 | da | 2 | Apeși ] de trei ori: cercul pensulei crește; tasta 5 pune opacitatea la 50 %. |
| IMG-105 | Culorile și mostrele | Alege orice culoare principală și de fundal, le inversează, își păstrează mostre | barele Pensulă, Selecție, Adnotează; Fereastră → Culoare | X / D | da | 2 | Apeși D: culorile sunt negru și alb; apeși X: își schimbă locul. |
| IMG-106 | Pipeta | Ia culoarea dintr-un loc al pozei | bara din stânga → Pipetă; Alt+clic cu pensula | I | da | 2 | Clic cu pipeta pe un pixel #3366cc: culoarea principală devine exact #3366cc. |
| IMG-107 | Radiera | Șterge pixelii până la transparent | bara din stânga → Radieră | E | da | 2 | Ștergi pe un strat peste altul: se vede stratul de dedesubt; salvat .png, locul e transparent. |
| IMG-108 | Radiera de fundal | Șterge doar culorile apropiate de cea de sub centrul pensulei | Radieră ◢ → Radieră de fundal | E / Shift+E | da | 3 | Treci peste marginea unui păr pe cer albastru: albastrul dispare, părul rămâne. |
| IMG-109 | Găleata de vopsea | Umple zona vecină de aceeași culoare | Degrade ◢ → Găleată de vopsea | G / Shift+G | da | 2 | Clic într-un cerc alb conturat cu negru: doar interiorul cercului se umple. |
| IMG-110 | Degradeul | Trage o trecere de culoare liniară sau radială | bara din stânga → Degrade | G | da | 3 | Tragi un degrade de la roșu la transparent: capătul de pornire e roșu plin, cel de sosire neatins. |
| IMG-111 | Pensule gata și vârful pensulei | Aerograf, caligrafie, spray, textură, creion; duritate, spațiere, apăsarea tabletei | bara Pensulă → Pensule gata; Pensulă ◢ → Creion | — | da | 3 | Alegi Spray: urma e din puncte împrăștiate; Duritatea 0 face marginea moale. |
| IMG-112 | Pensule și modele proprii | Face o pensulă sau un model din bucata selectată | bara Selecție → Definește pensulă / Definește model | — | da | 3 | Selectezi o stea, o faci pensulă, repornești: steaua e în Pensule gata și pictează stele. |
| IMG-113 | Înlocuirea culorii și pensula de amestec | Recolorează unde trece sau amestecă vopseaua cu culorile pozei | Pensulă ◢ → Înlocuire culoare / Pensulă de amestec | B / Shift+B | da | 3 | Treci cu albastru peste un tricou roșu: tricoul devine albastru, cutele lui se văd. |
| IMG-114 | Pensula istoric | Pictează înapoi poza de dinainte, doar unde trece | bara din stânga → Pensulă istoric | Y | da | 3 | Faci poza gri, apoi treci cu pensula istoric peste o floare: doar floarea revine colorată. |
| IMG-115 | Estompare, clarificare și deget cu pensula | Înmoaie, clarifică sau întinde culoarea doar unde trece | bara din stânga → Estompare | — | da | 3 | Treci cu Estompare peste un fundal: el devine moale, iar fața de lângă rămâne clară. |
| IMG-116 | Luminare, întunecare, burete | Deschide, închide sau saturează doar unde trece | bara din stânga → Luminare | O | da | 3 | Treci cu Luminare peste ochii din umbră: ei devin mai luminoși, restul feței nu. |

## Etapa 9 — Retușarea, fundalul și deformările
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-117 | Retușarea petelor | Trage peste pete, fire, coșuri și ele dispar | bara din stânga → Retușează | J | da | 2 | Treci peste un punct negru pe o față: locul ia culoarea pielii din jur, fără pată vizibilă la 100 %. |
| IMG-118 | Ochi roșii | Clic pe ochiul roșu și pupila devine închisă | Retușează ◢ → Ochi roșii | J / Shift+J | da | 2 | Clic pe un ochi roșu: pupila devine închisă la culoare, pielea din jur rămâne neschimbată. |
| IMG-119 | Ștergerea unui obiect din selecție | Selectează obiectul nedorit și locul se umple din jur | Selectare → După conținut | Shift+F5 | da | 2 | Selectezi un om mic pe o plajă goală: după umplere, locul arată nisip, fără contur vizibil. |
| IMG-120 | Ștampila de clonare | Copiază dintr-un loc ales cu Alt+clic, cu sau fără potrivirea luminii | bara din stânga → Ștampilă de clonare | S | da | 3 | Alt+clic pe iarbă, pictezi peste o piatră: piatra e acoperită de iarbă copiată. |
| IMG-121 | Peticul | Trage zona aleasă peste o parte bună și ia textura de acolo | bara Selecție → Petic | — | da | 3 | Tragi o zgârietură peste perete curat: zgârietura dispare, marginea peticului nu se vede. |
| IMG-122 | Mută după conținut | Mută un obiect în alt loc, iar locul gol se umple singur | bara Selecție → Mută după conținut | — | da | 3 | Muți o barcă mai la stânga pe apă: barca apare în locul nou, cel vechi arată apă. |
| IMG-123 | Fundal transparent, alb sau colorat | Clic pe fundalul unei poze de produs și îl schimbă | bara din stânga → Fundal | — | da | 2 | Clic pe fundalul alb al unei căni: salvat .png, fundalul e transparent, cana întreagă. |
| IMG-124 | Ascunderea datelor personale | Găsește singur coduri numerice personale, conturi bancare, telefoane, e-mailuri și le pixelează | bara din stânga → Ascunde date | — | da | 3 | O poză de buletin inventat dă lista cu codul numeric și telefonul, iar bifate se pixelează. |
| IMG-125 | Transformare cu colțuri și grilă | Trage cele 4 colțuri (perspectivă, înclinare) sau îndoaie stratul pe grilă | bara din stânga → Transformă | — | da | 3 | Pui o poză pe ecranul unui laptop pozat strâmb: colțurile ei ajung pe colțurile ecranului. |
| IMG-126 | Lichefiere | Împinge, umflă, strânge sau răsucește pixelii cu pensula | bara Pensulă → Lichefiere | — | da | 3 | Împingi marginea unui zâmbet în sus: colțul gurii urcă, fără rupturi în piele. |
| IMG-127 | Deformare cu pioneze | Pune pioneze și îndoaie o parte, celelalte țin pe loc | Editare → Transformare → Deformare cu pioneze… | — | parțial | 3 | Pui 3 pioneze pe un braț și tragi de cea de la mână: brațul se îndoaie, umărul stă pe loc. |
| IMG-128 | Deformare în perspectivă | Pune un plan pe o clădire și o îndreaptă după el | Editare → Transformare → Deformare în perspectivă… | — | parțial | 3 | O clădire pozată de jos, cu „Verticale”: marginile ei ies paralele cu marginile pozei. |
| IMG-129 | Lichefiere care recunoaște fața | Schimbă ochii, nasul, zâmbetul din glisoare | — | — | nu | 3 | Pe un portret, glisorul „zâmbet” ridică ambele colțuri ale gurii fără să miște ochii. |
| IMG-130 | Punct de fugă | Clonează și lipește urmând perspectiva unui perete sau a unei podele | — | — | nu | 3 | Clonezi o placă de gresie mai departe pe podea: placa nouă e mai mică, după perspectivă. |

## Etapa 10 — Textul, formele și adnotarea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-131 | Text pe poză | Clic pe poză, scrie, alege fontul, mărimea și culoarea | Text → Text orizontal; bara din stânga → Text | T | da | 1 | Scrii „Țară și școală” cu mărimea 80 px: diacriticele apar corect pe ecran și în .jpg salvată. |
| IMG-132 | Aldin, cursiv, contur, umbră, bandă | Face textul vizibil pe orice fundal | bara Text | — | da | 2 | Text alb cu contur negru pe o poză albă: literele se citesc datorită conturului. |
| IMG-133 | Rescrierea textului | Dublu clic pe un text pus și îl schimbă | dublu clic pe text | — | da | 2 | Dublu clic pe „Reducere 10%”, scrii 20 %, Enter: textul se schimbă în același loc și același stil. |
| IMG-134 | Casetă de paragraf | Rândurile se rup singure, cu aliniere, spațieri și silabe despărțite românește | Text: tragere în loc de clic | T | da | 3 | Un text lung într-o casetă de 400 px se rupe între cuvinte și nu iese din casetă. |
| IMG-135 | Text vertical | Scrie literele una sub alta | Text → Text vertical | T / Shift+T | da | 3 | Scrii „SALE”: patru litere una sub alta, citite de sus în jos. |
| IMG-136 | Selecție în forma textului | Face din litere o selecție, ca să pună o poză în ele | bara Text → Selecție din text | — | da | 3 | Selecția din textul „MARE” umplută cu roșu dă exact literele roșii. |
| IMG-137 | Săgeată și linie | Arată ceva pe o captură de ecran | bara din stânga → Adnotează → Săgeată / Linie | — | da | 1 | Tragi o săgeată spre un buton: vârful e la capătul tras; cu Shift linia stă la 0°, 45° sau 90°. |
| IMG-138 | Forme | Dreptunghi, cerc, triunghi, poligon, stea, inimă, bulă de dialog; contur sau plin | bara din stânga → Forme; Adnotează | U | da | 2 | Un dreptunghi „Plin + contur” are interiorul în a doua culoare și marginea în prima. |
| IMG-139 | Evidențiere | Trece peste text ca un marker, textul rămâne citibil | Adnotează → Evidențiere | — | da | 2 | Evidențiezi un rând negru cu galben: literele rămân negre, fundalul lor devine galben. |
| IMG-140 | Pixelare pe zonă | Ascunde un număr de mașină sau o față cu pătrățele | Adnotează → Pixelare | — | da | 2 | Pixelezi un număr de mașină: la 100 % nu se mai citește nicio literă. |
| IMG-141 | Pași numerotați și numărătoare | Pune 1, 2, 3 la clic și numără obiectele pe culori | Adnotează → Pași | — | da | 3 | Cinci clicuri pun numerele 1–5, iar bara arată Total 5; „Copiază numărătoarea” dă un tabel. |
| IMG-142 | Poză sau siglă peste poză | Pune o poză mică peste cea deschisă, cu mutare și mărime | Adnotează → Poză / logo… | — | da | 2 | Pui sigla și o tragi în colț: după salvare .jpg sigla e în colțul ales. |
| IMG-143 | Stiloul și traseele | Desenează puncte și curbe, liber sau prin puncte; face selecție, contur, forme proprii | bara din stânga → Stilou; Fereastră → Trasee | P, Ctrl+Enter | da | 3 | Un traseu închis în jurul unei căni, Ctrl+Enter: selecția urmează curbele cănii. |
| IMG-144 | Măști vectoriale | Ascunde o parte din strat după un traseu cu margini netede | Fereastră → Trasee → Mască | — | da | 3 | Mutând un punct al traseului, marginea măștii se mută odată cu el. |

## Etapa 11 — Măsurarea și ajutoarele de aliniere
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-145 | Rigle și ghidaje | Arată rigle, trage linii ajutătoare; straturile mutate se lipesc de ele | Vizualizare → Rigle | Ctrl+R / Ctrl+; | da | 3 | Tragi un ghidaj din riglă spre mijloc: se lipește de centru; nu apare în poza salvată. |
| IMG-146 | Grila | Linii la distanțe egale peste poză | Vizualizare → Grilă | Ctrl+' | da | 3 | Grila la 50 px pe o poză de 1000 px lățime arată 19 linii verticale. |
| IMG-147 | Rigla de măsurat și scara | Măsoară lungimi și unghiuri, și în centimetri după un obiect cunoscut | Imagine → Analiză → Riglă | — | da | 3 | Pui scara pe o foaie A4 (21 cm) și măsori latura scurtă a unei cărți: rezultatul e în cm. |
| IMG-148 | Histograma | Vede câte puncte are poza la fiecare ton, pe canale | Fereastră → Histogramă | — | da | 3 | O poză complet neagră arată tot graficul în stânga, cu media 0. |
| IMG-149 | Notele pe poză | Lasă bilețele cu observații, care nu intră în pixeli | Pipetă ◢ → Notă | — | da | 3 | Pui o notă, salvezi .psd și redeschizi: bilețelul e acolo, iar .jpg salvată nu-l arată. |

## Etapa 12 — Filtrele
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-150 | Panoul Filtre, cu previzualizare | Alege un filtru, îl reglează și îl vede înainte să-l aplice | Filtru → Filtre | — | da | 2 | Alegi Estompare Gaussiană 10 px: previzualizarea se vede înainte de Aplică, iar Renunță lasă poza neatinsă. |
| IMG-151 | Estomparea | Înmoaie poza: gaussiană, în cutie, de mișcare, radială, cu formă, de suprafață | Filtru → Pe grupuri → Estompare | — | da | 2 | Estomparea de mișcare orizontală întinde un punct alb într-o linie orizontală. |
| IMG-152 | Estomparea de obiectiv și de fotograf | Fundal neclar ca la aparat, tilt-shift, iris, pe câmp, pe drum, rotativă | Filtru → Pe grupuri → Estompare | — | da | 3 | Tilt-shift cu banda la mijloc: mijlocul pozei rămâne clar, sus și jos devin neclare. |
| IMG-153 | Clarificarea | Mască de claritate, claritate inteligentă, clarifică marginile | Filtru → Pe grupuri → Claritate | — | da | 2 | Masca de claritate 150 %, raza 1 px face o poză moale mai clară fără margini colorate. |
| IMG-154 | Zgomotul | Scoate zgomotul, praful și pătrățelele de compresie sau pune grăunte | Filtru → Pe grupuri → Zgomot | — | da | 2 | O poză de noapte cu zgomot iese mai netedă, iar marginile clădirilor rămân clare. |
| IMG-155 | Deformările | Ciupire, vârtej, sferă, unduire, zigzag, coordonate polare, deplasare, înclinare | Filtru → Pe grupuri → Deformare | — | da | 3 | Vârtejul de 180° răsucește mijlocul pozei, iar colțurile rămân pe loc. |
| IMG-156 | Corecția obiectivului | Îndreaptă butoiul sau perna, vigneta și perspectiva | Filtru → Corecție obiectiv | — | da | 3 | O poză de ușă cu liniile curbate în butoi iese cu liniile drepte. |
| IMG-157 | Unghi larg adaptiv | Îndreaptă pozele de ochi de pește și panoramele | Filtru → Deformare → Unghi larg adaptiv | — | parțial | 3 | O poză de ochi de pește a unei camere iese cu pereții drepți, fără linii trase de mână. |
| IMG-158 | Pixelarea artistică | Mozaic, cristalizare, semitonuri, puantilism, fațetare, mezzotinta | Filtru → Pe grupuri → Pixelare | — | da | 3 | Mozaicul de 20 px face pătrate de 20 × 20 px cu o singură culoare fiecare. |
| IMG-159 | Stilizarea | Relief, găsește marginile, pictură în ulei, vânt, solarizare, plăci, extrudare | Filtru → Pe grupuri → Stilizare | — | da | 3 | „Găsește marginile” pe un pătrat negru pe alb dă doar conturul pătratului, închis pe alb. |
| IMG-160 | Randarea | Nori, fibre, reflexie de obiectiv, efecte de lumină, rame, copaci, flăcări | Filtru → Pe grupuri → Randare | — | da | 3 | Ramă aurie pe o poză: rama apare pe toate cele patru laturi, la fel de lată. |
| IMG-161 | Galeria de filtre | Miniaturi cu filtre artistice pe poza lui, mai multe puse unul peste altul | Filtru → Galerie de filtre… | — | da | 3 | Pui Acuarelă și apoi Pânză: amândouă se aplică dintr-o dată, cu un singur Ctrl+Z. |
| IMG-162 | Tonuri HDR | Scoate detaliile din umbre și lumini într-o singură poză | Filtru → Fotografie → Tonuri HDR | — | da | 3 | O poză în contralumină arată și fața, și norii, fără margini luminoase în jurul lor. |
| IMG-163 | Reducerea tremuratului | Face mai clară o poză mișcată în linie dreaptă | Filtru → Claritate → Reducerea tremuratului | — | parțial | 3 | Un text mișcat orizontal cu 10 px redevine citibil după filtru. |
| IMG-164 | Filtrele tehnice | Trece-sus, maxim, minim, decalaj, matrice proprie, filtrele de video | Filtru → Pe grupuri → Altele | — | da | 3 | Decalajul cu 50 % orizontal mută jumătatea stângă în dreapta, fără pixeli pierduți. |

## Etapa 13 — Acțiunile înregistrate și mai multe poze deodată
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-165 | Mai multe poze deodată | Micșorează și convertește sute de poze într-un dosar, cu setări salvate | Fișier → Mai multe poze… | — | da | 2 | 200 de .jpg micșorate la 1600 px ajung în dosar; originalele rămân; un fișier stricat apare în lista celor nereușite. |
| IMG-166 | Pozele trase peste lot | Trage pozele din dosar peste fereastră și lotul pornește singur | Mai multe poze… → Picătură | — | parțial | 3 | Cu dosarul ales și Picătura pornită, 5 poze trase peste fereastră apar convertite în dosar. |
| IMG-167 | Înregistrează o acțiune | Pornește înregistrarea, face pașii, o oprește și o numește | Fereastră → Acțiuni → Înregistrează | Alt+F9 | parțial | 3 | Înregistrezi rotire 90° și Desaturare: lista acțiunii arată exact acești doi pași. |
| IMG-168 | Redă acțiunea | Repetă pașii pe altă poză, cu un clic sau o tastă F | Fereastră → Acțiuni → Redă; tasta aleasă | F2 … F10 | da | 3 | Pe o poză nouă, tasta F5 redă acțiunea: poza iese rotită și gri, cu un singur Ctrl+Z. |
| IMG-169 | Acțiunea pe mai multe poze | Pune pașii unei acțiuni pe toate pozele din lot | Mai multe poze… → Pașii din Acțiuni | — | da | 3 | Lotul cu acțiunea „rotire + gri” dă 10 poze rotite și gri în dosar. |
| IMG-170 | Opriri și condiții în acțiune | Pune o oprire cu mesaj sau „dacă poza e lată, fă asta” | Fereastră → Acțiuni → Adaugă o oprire / Adaugă condiția | — | da | 3 | Condiția „dacă e lată, rotește”: o poză lată iese rotită, una înaltă rămâne cum era. |
| IMG-171 | Acțiunile în fișier .sactions | Salvează acțiunile într-un fișier și le încarcă pe alt calculator | Fereastră → Acțiuni → Salvează în fișier… / Încarcă din fișier… | — | da | 3 | Salvezi două acțiuni și le încarci pe alt calculator: apar amândouă, cu pașii lor. |
| IMG-172 | Colaj | Pune 2–9 poze frumos într-o singură poză | Fișier → Colaj… | — | da | 2 | 4 poze dau o grilă 2 × 2, fiecare căsuță umplută, cu spațiu alb între ele. |
| IMG-173 | Foaie de contact | Pune multe poze mici cu numele lor pe foi A4, într-un PDF | Fișier → Foaie de contact… | — | da | 3 | 30 de poze în grilă 4 × 5 dau un PDF cu 2 pagini, cu numele fișierului sub fiecare. |
| IMG-174 | Panoramă | Lipește 2–12 poze făcute una lângă alta într-o poză lată | Fișier → Panoramă… | — | parțial | 3 | Trei poze ale aceleiași priveliști dau o poză lată, fără dungi la îmbinări. |
| IMG-175 | Aliniere automată a straturilor | Suprapune singur două poze făcute din mână | panoul Straturi → Automat | — | parțial | 3 | Două poze mișcate cu 20 px: după aliniere, marginile lor se suprapun la 1–2 px. |
| IMG-176 | Îmbinări din mai multe poze | Poză clară peste tot din mai multe focalizări, sau poză din mai multe expuneri | panoul Straturi → Îmbină / HDR | — | parțial | 3 | Trei expuneri dau un strat nou în care se văd și umbrele, și cerul. |
| IMG-177 | Scripturi | Scrie un mic program care face pași pe poze | — | — | nu | 3 | Un script de 3 rânduri micșorează toate pozele dintr-un dosar. |

## Etapa 14 — Formatele speciale și restul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| IMG-178 | Deschide .heic | Deschide pozele telefoanelor în formatul .heic | Fișier → Deschide poză | Ctrl+O | da | 2 | Deschizi o .heic de telefon: apare dreaptă, cu culorile ca pe telefon, și se poate salva .jpg. |
| IMG-179 | Deschide .psd cu straturi | Deschide fișierele altor programe de grafică, cu straturi, grupuri, măști, texte | Fișier → Deschide poză | Ctrl+O | parțial | 2 | Un .psd cu 5 straturi și un grup apare cu aceleași 5 straturi, nume, opacități și grupul. |
| IMG-180 | Salvează .psd cu straturi | Păstrează straturile ca să lucreze mai târziu | Fișier → Salvează ca… → PSD | Ctrl+Shift+S | da | 2 | Salvezi 3 straturi cu mască și redeschizi: aceleași 3 straturi, cu nume cu diacritice și mască. |
| IMG-181 | Textele din .psd rescrise | Schimbă cuvintele unui text dintr-un .psd primit, în același loc | Fereastră → Proprietăți → Text → Rescrie textul | — | da | 3 | Rescrii „Ofertă” în „Promoție” și salvezi .psd: stratul rămâne text, cu cuvântul nou. |
| IMG-182 | Deschide RAW de aparat | Deschide pozele brute ale aparatelor foto | Fișier → Deschide poză | Ctrl+O | parțial | 3 | Deschizi un .dng: apare poza aparatului, dreaptă; balansul de alb din datele brute nu se poate regla. |
| IMG-183 | Developarea RAW | Reglează balansul de alb și expunerea din datele brute ale senzorului | — | — | nu | 3 | Pe un .dng, balansul de alb mutat de la 3000 K la 6500 K scoate tenta galbenă. |
| IMG-184 | Deschide PDF, .ai și .eps ca poză | Alege pagina și rezoluția și o primește ca poză | Fișier → Deschide poză | Ctrl+O | da | 3 | Pagina 2 dintr-un PDF la 150 dpi devine o poză A4 de 1240 × 1754 pixeli. |
| IMG-185 | Din scanner | Scanează direct o foaie și o primește ca poză nouă | Fișier → Din scanner… | — | da | 3 | Cu un scanner legat, alegi gri, 300 dpi: foaia scanată se deschide nesalvată, la 2480 px lățime. |
| IMG-186 | Extrage textul din poză | Citește textul din poză sau din selecție, îl copiază sau îl salvează .txt | Imagine → Unelte → Extrage text… | — | da | 3 | O captură cu text românesc dă textul cu diacritice corecte, gata de copiat. |
| IMG-187 | Animație din cadre și .gif animat | Fiecare strat e un cadru cu durata lui, redat și salvat .gif | Fereastră → Cronologie | — | parțial | 3 | Trei straturi cu 0,5 s fiecare dau un .gif care se repetă la nesfârșit, cu 3 cadre. |
| IMG-188 | Mod culori CMYK și Lab | Lucrează direct în culorile de tipar sau în Lab | — | — | nu | 3 | Treci poza în CMYK și salvezi .tiff: fișierul are 4 canale de culoare. |

## Ce nu se cere în OS
Funcțiile de mai jos depind de cloud, de servicii străine sau de AI. Toate sunt „nu” în suită azi și intră la „nu” în numărătoare (nu au treaptă).

| Cod | Funcția | De ce nu |
|---|---|---|
| IMG-189 | Umplere, extindere și poze noi generate din text | AI generativ, de obicei în cloud |
| IMG-190 | Alegerea subiectului și a cerului cu AI | model AI; suita are variantele fără AI (IMG-069, IMG-074, IMG-075) |
| IMG-191 | Înlocuirea cerului | model AI de segmentare |
| IMG-192 | Ștergerea cu AI a oamenilor, firelor și cablurilor | AI; suita are umplerea fără AI (IMG-119) |
| IMG-193 | Eliminarea fundalului cu AI | model AI; suita are varianta fără AI (IMG-123) |
| IMG-194 | Filtrele cu rețele neuronale, mărirea și restaurarea cu AI | modele AI mari |
| IMG-195 | Recunoașterea fontului din poză | AI și catalog de fonturi din cloud |
| IMG-196 | Cloud: biblioteci, documente cu versiuni, editare în echipă | cont și servere străine |
| IMG-197 | Fonturi aduse din cloud | serviciu online cu abonament |

## Ținta pentru aplicația din OS
- **Treapta 1 trecută** = toate probele cu treapta 1 trec. Lista codurilor: IMG-001–003, IMG-009–011, IMG-018, IMG-022–024, IMG-026, IMG-032–034, IMG-052–054, IMG-056, IMG-131, IMG-137.
- Scorul aplicației din OS se socotește la fel ca al suitei: (da + 0,5 × parțial) / total, separat pe treaptă.
- Ordinea care merită: întâi citirea și scrierea .jpg / .png (cu orientarea după aparat și cu calitatea la .jpg), mărirea și mutarea vederii, Anulează; apoi decupare, rotire, mărime și cele trei glisoare; apoi textul și săgeata. Straturile vin abia după.
- Capcană: o poză de 12 MP are 48 MB în memorie; Anulează trebuie să țină doar ce s-a schimbat sau să aibă o limită, altfel 10 pași umplu memoria laptopului de 8 GB.
- Capcană: ajustările se previzualizează pe o copie micșorată (cel mult cât ecranul) și se aplică pe poza întreagă doar la „Aplică” și la salvare.
- Capcană: „Salvează” scrie peste fișierul omului; păstrați o copie a celui vechi până se termină scrierea, ca o cădere de curent să nu lase un fișier stricat.
- Textul pe poză cere un motor de fonturi cu diacriticele ș, ț cu virgulă; verificați-le înaintea oricărui alt stil de text.
- Pentru .psd: citirea poate începe cu poza compusă din fișier (se vede corect imediat), iar straturile vin după; formatul .sactions e mic și poate aștepta o descriere în hub.
