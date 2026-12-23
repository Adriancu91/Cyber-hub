# Ce cere pagina web a suitei de la un navigator

Scris de agentul `suita-os`, 24 dec 2026 (pasul 5 din `suita-os/COADA.md`), pentru agentul **Navigator**: ținta concretă ca într-o zi pagina web a suitei (Cyber Office Studio) să ruleze în navigatorul din OS.
Doar descriere și numărători făcute de noi; **niciun rând de cod din suită**. Modulele de firmă sunt lăsate deoparte (`suita-os/CLAUDE.md` §2). Bibliotecile folosite de suită sunt numite după ce fac, nu după nume.

**Surse.** Depozitul suitei la commitul `56cb20f` (11 nov 2026; e și ultimul de azi), doar citit. Pagina publicată pe 11 nov 2026 (aceeași aplicație ca varianta instalabilă simplă). Bibliotecile la versiunile exacte din fișierul de blocare al suitei, citite separat. Navigatorul: hub-ul la `143d3a9a5` (`navigator/js`, `navigator/pagina`, sesiunea 50).
**Cum am numărat.** Un program al nostru a căutat 130 de părți ale platformei web în cele 681 de fișiere ale suitei (≈ 179.000 de rânduri, fără traduceri și fără modulele de firmă). „Folosiri” = de câte ori apare partea în cod; e o măsură de greutate, nu o cifră exactă de apeluri. „În Navigator” = ce am găsit în codul `cyber_pagina` / `cyber_js` și ce a răspuns proba de mai jos (§9) rulată în motorul Navigatorului; **„da” înseamnă că partea există, nu că suita merge deja cu ea**.

## 1. Pe scurt
- Codul propriu al suitei folosește **101 părți** ale platformei web (≈ 7.900 de folosiri), în 11 grupe. Bibliotecile mai cer **7** (§4). Plus ≈ **200 de proprietăți CSS** (§7) și limbajul JavaScript până la ES2022, cu module (acoperit de `cyber_js`: test262 99,96 %).
- **În Navigator azi: 87 da, 5 parțial, 9 nu** din cele 101. Din cele **91 obligatorii** (folosite fără verificare, deci fără ele ceva se strică): **84 da**, 7 nu sau parțial — toate la poze, sunet și film (F09, H05, I01, I04, I05, I07, I09).
- **Proba** `suita-os/navigator/proba-cerinte.html` (108 verificări, scrisă de noi): navigatorul de referință pe care rulează azi suita (versiunea 159) **108 / 108**; motorul Navigatorului, rulat de noi cu `examples/pagina` la `143d3a9a5`, cu adresă `http://…`: **98 / 108, obligatorii 95 / 98**. Lipsesc: E05, F09, F14, G07–G10, I04, I07, I08.
- **Cel mai important lucru de făcut pentru suită**: fișierele pe disc (G07–G10, §5). Fără ele pagina merge, dar documentele omului stau în memoria navigatorului, nu în dosarele lui.
- **Golurile obligatorii ale probei sunt trei**: JPEG din canvas (F09) și înregistrarea .webm (I04 + I07: exportul filmului din Video, narația din Slides, notițele vocale). Încă unul nu se vede în probă: **decodarea filmelor** (I01 răspunde „poate”, dar nimeni nu decodează încă). Restul golurilor ține de OS, nu de Navigator: microfonul, vocile, decodarea pozelor și a sunetului (§6).
- **Grupele A–D și J–K sunt acoperite întregi** (48 / 48): arborele paginii, scrisul și selecția, mouse-ul și tastele, clipboardul, fereastra, limba română în `Intl`.
- Nu cere deloc: cadre (`iframe`), WebGL, arbori din umbră, elemente proprii, service worker, WebSocket (§8). Navigatorul nu trebuie să le grăbească pentru suită.

## 2. Cum pornește pagina
- Un singur `index.html` mic, cu **un script de tip modul** (6,4 MB) și o foaie de stil (0,4 MB). Restul vine la cerere: **88 de bucăți** aduse cu `import()` dinamic, după modulul deschis.
- Pagina publicată: **126 de fișiere, 34,7 MB** (JavaScript 22,8 MB, date OCR 9,5 MB comprimate, 4 fonturi `.ttf` 0,6 MB). Cele mai mari bucăți: nucleul OCR în WebAssembly 3,9 MB (de două ori: cu SIMD și fără), decodorul HEIF 2,0 MB, lucrătorul PDF 1,4 MB, datele OCR pentru 5 limbi (română 1,7 MB).
- Cere: `<script type="module">`, `import()` și `import.meta.url` (adresele lucrătorilor și ale fișierelor `.wasm` se fac din adresa modulului), `fetch` mai ales spre fișierele aceleiași pagini (fonturi, dicționare, date OCR). Spre alte site-uri, **doar când o cere omul**: pozele dintr-o pagină web lipită (Notițe), un tabel luat de la o adresă (Sheets), coperta unui film de pe internet (Docs, Slides), ștampila de timp la o semnătură PDF; toate depind de regulile CORS ale acelui site.
- **Viteza la pornire (estimare, de verificat):** la viteza de citire măsurată de Navigator (≈ 20 ms la 400 KB, sesiunea 9), scriptul de 6,4 MB se citește în ≈ 0,3 s; preludiul paginii a durat 0,43 s în rularea noastră. Ținta propusă de noi: ecranul Acasă desenat în cel mult 3 s pe laptopul cu 8 GB.
- Ecranele înguste (sub 820 px) primesc altă așezare, cu `matchMedia` și o bară de jos pentru deget.

