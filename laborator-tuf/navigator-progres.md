# #98 — Bara de progres a navigatorului (măsurată, nu estimată)

Arată cât de aproape e navigatorul nostru de un navigator complet de azi. Măsurătoarea se face pe `wip/tuf-navigator-n2`
(N1 și V2 sunt deja în `main`). Cifra vine **doar din teste trecute**. Se calculează cu
`python3 tools/navigator-progres.py <copie WPT>`, din repo-ul OS.

## Ultima măsurătoare (8 dec 2026, lotul 131, commit `c74f3495`)

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

| Grupă | Pondere | Procent | Sursa cifrei |
|---|---|---|---|
| HTML (parserul) | 8 | 100,0 % | html5lib: tokenizator 7027 / 7032, arbore 3549 / 3549 = 10576 / 10581 |
| CSS: așezare, flex / grid, animații | 22 | 55,6 % | WPT: așezare (CSS 2 și modulele de bază) 9055 / 14870 (pondere 60); flex / grid 2020 / 4025 (pondere 25); animații, tranziții, transformări 528 / 1214 (pondere 15) |
| JavaScript (ECMAScript) | 22 | 0,0 % | test262 nerulat: nu există încă motor JavaScript (treapta N3) |
| DOM / API-uri web: fetch, stocare, cookie-uri, WebSocket, workers | 12 | 0,1 % | WPT dom, fetch, webstorage, websockets, workers, cookies: 1 / 1897 (aproape toate cer JavaScript) |
| Media: imagini, audio, video | 6 | 53,3 % | listă de funcții: 8 / 15 cu test automat |
| SVG / canvas | 6 | 0,0 % | listă de funcții: 0 / 4 cu test automat |
| Rețea / TLS / HTTP | 7 | 36,4 % | listă de funcții: 4 / 11 cu test automat |
| Securitate: izolare, same-origin, CSP | 8 | 25,0 % | listă de funcții: 2 / 8 cu test automat |
| Interfață: file, istoric, descărcări, căutare, zoom, imprimare | 6 | 66,7 % | listă de funcții: 8 / 12 cu test automat |
| Accesibilitate, extensii / adblock, unelte de dezvoltator | 3 | 0,0 % | listă de funcții: 0 / 4 cu test automat |

WPT la commit-ul 77889c948cfa; testele care cer JavaScript, SVG, canvas, iframe contează ca picate.

Mersul barei: 7 dec 23,9 % → 8 dec 32,0 %. (23 dec, P6-TUF-125 pe `wip/tuf-nav-retea`: patru rânduri noi la „Rețea / TLS / HTTP”, cu testul lor — grupa trece de la 4 / 11 la 8 / 11 la următoarea măsurătoare. 24 dec, P6-TUF-129 pe `wip/tuf-nav-cauta` (`c2d127a`): istoricul întreg, căutarea în pagină și zoomul, cu testul QEMU `navigator-cauta` — „Interfață” trece de la 8 / 12 la 11 / 12 la următoarea măsurătoare; rămâne imprimarea.) Tot câștigul e la CSS (19,1 % → 55,6 %): WPT așezare 3279 → 9055, flex / grid 731 → 2020, animații 106 → 528. Loturile 93–131 sunt în `docs/plans/P6-TUF-93.md` din repo-ul OS.

## Regulile (fixate o dată, 7 dec 2026)
- **Grupele și ponderile** (total 100): HTML (parserul) 8, CSS: așezare, flex / grid, animații 22, JavaScript (ECMAScript) 22, DOM / API-uri web: fetch, stocare, cookie-uri, WebSocket, workers 12, Media: imagini, audio, video 6, SVG / canvas 6, Rețea / TLS / HTTP 7, Securitate: izolare, same-origin, CSP 8, Interfață: file, istoric, descărcări, căutare, zoom, imprimare 6, Accesibilitate, extensii / adblock, unelte de dezvoltator 3.
- **Teste publice, unde există:**
  - HTML: html5lib-tests (tokenizatorul și arborele; testele sărite contează ca picate);
  - JavaScript: test262. Contează 0 până există motorul (N3);
  - CSS și DOM: web-platform-tests (WPT, licență BSD 3-clause), pe dosare fixe, la commit-ul `77889c948cfa`.
    - CSS are trei părți cu pondere fixă: așezare 60, flex / grid 25, animații / tranziții / transformări 15.
    - DOM / API-uri: `dom, fetch, webstorage, websockets, workers, cookies`.
