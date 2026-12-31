# De unde vine fiecare bucată

Tot codul din `telecomanda/` e scris de la zero de sesiunea `telecomanda`. Fără cod copiat sau tradus, fără biblioteci aduse.

| Bucata | Pe ce se sprijină |
|---|---|
| Plicul și cadrul `CEC2` | forma noastră, citită din `laborator-tuf/releu/pagina/ecran.js` (codul Laboratorului); aici doar se numără octeții `CEC2`, pentru comparație |
| Cadrul `CEC3`, jetoanele, căutarea derulării | gândite aici. Ideile de bază (doar ce s-a schimbat, serii, paletă, copierea unei zone mutate) sunt vechi și publice |
| Locul în tabela de culori | înmulțirea cu 2^32 / raportul de aur (metodă de manual) |
| Suma ecranului | FNV-1a pe 64 de biți (algoritm public), aceeași ca la `verifica` de azi |
| Numele tastelor | W3C, „UI Events KeyboardEvent code Values” |
| Ecranele de probă | făcute de program; „literele” sunt forme inventate, nu un font |
| Pagina, partea 1 (criptarea) | `laborator-tuf/releu/pagina/cripto.js` (codul Laboratorului), octet cu octet |
| Pagina, partea 2 (sesiunea) | salutul, cheile și recordurile: după `laborator-tuf/releu/pagina/ecran.js`; decodorul `CEC3`: după `codec/src/` de aici |
| Pagina, partea 3 (butoanele) | pornită de la `index.html` și `pagina.js` ale Laboratorului; W3C „Pointer Events”, „UI Events”, HTML (canvas) |
| Antetul paginii (semnul scriptului) | W3C „Content Security Policy Level 3” |
| Criptarea OS-ului de probă | FIPS 180-4, RFC 2104, RFC 5869, RFC 7748, RFC 8439; verificată pe exemplele lor |
| Cititorul rândurilor (`intrari/`) | după `PROTOCOL.md` §4, de aici; așezarea tastaturii americane = numele din W3C „UI Events code” |
| Pagina, mouse-ul și tastele (T2) | W3C „Pointer Events” (butoane apăsate împreună, urmărirea în afara imaginii), „UI Events” (`code`, `key`, AltGraph, rotița), HTML (`beforeunload`), WICG „Keyboard Lock” |
| Pagina, degetele (T3) | W3C „Pointer Events” (`touch-action`, primul deget, gestul luat de sistem), „CSSOM View” (`visualViewport`), „Vibration API”; gesturile sunt cele obișnuite, socotite aici |
| Pagina, tastatura telefonului (T3) | W3C „UI Events” (compunerea textului), „Input Events”; deosebirea dintre textul vechi și cel nou, scrisă aici |
| Textul copiat și fișierele (`schimb/` și pagina, T4) | după `PROTOCOL.md` §10, gândit aici; RFC 4648 §4 (base64), FNV-1a pe 64 de biți; W3C „Clipboard API and events”, „File API”, HTML (`download`, tragerea fișierelor) |
| Mărimea cadrelor după legătură (T4) | gândită aici; ideea (se măsoară cât stă un mesaj la rând, față de legătura goală) e veche și publică, de exemplu RFC 6817 |
| Pictograma și descrierea aplicației (T5) | W3C „Web Application Manifest” (și `maskable`), HTML (`link rel=icon`); desenul e făcut aici de `pagina/pictograma.py`; PNG: ISO/IEC 15948, DEFLATE din Python |
| Ecranul care nu se stinge cât privești (T5) | W3C „Screen Wake Lock API” |
| Semnul de viață al unei file ascunse (T1-b) | HTML „Web workers”; W3C „Page Visibility”, „Content Security Policy Level 3” (`worker-src`) |
| Textul lung, bucată cu bucată (T1-b) | după `PROTOCOL.md` §4, gândit aici |
| Lista legărilor (`legari/`, T5) | după `PROTOCOL.md` §11, gândită aici; semnele ascunse: Unicode, proprietatea Default_Ignorable_Code_Point |
| Plafonul cât lucrează placa (`plafon/`, T6) | după `PROTOCOL.md` §12, gândit aici; pragul și blocurile de câte 50 de pași pornesc de la regula C-198 2.4 (Cyber-GPU, în hub); mediana pe feluri de pași: statistică de manual |
| Contrastul marginii (proba T1-f) | W3C „WCAG 2.2”: formula contrastului și pragul de 3 la 1 pentru lucruri care nu sunt text; capturile sunt ale OS-ului nostru (`rezultate/2026-12-28-infatisare/`) |
| Proba cu telefonul imitat | protocolul de depanare al navigatorului (degete, compunere), doar pentru probă |
| Proba cu taste adevărate | extensia XTEST a ecranului X11 (biblioteca din sistem, doar pentru probă) |
| Propunerea de împerechere (`IMPERECHERE.md`) | gândită aici; HMAC: RFC 2104, HKDF: RFC 5869; pătratul de scanat: ISO/IEC 18004 (doar mărimile, socotite); purtarea iPhone-ului: paginile WebKit numite acolo |
| Împerecherea (`imperechere/` și pagina, oprită) | după `IMPERECHERE.md` și `PROTOCOL.md` §13, de aici; PBKDF2: RFC 8018, HKDF: RFC 5869, HMAC: RFC 2104 (funcția o dă OS-ul); alfabetul fără litere care se încurcă: idee veche și publică |
| Codul de control (`cod/`, idee parcată; scos din pagină pe 25 dec) | după `cod/README.md`, gândit aici; PBKDF2: RFC 8018, HMAC: RFC 2104 (funcția o dă OS-ul); suma din probă, socotită separat cu biblioteca limbajului Python |
| Controlul cu avertizare (`avertizare/` și pagina) | după `CONTROL-CU-AVERTIZARE.md` și `PROTOCOL.md` §14, gândite aici; fereastra: elementul `dialog` din HTML; „ține apăsat ca să confirmi”: idee veche și publică |
| Pătratul de scanat (`imperechere/src/qr.rs`) | ISO/IEC 18004, scris de la zero după standard (mărimile 1–9, nivelul M); corecția Reed–Solomon: matematică de manual |
| Citirea pătratului în probă | un pachet Python străin, instalat doar pentru `proba_patrat.py`; nu face parte din proiect |
| Proba cu OS-ul din QEMU (T1-g) | poza ecranului: formatul PPM al monitorului QEMU (netpbm, descriere publică); cifrele parolei: litera OS-ului nostru (`kernel/src/gfx/font.rs`), citită la rulare; QEMU și OVMF, instalate doar pentru probă |
| Proba telefonului cu OS-ul din QEMU (T3-b) | la fel ca T1-g; culoarea butonului „×”: codul OS-ului nostru (`kernel/src/ui/server.rs`); modelul mic de probă: al OS-ului (`tests/kronos/`), citit la rulare, nu e copiat aici |
| Fereastra trasă (T1-h) | gândită aici, după `PROTOCOL.md` §3 (mutările) și codul OS-ului nostru (`kernel/src/ui/server.rs`) |
| Textul derulat lângă și sub o fereastră trasă (T1-i) | gândit aici, după `PROTOCOL.md` §3.2; că trebuie căutat și în cadrele cu mutări a observat `e25-revizie-os` (RO80-1, în hub); codul OS-ului pentru același lucru n-a fost citit |
| Proba rotiței (T2-g) | evenimentul `wheel`: W3C, „UI Events”; treapta de 120: aceeași ca în `PROTOCOL.md` §4 |