## 3. Părțile folosite de codul suitei, pe grupe
Obligatoriu = folosită fără verificare (lipsa ei strică ceva). „Se poate lipsi” = suita întreabă întâi dacă există și, dacă nu, ascunde butonul sau ia alt drum. „Unde mai ales” = modulele cu cele mai multe folosiri („comun” = ecranul Acasă, panglica, ferestrele comune; „web” = stratul paginii web). „Folosiri / fișiere” = de câte ori și în câte fișiere.
### A. Pagina și arborele ei — 19 părți: 19 da, 0 parțial, 0 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| A01 | createElement / createElementNS | 291 / 106 | Docs, Imagini, PDF, Slides … | obligatoriu | **da** |  |
| A02 | querySelector / querySelectorAll | 126 / 41 | Sheets, Docs, comun, Slides … | obligatoriu | **da** |  |
| A03 | getElementById | 9 / 3 | Slides, comun, web | obligatoriu | **da** |  |
| A04 | innerHTML / outerHTML | 19 / 9 | Slides, Docs, Notițe, Sheets | obligatoriu | **da** |  |
| A05 | DOMParser (HTML și XML citit din text) | 37 / 23 | Docs, Sheets, Notițe, comun … | obligatoriu | **da** | citește HTML lipit și XML din fișierele .docx / .xlsx / .pptx / .odt |
| A06 | XMLSerializer | 2 / 2 | Slides, Sheets | obligatoriu | **da** |  |
| A07 | TreeWalker / NodeIterator | 6 / 5 | Slides, Notițe, comun, Docs | obligatoriu | **da** |  |
| A08 | XPath (document.evaluate) | 8 / 1 | Sheets | obligatoriu | **da** | doar Sheets (importul XML) |
| A09 | getBoundingClientRect | 151 / 47 | Docs, Sheets, Imagini, PDF … | obligatoriu | **da** | cere așezarea reală (`web/`) |
| A10 | getClientRects | 5 / 5 | Docs, Notițe, comun, PDF | obligatoriu | **da** | și biblioteca de editare |
| A11 | offsetWidth / offsetTop / clientWidth / scrollHeight … | 234 / 36 | Sheets, Docs, PDF, comun … | obligatoriu | **da** | cere așezarea reală |
| A12 | scrollIntoView / scrollTo / scrollBy | 57 / 28 | Docs, PDF, Slides, Sheets … | obligatoriu | **da** |  |
| A13 | elementFromPoint / elementsFromPoint | 6 / 5 | Docs, Slides, Sheets, PDF | obligatoriu | **da** | cere așezarea reală |
| A14 | caretRangeFromPoint / caretPositionFromPoint | 2 / 2 | Slides, Docs | obligatoriu | **da** | și biblioteca de editare |
| A15 | MutationObserver | 5 / 3 | Sheets, Docs, web | obligatoriu | **da** | și biblioteca de editare |
| A16 | ResizeObserver | 15 / 12 | Docs, Imagini, comun, Sheets … | obligatoriu | **da** | cere așezarea reală |
| A17 | IntersectionObserver | 2 / 1 | PDF | obligatoriu | **da** | PDF: paginile se desenează când se văd |
| A18 | dataset / atributele data-* | 122 / 20 | Slides, comun, PDF, Sheets … | obligatoriu | **da** |  |
| A19 | classList | 91 / 20 | comun, Docs, PDF, Sheets … | obligatoriu | **da** |  |