- **Cum se numără WPT** (`web/examples/wpt.rs`):
  - fiecare test „reftest” și pagina lui de referință se desenează de motorul nostru în 800 x 600 pixeli și se compară
    (cu toleranța `fuzzy` a testului).
  - Contează ca **picate**:
    - testele care cer JavaScript (testharness.js, `.any.js`);
    - testele cu elemente pe care nu le desenăm deloc (SVG, MathML, canvas, video, iframe, object);
    - cele în care ambele imagini sunt goale;
    - cele la care motorul cade.
  - Imaginile din teste se decodează cu decodoarele noastre.
- **Liste de funcții, unde nu există teste publice:** o funcție contează doar dacă are test automat. Testul e scris
  în dreptul ei, iar scriptul verifică dacă există. Lista e fixă. Se schimbă doar dovada, când o funcție primește
  testul ei.
- **Media: imagini, audio, video:** PNG (și întrețesut Adam7) ✓ (tools/imagini-host/tests/png.rs); JPEG secvențial ✓ (tools/imagini-host/tests/jpeg.rs); JPEG progresiv ✓ (tools/imagini-host/tests/jpeg.rs); GIF (primul cadru, transparență) ✓ (tools/imagini-host/tests/gif.rs); GIF animat (toate cadrele) ✗; WebP fără pierderi ✓ (tools/imagini-host/tests/webp.rs); WebP cu pierderi ✓ (tools/imagini-host/tests/webp.rs); WebP animat ✗; AVIF ✗; BMP ✓ (imagini); ICO (iconițele site-urilor) ✗; imaginile la locul lor în pagină ✓ (navigator-n1); <picture> / srcset ✗; <audio> ✗; <video> ✗.
- **SVG / canvas:** SVG în pagină ✗; SVG ca imagine ✗; canvas 2D ✗; WebGL ✗.
- **Rețea / TLS / HTTP:** HTTP/1.1 (GET) ✓ (web); redirecționări ✓ (web); HTTPS cu TLS 1.3 ✓ (https-real); certificatul verificat (refuzat altfel) ✓ (navigator); TLS 1.2 (site-uri mai vechi) ✓ (navigator-retea); HTTP/2 ✓ (navigator-retea); HTTP/3 ✗; compresie (gzip / br) ✓ (navigator-retea); cookie-uri ✗; cache HTTP ✓ (navigator-retea); IPv6 ✗.
- **Securitate: izolare, same-origin, CSP:** doar HTTPS verificat, fără „continuă oricum” ✓ (navigator); descărcările marcate „de pe internet”, nepornite ✓ (navigator); fiecare filă în procesul ei ✗; same-origin ✗; CSP ✗; HSTS ✗; blocarea conținutului mixt ✗; iframe sandbox ✗.
- **Interfață: file, istoric, descărcări, căutare, zoom, imprimare:** bara de adrese ✓ (navigator); legături (clic, tastatură) ✓ (navigator-n1); înapoi / înainte ✓ (navigator); file ✓ (navigator-public); semne de carte ✓ (navigator); descărcări ✓ (navigator); formulare GET ✓ (navigator); formulare POST ✓ (web); istoric (lista paginilor vizitate) ✗; căutare în pagină ✗; zoom ✗; imprimare ✗.
- **Accesibilitate, extensii / adblock, unelte de dezvoltator:** cititor de ecran / arborele de accesibilitate ✗; blocarea reclamelor / urmăririi ✗; extensii ✗; unelte de dezvoltator ✗.
- **Fără umflare:**
  - o grupă netestată = 0 %;
  - procentul crește doar din teste trecute;
  - dacă lista sau ponderile se schimbă, motivul se scrie aici.

## Ce trebuie știut despre cifre
- **WPT CSS** compară desenul nostru al testului cu desenul nostru al referinței. Un test trece și când o funcție lipsă
  nu schimbă imaginea. Exemplu: un grid cu un singur element arată ca un bloc obișnuit. Așa numără și WPT în
  navigatoarele mari.
- **Fontul Ahem** (multe teste CSS îl cer prin `@font-face`) nu e încă suportat. Acele teste pică până vin fonturile
  web.
- **Python docs și blogul Rust se deschid** în sistem (scenariul `navigator-public`). **Wikipedia nu se încarcă în
  QEMU** (rămâne „se încarcă” peste 60 s), deci e notată ca problemă deschisă la pasul 7.