### B. Scrisul în pagină și selecția — 7 părți: 7 da, 0 parțial, 0 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| B01 | contentEditable (zone de scris) | 37 / 24 | Docs, Slides, Sheets, comun … | obligatoriu | **da** | Docs; plus biblioteca de editare |
| B02 | Selection (getSelection) | 30 / 8 | Slides, PDF, comun, Video … | obligatoriu | **da** |  |
| B03 | Range (createRange, setStart, surroundContents …) | 14 / 8 | Slides, Docs, comun | obligatoriu | **da** |  |
| B04 | document.execCommand | 14 / 7 | Slides, comun, PDF, Notițe | obligatoriu | **da** | doar `insertText` (7), `copy` (2), `paste` (1), `styleWithCSS` (1) |
| B05 | beforeinput / input (InputEvent, inputType) | 13 / 3 | Slides, Docs, Sheets | obligatoriu | **da** | și biblioteca de editare |
| B06 | setSelectionRange / selectionStart (câmpuri) | 143 / 13 | Notițe, Sheets, Docs, comun … | obligatoriu | **da** |  |
| B07 | focus() / blur() / activeElement | 360 / 87 | Docs, Slides, Sheets, PDF … | obligatoriu | **da** |  |

### C. Mouse, taste, tras cu mouse-ul — 8 părți: 8 da, 0 parțial, 0 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| C01 | tastatura (KeyboardEvent: key, code, ctrlKey…) | 1472 / 122 | Docs, Sheets, PDF, Imagini … | obligatoriu | **da** | cel mai folosit lucru din suită: scurtăturile |
| C02 | Pointer Events (pointerdown/move/up) | 407 / 31 | Imagini, Slides, PDF, Video … | obligatoriu | **da** | Imagini: pensula, selecțiile |
| C03 | setPointerCapture | 43 / 16 | Imagini, PDF, Video, Slides … | obligatoriu | **da** |  |
| C04 | mouse (mousedown, dblclick, contextmenu) | 724 / 114 | Sheets, Docs, PDF, Imagini … | obligatoriu | **da** |  |
| C05 | rotița (wheel, cu ctrl = mărire) | 38 / 11 | Slides, comun, Video, PDF … | obligatoriu | **da** | cu Ctrl = mărire |
| C06 | tras și lăsat (drag & drop, DataTransfer) | 248 / 30 | PDF, Slides, comun, Imagini … | obligatoriu | **da** | și fișiere trase din afara paginii |
| C07 | beforeunload (plecarea cu lucru nesalvat) | 3 / 2 | Notițe, comun | obligatoriu | **da** |  |
| C08 | CustomEvent / dispatchEvent (mesaje în aplicație) | 30 / 13 | comun, Docs, Slides, Notițe … | obligatoriu | **da** |  |

### D. Clipboard — 3 părți: 3 da, 0 parțial, 0 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| D01 | copy / cut / paste (clipboardData) | 91 / 14 | Slides, Sheets, Imagini, comun … | obligatoriu | **da** |  |
| D02 | navigator.clipboard.readText / writeText | 13 / 6 | PDF, Imagini, Docs, Notițe … | obligatoriu | **da** |  |
| D03 | navigator.clipboard.read / write + ClipboardItem (HTML, poze) | 12 / 3 | Sheets, PDF, Imagini | obligatoriu | **da** | poze PNG copiate și lipite |

### E. Stilul văzut din scripturi — 7 părți: 6 da, 0 parțial, 1 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| E01 | matchMedia (ecran îngust, temă întunecată) | 1 / 1 | web | obligatoriu | **da** | ecran îngust (telefon) |
| E02 | getComputedStyle | 18 / 14 | Docs, Notițe, Imagini, Slides … | obligatoriu | **da** |  |
| E03 | variabile CSS din script (setProperty('--…')) | 4 / 3 | Docs, comun | obligatoriu | **da** |  |
| E04 | FontFace / document.fonts (fonturi încărcate din script) | 5 / 2 | Notițe, Docs | obligatoriu | **da** | și biblioteca PDF (fonturile din PDF) |
| E05 | queryLocalFonts (fonturile calculatorului) | 3 / 1 | web | se poate lipsi | **nu** | butonul de fonturi ale calculatorului nu apare |
| E06 | requestAnimationFrame | 68 / 22 | PDF, Sheets, Docs, Imagini … | obligatoriu | **da** |  |
| E07 | element.animate (Web Animations) | 2 / 1 | Slides | obligatoriu | **da** |  |

### F. Desenul (canvas, SVG, poze) — 14 părți: 12 da, 1 parțial, 1 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| F01 | canvas 2D (getContext('2d')) | 387 / 97 | Imagini, PDF, Notițe, Slides … | obligatoriu | **da** | cele 54 de membre folosite există toate |
| F02 | getImageData / putImageData / ImageData (pixeli) | 292 / 47 | Imagini, PDF, Slides, Video … | obligatoriu | **da** | Imagini: aproape tot lucrul pe pixeli; viteza contează |
| F03 | drawImage | 311 / 75 | Imagini, PDF, Docs, Video … | obligatoriu | **da** |  |
| F04 | Path2D | 5 / 4 | Imagini, Slides | obligatoriu | **da** |  |
| F05 | globalCompositeOperation (moduri de amestec) | 58 / 17 | Imagini, Video, Docs, Notițe | obligatoriu | **da** | modurile de amestec ale straturilor |
| F06 | ctx.filter (blur, luminozitate pe canvas) | 19 / 11 | Video, Imagini, Docs, Slides | obligatoriu | **da** |  |
| F07 | gradiente și modele (createLinearGradient, createPattern) | 36 / 13 | Video, Imagini, Docs, comun … | obligatoriu | **da** |  |
| F08 | measureText (măsura textului) | 49 / 14 | PDF, Imagini, Video, Sheets … | obligatoriu | **da** |  |
| F09 | toBlob / toDataURL (canvas → poză) | 93 / 60 | PDF, Imagini, Docs, Slides … | obligatoriu | **parțial** | Navigatorul scrie doar PNG; suita cere și JPEG (35 de locuri) |
| F10 | createImageBitmap / ImageBitmap | 36 / 15 | Imagini, PDF, Notițe, Slides … | obligatoriu | **da** |  |
| F11 | new Image() / decode() (poze încărcate) | 64 / 44 | PDF, Slides, Notițe, Imagini … | obligatoriu | **da** | punctele pozei le dă gazda (`decode_picture`): .jpg, .png, .webp, .gif, .bmp |
| F12 | SVG făcut din script (createElementNS svg, getBBox) | 16 / 14 | comun, Sheets, Docs, Slides … | obligatoriu | **da** |  |
| F13 | SVG foreignObject (HTML desenat ca poză) | 7 / 2 | Sheets, Slides | obligatoriu | **da** | Sheets, Slides: HTML desenat ca poză |
| F14 | EyeDropper (pipeta pe tot ecranul) | 4 / 1 | Imagini | se poate lipsi | **nu** | pipeta „din tot ecranul” nu apare; cea din poză merge |

### G. Fișiere, date, păstrare — 20 părți: 16 da, 0 parțial, 4 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| G01 | Blob / File | 152 / 40 | Video, Imagini, Slides, PDF … | obligatoriu | **da** |  |
| G02 | URL.createObjectURL / revokeObjectURL | 81 / 18 | Video, PDF, comun, Sheets … | obligatoriu | **da** |  |
| G03 | FileReader | 11 / 8 | Slides, Docs, PDF | obligatoriu | **da** |  |
| G04 | file.arrayBuffer() / text() (citirea unui File) | 113 / 42 | PDF, Imagini, comun, web … | obligatoriu | **da** |  |
| G05 | <input type=file> (fereastra Deschide) | 22 / 9 | PDF, comun, Video, Docs … | obligatoriu | **da** | fereastra Deschide a navigatorului |
| G06 | <a download> (salvarea ca descărcare) | 3 / 2 | comun, web | obligatoriu | **da** | așa se salvează când nu există acces la disc |
| G07 | showOpenFilePicker / showSaveFilePicker | 6 / 1 | web | se poate lipsi | **nu** | **fără ele, fișierele stau în navigator, nu pe disc** (vezi §5) |
| G08 | showDirectoryPicker + parcurgerea dosarului | 7 / 1 | web | se poate lipsi | **nu** | căutarea în dosar (PDF) și „scrie în dosar” |
| G09 | createWritable (scrierea pe disc) | 1 / 1 | web | se poate lipsi | **nu** |  |
| G10 | queryPermission / requestPermission pe fișiere | 2 / 1 | web | se poate lipsi | **nu** |  |
| G11 | IndexedDB | 3 / 1 | web | obligatoriu | **da** | tot ce păstrează pagina: fișierele, caietul, ciornele, versiunile |
| G12 | localStorage / sessionStorage | 174 / 48 | PDF, Docs, Imagini, Notițe … | obligatoriu | **da** | setările și preferințele |
| G13 | navigator.storage.persist / estimate | 1 / 1 | web | se poate lipsi | **da** |  |
| G14 | CompressionStream / DecompressionStream | 6 / 6 | Imagini, PDF, comun, Slides | obligatoriu | **da** | fișierele .docx / .xlsx comprimate, PDF |
| G15 | TextEncoder / TextDecoder (și alte codificări) | 182 / 68 | PDF, comun, Docs, Imagini … | obligatoriu | **da** | și alte codificări vechi la import |
| G16 | crypto.subtle (sume de control, criptare, semnături) | 25 / 11 | PDF, Notițe, comun, Sheets | obligatoriu | **da** | PDF: semnături, sume de control, fișiere cu parolă |
| G17 | crypto.getRandomValues / randomUUID | 18 / 9 | PDF, Notițe, comun, Sheets | obligatoriu | **da** |  |
| G18 | structuredClone | 1 / 1 | Notițe | obligatoriu | **da** |  |
| G19 | fetch (fișiere din pagină: fonturi, dicționare, șabloane) | 21 / 12 | PDF, Notițe, comun, Sheets … | obligatoriu | **da** | doar fișiere ale paginii (fonturi, dicționare, date OCR) |
| G20 | URL / URLSearchParams | 9 / 7 | Notițe, comun, Sheets, PDF | obligatoriu | **da** |  |

### H. Lucrul în spate — 3 părți: 2 da, 1 parțial, 0 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| H01 | setTimeout / setInterval / queueMicrotask | 139 / 50 | Docs, PDF, Imagini, Slides … | obligatoriu | **da** |  |
| H02 | performance.now | 18 / 7 | Video, Imagini, Notițe, Slides … | obligatoriu | **da** |  |
| H05 | WebAssembly (OCR, poze HEIF) | 6 / 1 | PDF | obligatoriu | **parțial** | există, dar rulează prin interpretor: OCR-ul va fi lent (vezi §6) |

### I. Sunet, film, cameră — 9 părți: 3 da, 3 parțial, 3 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| I01 | <video> (redare, currentTime, seek) | 29 / 9 | Video, Slides, PDF, Notițe … | obligatoriu | **parțial** | elementul există; decodarea filmelor (.mp4, .webm) nu e scrisă de nimeni încă |
| I02 | <audio> / new Audio | 16 / 7 | Video, Slides, PDF, Notițe | obligatoriu | **da** | sunetul îl decodează gazda (`decode_sound`): .mp3, .m4a, .ogg; .wav îl citește Navigatorul |
| I03 | Web Audio (AudioContext, OfflineAudioContext) | 11 / 4 | Slides, Video | obligatoriu | **da** | `decodeAudioData` (7), randare fără difuzor |
| I04 | MediaRecorder (înregistrare voce / film .webm) | 21 / 4 | Video, Slides, Notițe | obligatoriu | **nu** | există ca nume, dar `isTypeSupported` spune „nu” la orice: lipsește codificarea .webm (VP8 + Opus) |
| I05 | getUserMedia (microfon, cameră) | 10 / 5 | Slides, Video, Notițe | obligatoriu | **parțial** | există, dar spune „niciun aparat”: microfonul și camera le dă OS-ul |
| I06 | getDisplayMedia (captura ecranului) | 5 / 3 | web, Slides, Video | se poate lipsi | **da** | captura de ecran |
| I07 | captureStream (canvas / video → flux) | 2 / 2 | Slides, Video | obligatoriu | **nu** | **exportul filmului .webm din Video** și înregistrarea ecranului din Slides |
| I08 | VideoFrame + MediaStreamTrackProcessor | 7 / 1 | Slides | se poate lipsi | **nu** | are drum de rezervă: taie cadrele pe un canvas |
| I09 | citirea cu voce (speechSynthesis) | 7 / 2 | comun, PDF | obligatoriu | **parțial** | există, dar fără voci (`getVoices()` gol): vocile le dă OS-ul |

### J. Fereastra și sistemul — 6 părți: 6 da, 0 parțial, 0 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| J01 | ecran întreg (requestFullscreen) | 26 / 7 | Slides, Imagini, Docs, Video … | obligatoriu | **da** | prezentarea pe ecran |
| J02 | window.print (tipărirea) | 4 / 3 | comun, Slides, PDF | obligatoriu | **da** | tipărirea |
| J03 | window.open (ferestre noi, prezentare pe al doilea ecran) | 9 / 5 | Notițe, Slides, Sheets, Docs … | obligatoriu | **da** |  |
| J04 | navigator.userAgent / platform / language | 1 / 1 | web | se poate lipsi | **da** |  |
| J05 | history / location (adrese, înapoi) | 5 / 4 | comun, PDF | obligatoriu | **da** |  |
| J06 | screen.width / devicePixelRatio | 12 / 9 | PDF, web, Docs, Imagini … | obligatoriu | **da** |  |

### K. Limbă și text — 5 părți: 5 da, 0 parțial, 0 nu

| Cheia | Partea | Folosiri / fișiere | Unde mai ales | Pentru suită | În Navigator | De știut |
|---|---|---|---|---|---|---|
| K01 | Intl.DateTimeFormat / toLocaleDateString | 81 / 36 | Docs, PDF, Imagini, Sheets … | obligatoriu | **da** | datele CLDR au româna |
| K02 | Intl.NumberFormat / toLocaleString pe numere | 3 / 2 | PDF, Sheets | obligatoriu | **da** |  |
| K03 | Intl.Collator / localeCompare('ro') | 43 / 29 | Sheets, Notițe, Docs, PDF … | obligatoriu | **da** | sortarea românească (ă, â, î, ș, ț) |
| K04 | String.normalize (diacritice) | 35 / 33 | Sheets, comun, Docs, PDF … | obligatoriu | **da** |  |
| K05 | expresii regulate cu \p{…} și u | 199 / 55 | Sheets, Docs, comun, Notițe … | obligatoriu | **da** | motorul `cyber_js` (test262) |

## 4. Ce cer bibliotecile (din codul lor, la versiunile suitei)
| Biblioteca (ce face) | Unde | Ce cere în plus față de codul propriu |
|---|---|---|
| citirea și desenarea PDF | PDF, Docs, Sheets, Notițe, Imagini | un **lucrător de tip modul** (`new Worker(…, { type: 'module' })`), `OffscreenCanvas`, `DOMMatrix`, `Path2D`, `FontFace` (fonturile din PDF), `ReadableStream`, `Promise.withResolvers`, `structuredClone` |
| recunoașterea textului (OCR) | PDF | un lucrător obișnuit, făcut dintr-o adresă `blob:`, cu `importScripts`, **WebAssembly** (alege singură varianta cu SIMD dacă `WebAssembly.validate` o acceptă), `MessageChannel`, `OffscreenCanvas`; caută `SharedArrayBuffer`, dar merge și fără |
| decodorul de poze HEIF | Imagini | WebAssembly, `FinalizationRegistry`, `Proxy` |
| editarea textului îmbogățit | Docs (și o bucată din PDF, Slides) | `contentEditable`, `Selection` / `Range`, `MutationObserver`, `beforeinput`, **`compositionstart` / `compositionend`** (scrisul cu IME), `selectionchange`, `caretPositionFromPoint` / `caretRangeFromPoint`, `getClientRects` pe intervale, `execCommand` |
| interfața (butoane, ferestre) | toate | evenimente prinse la rădăcină: `focusin`, `selectionchange`, `pointerdown`, `touchstart`, `compositionstart`; `queueMicrotask` |
| arhive, .docx / .xlsx / .pptx, PDF scris | toate | doar JavaScript (octeți, texte); nimic de la navigator |

Cele 7 părți cerute doar de biblioteci sunt în probă: B08, F15, F16, G21, H03, H04, H06. Toate există în Navigator.

## 5. Fișierele pe disc (cel mai important pentru suită)
Pagina are două feluri de a lucra cu fișierele, și alege singură, după ce găsește în navigator:
- **Cu acces la disc** (G07–G10 prezente): omul alege fișierul sau dosarul în fereastra Deschide / Salvează a sistemului, iar pagina scrie înapoi în același fișier (Ctrl+S), ca o aplicație instalată. Căile arată „Calculator/<nume>”.
- **Fără** (azi în Navigator): fișierul ales se copiază în memoria navigatorului (IndexedDB, G11), „Salvează ca” și exporturile devin **descărcări** (`<a download>`, G06). Merge, dar documentele omului nu ajung în dosarele lui decât prin descărcare.

Ce folosește pagina din accesul la disc, exact (ca Navigatorul să facă doar atât):
1. `showOpenFilePicker({ multiple, types, id })`, `showSaveFilePicker({ suggestedName, types, id })`, `showDirectoryPicker({ mode: 'readwrite', id })`. `types` = o listă de extensii pe grup (≈ 60 de grupuri, de la „Document .docx …” la „Subtitrări SRT”); `id` = fereastra își amintește ultimul dosar. Omul care renunță = eroare `AbortError` (pagina o tratează ca „nimic ales”).
2. Pe mâner: `kind`, `name`, `isSameEntry()`, `queryPermission({ mode })` / `requestPermission({ mode })` cu `'read'` sau `'readwrite'`.
3. Pe fișier: `getFile()` (apoi `arrayBuffer()` / `text()`), `createWritable()` → `write(octeți sau text)` → `close()`.
4. Pe dosar: parcurgerea cu `values()` (asincron), `getDirectoryHandle(nume)`, `getFileHandle(nume, { create: true })`. Pagina coboară cel mult câteva niveluri și sare peste numele care încep cu `.` sau `~$`.
5. **Mânerele se păstrează în IndexedDB** între porniri (pentru Recente și Ctrl+S): deci trebuie să treacă prin `structuredClone`, iar după repornire `queryPermission` poate spune `'prompt'`, iar `requestPermission` cere din nou voie omului.

Propunerea noastră pentru OS: Navigatorul dă aceste părți peste discul OS-ului, cu fereastra Deschide / Salvează a OS-ului. Așa pagina suitei lucrează pe fișierele omului **fără nicio schimbare în suită**. Proba: G07–G10 în §9, plus scenariul S8.

## 6. Ce nu ține de Navigator: lucrurile de dedesubt
Partea văzută din scripturi o are deja Navigatorul; în spatele ei trebuie să vină ceva de la OS (sau de la cine hotărăște centrul):
| Ce | Pentru ce în suită | Cine, după ce scrie Navigatorul |
|---|---|---|
| așezarea și desenul paginii | tot (A09–A14 au nevoie de casete reale) | `web/` din OS și laboratorul |
| punctele pozelor .jpg, .png, .webp, .gif, .bmp | toate modulele | gazda, prin `decode_picture` (suita decodează singură .heic, .tiff, .psd, RAW) |
| **scrierea pozelor în JPEG** | exportul .jpg, pozele puse în PDF (35 de locuri) | lipsește: `toBlob` dă azi doar PNG (F09) |
| mostrele sunetului .mp3, .m4a, .ogg | muzica și vocea din Video, sunetele din Slides | gazda, prin `decode_sound` (.wav îl citește Navigatorul) |
| **decodarea filmelor** .mp4, .webm | Video, Slides, PDF (filme puse în pagină) | nescrisă; întrebarea Navigatorului „cine scrie decodarea?” e deschisă la centru |
| **codificarea .webm (VP8 + Opus)** | exportul filmului (Video), narația și înregistrarea ecranului (Slides), notițele vocale (Notițe) | nescrisă (I04, I07) |
| microfonul și camera | narația, notițele vocale, camera în Slides | OS-ul (azi: „niciun aparat”) |
| vocile pentru citirea cu voce tare | PDF, Docs | OS-ul (azi: nicio voce) |
| fonturile | toate; PDF-ul aduce 4 fonturi proprii; „fonturile calculatorului” (E05) e opțional | gazda, prin `add_font` / `local_font` |
| clipboardul sistemului, cu HTML și PNG | copierea între module și cu alte programe | gazda, prin `clipboard` / `set_clipboard` |
| imprimanta | Tipărire în toate modulele (`@media print` are 50 de blocuri în stiluri) | gazda, prin `print(document)` |
| **viteza WebAssembly** | OCR-ul în română (PDF), pozele HEIF | motorul are WebAssembly cu SIMD, dar prin interpretor. Măsurătoare propusă: OCR pe o pagină A4 la 300 dpi, în Navigator și în navigatorul de referință, pe aceeași mașină |

## 7. Stilurile (CSS)
- Foile de stil ale suitei au ≈ 5.650 de rânduri; folosesc **198 de proprietăți** (plus 2 doar în stilurile puse din scripturi: `font-variant`, `stroke-opacity`). Cele mai folosite: `display`, `background`, `padding`, `color`, `font-size`, `width`, `gap`, `border`.
- Reguli: `@media` 73 (din ele **`print` 50**, `prefers-reduced-motion`, `prefers-color-scheme: dark`, `forced-colors`, lățimi și înălțimi), `@keyframes` 45, `@counter-style` 2, `@property` 2, `@page` 1.
- Funcții: `var()` 1.837, `calc()` 114, `color-mix()` 32, `attr()` 29 (în `content`), `min()`, `minmax()`, `repeat()`, gradiente (și `conic-gradient`), `env()` (marginile telefonului). Selectori: `:hover`, `:not()` 113, `:is()` 59, **`:has()` 21**, `:focus-visible`, `::marker`, `::selection`.
- În Navigator, după nume: **176 din 198** de proprietăți apar în tabelele lui. Negăsite: 13 cu prefixe vechi (`-webkit-line-clamp`, `-webkit-text-fill-color`, `-webkit-box-reflect`, `-webkit-print-color-adjust` …; cele mai multe au și forma fără prefix), `border-top-color` / `-right-` / `-bottom-` / `-left-color`, `break-before`, `break-after`, `page-break-before` / `-after` / `-inside`, `grid-auto-columns`. Poate există sub altă formă; de verificat de Navigator. Regulile și funcțiile de mai sus apar toate.
- Așezarea și desenul lor sunt ale lui `web/` (nu ale Navigatorului); lista de mai sus e ținta și pentru el.

## 8. Ce NU cere suita (0 folosiri în codul propriu)
`iframe` și cadrele, WebGL (desenul 3D e făcut pe canvas 2D, pentru plăci video slabe), arborii din umbră, elementele proprii (`customElements`), `<template>`, `<dialog>`, `popover`, service worker și pornirea fără internet, WebSocket, `BroadcastChannel`, `requestIdleCallback`, `CSS.supports`, trecerile de vedere, `Intl.Segmenter`, notificările, `navigator.share`, ecranul ținut aprins, mai multe ecrane, dictarea (`SpeechRecognition`), imaginea-în-imagine. Evenimentele de atingere vin doar din biblioteci; suita folosește Pointer Events.

## 9. Proba și scenariile (cum se judecă)
**Proba de prezență:** `suita-os/navigator/proba-cerinte.html` — 108 verificări (cele 101 din §3 + cele 7 ale bibliotecilor), fiecare cu cheia din tabel; 98 sunt obligatorii. Câteva verifică și purtarea, nu doar numele: româna în `Intl` (K01–K03), JPEG din canvas (F09), .webm la înregistrare (I04), SIMD în WebAssembly (H05), `windows-1250` (G15), variabilele CSS (E03). Rezultatul: în pagină și ca JSON în `<pre id="rezultat">` și în consolă.
Cu motorul Navigatorului: `cargo run --release --example pagina -- proba-cerinte.html`, cu `URL=http://localhost/` (pagina suitei vine de pe `http(s)`; ca fișier local, I01 și I02 dau „nu”).

| Unde | Toate | Obligatorii | Lipsă |
|---|---|---|---|
| navigatorul de referință (versiunea 159, fără ecran) | 108 / 108 | 98 / 98 | — |
| Navigator, `143d3a9a5`, cu `URL=http://localhost/` | **98 / 108** | **95 / 98** | E05, F09, F14, G07, G08, G09, G10, I04, I07, I08 |
| Navigator, `143d3a9a5`, ca fișier local | 96 / 108 | 93 / 98 | aceleași + I01, I02 |

**Scenariile cu pagina adevărată** (după ce `cyber_pagina` e legată de `web/`; pagina publicată a suitei o dă centrul). Fișierele de probă sunt cele din `suita-os/formate/probe/`, făcute de noi.
| | Scenariul | Treapta | Ce cere mai ales |
|---|---|---|---|
| S1 | pagina pornește, ecranul Acasă apare, 0 erori în consolă, sub 3 s | 1 | §2, A, E |
| S2 | Notițe: o notiță nouă, scrisă cu diacritice, rămâne după reîncărcarea paginii | 1 | B, C, G11 |
| S3 | Docs: deschide `docs/bogat.sdoc`, se scrie un paragraf, Ctrl+B, Ctrl+Z, salvare | 1 | B (cu IME), biblioteca de editare |
| S4 | Sheets: deschide `sheets/formule.ssheet`; cele 197 de rezultate = `formule.asteptat.json` | 1 | A, C, K |
| S5 | Slides: deschide `slides/animatii.sslides`, prezentare pe tot ecranul, pașii la clic = `animatii.asteptat.json` | 1 | J01, E07, F |
| S6 | PDF: deschide un PDF de 10 pagini (îl facem noi când se ajunge aici), desenează pagina 1, caută un cuvânt | 2 | H03 (modul), F15, F16, G21 |
| S7 | Imagini: deschide o poză .png, o ajustare de luminozitate, export .jpg | 2 | F02, F05, F09 |
| S8 | fișierele pe disc: Deschide → Ctrl+S scrie în același fișier; Recente îl redeschide după repornire | 2 | G07–G10, §5 |
| S9 | OCR: o pagină scanată în română devine text | 3 | H05, viteza |
| S10 | Video: export .webm de 10 s; Slides: narație cu microfonul | 3 | I01, I04, I05, I07 |

**Regula de judecată (scrisă înainte de orice rulare cu pagina suitei):** Navigatorul „trece treapta 1 a suitei” când proba dă **98 / 98 obligatorii** și trec **S1–S5**; treapta 2 = în plus S6–S8; treapta 3 = în plus S9–S10. Un scenariu trece doar întreg. Predicția noastră pentru azi: proba 95 / 98 (cele trei lipsă sunt F09, I04, I07); S1–S5 nemăsurabile până la legarea de `web/`.

## 10. Lista de verificare pentru Navigator
- [ ] Rulează `proba-cerinte.html` la fiecare predare; scrie cifra `obligatorii` lângă test262 în `navigator/js/PROGRES.md` (sau unde hotărăște centrul).
- [ ] F09: `toBlob` / `toDataURL` cu `'image/jpeg'` și calitate (0–1); scrierea JPEG poate fi a gazdei.
- [ ] G07–G10 după §5, cu mânerele care trec prin `structuredClone` în IndexedDB.
- [ ] I07 `captureStream` pe canvas și I04 `MediaRecorder` cu `video/webm;codecs=vp8,opus` și `audio/webm;codecs=opus` — după ce se hotărăște cine scrie codificarea.
- [ ] H05: o măsurătoare de viteză WebAssembly (OCR-ul e cel mai greu lucru din suită).
- [ ] §7: proprietățile CSS negăsite după nume — sunt sau nu cunoscute?
- [ ] La legarea de `web/`: scenariile S1–S5, apoi S6–S8.
