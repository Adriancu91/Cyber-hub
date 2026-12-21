# Releul telecomenzii — partea TUF (C-198 2.3, rândul 2 al cozii laboratorului)

**Scris de:** laboratorul TUF, 16 dec 2026. Răspunde la §6 din `integrare/cyber-universe/C-198_2.2_telecomanda_os.md`
(cererea sesiunii OS). Cod scris de la zero, doar biblioteca standard Python. Standarde: RFC 7230 §6.7 (`Upgrade`)
și RFC 6455 (WebSocket).

## Ce face
- OS-ul sună releul și așteaptă. Telefonul lui Adrian intră din pagina din tailnet (pasul 2.6).
- Din clipa aceea releul doar trece octeții în ambele sensuri.
- Ecranul rămâne criptat de la un capăt la altul (CYBER-ECRAN): releul nu ține nicio cheie și nu citește ce trece.

## Forma, confirmată pentru sesiunea OS (2.3 c)
Partea OS-ului e exact ca în §2.3 al notei OS.
- `GET /os` + `Upgrade: cyber-releu/1` + `Connection: Upgrade` → `101 Switching Protocols`, apoi `ASTEPT`.
- Ping-urile:
  - releul trimite `ping` la 25 s; OS-ul răspunde `pong`;
  - un `ping` de la OS primește `pong`;
  - fără `pong` în 20 s, legătura e închisă (OS-ul sună din nou).
- Telefonul intră → `PERECHE`. După `PERECHE`, doar octeți.
  - Un `pong` / `ping` trimis de OS chiar înainte să citească `PERECHE` e înghițit de releu, deci nu ajunge la telefon.
  - Dacă OS-ul trimite altceva între ultimul rând și `PERECHE`, trece la telefon.
- **Un singur loc de OS.** Hotărârea laboratorului (întrebarea din §2.3), la un al doilea `GET /os`:
  - releul îi trimite primului un `ping`;
  - dacă primul răspunde în 5 s, cel nou primește `409 Conflict`;
  - dacă nu răspunde, primul e închis și cel nou ia locul.
  - În timpul unei sesiuni, orice `GET /os` nou primește `409`.
- Alte cereri:
  - `GET /os` fără `Upgrade` → `426`;
  - orice altă cale → `404`.
- Partea telefonului:
  - WebSocket la `/telefon`, cu cadre binare = octeții sesiunii; pagina 2.6 o folosește.
  - Fără OS legat, sau cu o sesiune în curs → `503`.
  - Pentru probe există și TCP simplu (`--telefon-tcp`).
- Sesiunea se termină când oricare capăt închide; releul îl închide și pe celălalt, iar OS-ul sună din nou.

## Jurnalul (pe TUF, `~/releu/jurnal.txt`, în afara hubului)
- Fiecare `GET /os` (legat / 409 / 404 / 426 / înlocuit / căzut) și fiecare telefon (legat / refuzat).
- Pentru fiecare: ora, durata și octeții în fiecare sens.
- Niciodată conținut și niciodată adrese.

## Proba locală (fără rețea)
- Comanda: `python3 laborator-tuf/releu/proba-releu.py`.
  - Pornește releul pe 127.0.0.1 cu ceasuri scurte, plus un OS și telefoane simulate.
- 26 de verificări (din 16 dec și `Sec-WebSocket-Accept`, pe care un navigator îl verifică; GUID-ul greșit din prima
  variantă a fost găsit de pagina reală și reparat):
  - 404 / 426 / 503, `101` + `ASTEPT`, ping / pong în ambele sensuri, 409;
  - octeți neschimbați OS ↔ telefon prin TCP (64 KiB + 200 KiB) și prin WebSocket (cadre mascate, 70 000 de octeți);
  - `pong`-ul de dinainte de `PERECHE` înghițit, al doilea telefon refuzat, locul liber după sesiune;
  - OS tăcut înlocuit, OS tăcut închis după timp;
  - jurnalul fără conținut.
- **Rezultat 16 dec 2026, pe TUF: OK, de 3 ori la rând; după repararea GUID-ului, OK de încă 2 ori.**

## Pagina de telefon (pasul 2.6, laboratorul, 16 dec 2026)
**Cod scris de la zero.** Nu e copiată nicio bibliotecă JavaScript. Sursele de inspirație sunt doar standardele:
- FIPS 180-4 (SHA-256);
- RFC 2104 / RFC 5869 (HMAC, HKDF);
- RFC 7748 (X25519);
- RFC 8439 (ChaCha20-Poly1305);
- RFC 6455 (WebSocket);
- protocolul OS-ului din `kernel/src/net/telecomanda.rs` și `remote_crypto.rs`.

Fișierele, în `pagina/`:
- `cripto.js`:
  - SHA-256, HMAC, HKDF, X25519, ChaCha20, Poly1305 și AEAD;
  - fără WebCrypto, ca să meargă și pe o adresă `http://` din tailnet.
- `ecran.js`: protocolul CYBER-ECRAN, adică salutul, cheile, recordurile, mesajele, cadrele CEC1 / CEC2 și hash-ul ecranului.
- `index.html` + `pagina.js` (pagina pentru Adrian):
  - **cheia** se scrie o dată. Rămâne doar în telefon; la cerere, „ține minte” o păstrează în telefon;
  - **ecranul** OS-ului e pe toată lățimea; o **atingere** pe el trimite `atingere x y`;
  - **tastatura**: un câmp de text, butoane pentru taste (Enter, ⌫, Tab, Esc, săgeți, Home / End, Del, F1) și tastele unei tastaturi fizice;
  - **butoanele**: Cere control (apoi parola), Doar vedere, Verifică, Închide;
  - **Oprește antrenarea** se trimite doar după un **cod de confirmare** de 4 cifre, scris de mână.
  - (17 dec) **Starea** trimite `stare` (OS-ul răspunde cu un rând: de cât merge, versiunea, temperatura, ce face placa).
    **Repornește** trimite `reporneste`, tot după un cod de confirmare (OS-ul o face doar cu control și placa liberă).
    La `TXT REPORNESC` pagina răspunde singură `gata` (în `ecran.js`), deci OS-ul repornește imediat, nu după 5 s (P6-509).
- Releul servește pagina pe portul telefonului (doar în tailnet, niciodată prin Funnel):
  - o listă fixă de fișiere; orice altceva → 404;
  - fără cache, fără rame, cu CSP (scripturi doar de pe aceeași adresă).

**Probele (16 dec 2026, pe TUF):**
- `python3 proba-pagina.py`: Firefox headless și un OS de probă. **OK.**
  - vectorii oficiali, plus cei comuni cu `tools/telecomanda-client.py`;
  - o sesiune întreagă prin WebSocket-ul releului (cadru CEC2, `atingere`, `text` cu diacritice, `verifica` → copie identică);
  - cheia greșită refuzată;
  - (17 dec) repornirea: la `TXT REPORNESC` pagina trimite `gata` sub o secundă.
- `./proba-pagina-os.sh`: **OS-ul real** în QEMU. **OK.**
  - build-ul normal, cu telecomanda pornită de lista automată;
  - pagina în Firefox se leagă prin releu, primește ecranul 1280×800 și îl verifică: copie identică cu ecranul OS-ului (de 2 ori).
- Proba de mână în navigatorul aplicației, pe mărime de telefon (375×812), cu OS-ul real:
  - ecranul se vede; „Verifică” → identic;
  - „Cere control” → OS-ul cere parola de pe ecranul lui și ascunde ecranul cât parola e afișată;
  - o atingere fără control → refuzată de OS.
- Viteza: 256 KiB de recorduri se deschid în ~16 ms în Chromium (~40 ms în Firefox headless).
  Asta e mult peste ce poate urca TUF (~320 KiB/s).

**Ce nu face încă pagina:**
- **fișierele** (`primeste` / `trimite`) merg doar cu `tools/telecomanda-client.py`;
- repornirea nu e încă probată cu OS-ul real din pagină (cere control, deci parola de pe ecranul OS-ului).

## Pornirea pe TUF (făcută 16 dec 2026, de laborator)
**Funnel: PORNIT** din 16 dec 2026, ~11:27, după proba locală verde și cu clientul OS gata (P6-491 / P6-492 în `main`).
- **Releul e serviciu** al utilizatorului pe TUF: `releu-telecomanda.service` (copia din acest dosar, în `~/.config/systemd/user/`).
  - Ascultă doar pe 127.0.0.1: portul OS-ului 8470, portul telefonului 8471. Pornește singur și la repornirea TUF.
- **Funnel (internet): un singur port public (443) → doar portul OS-ului (8470).** TLS se termină la Tailscale.
  - Acolo răspunde doar `GET /os` cu `Upgrade`; orice altceva primește 404 / 426.
  - Din primele minute vin cereri de la roboții din internet, toate refuzate cu 404 (le vezi în jurnal; e normal).
- **Pagina de telefon: doar în tailnet** (`tailscale serve`, portul 8443 → 8471). Din internet portul nu răspunde (verificat).
- Adresele (numele `.ts.net`, IP-urile) nu se scriu în hub sau în repo. Numele releului ajunge la OS doar prin
  `telecomanda.releu` pe stick, pus de centru.

**Cum se oprește** (pe TUF):
- doar drumul public: `sudo tailscale funnel --https=443 off`;
- pagina din tailnet: `sudo tailscale serve --https=8443 off`;
- releul: `systemctl --user disable --now releu-telecomanda`.

**Probele drumului real (16 dec 2026, pe TUF):**
- Prin internet, pe adresa publică: `/os` fără `Upgrade` → 426, altă cale → 404, `GET /os` + `Upgrade` → `101`, `ASTEPT`,
  apoi `ping` → `pong`. Portul paginii nu se vede din internet.
- `./proba-releu-real.sh`: build-ul normal al OS-ului în QEMU, cu `telecomanda.releu` = numele TUF pe stick.
  OS-ul sună **singur** releul la pornire: TLS cu certificatul verificat.
  Pagina din Firefox intră din tailnet (`https://…:8443`): `PERECHE`, ecranul 1280×800, iar „verifica” dă o copie identică. **OK.**
  - În QEMU, pe TUF, numele se rezolvă prin tailnet; drumul public l-am probat separat (mai sus).
  - Reparat în `pagina/proba.js`: proba scria `ws://` fix, deci pe `https://` navigatorul o bloca.
    Pagina lui Adrian (`pagina.js`) alegea deja `wss://`.

**De știut (risc mic, de hotărât de centru / OS):** oricine din internet poate ocupa locul OS-ului la releu.
Nu poate vedea nimic (nu are cheia, iar pagina îl respinge), dar îl poate ține ocupat, cât răspunde la `ping`.
Leac posibil: o cale secretă (`GET /os/<semn>`), cu semnul scris în `telecomanda.releu`. Cere o schimbare mică în OS
și una în releu.

## Puntea Claude ↔ OS (C-202, P6-TUF-119, 20 dec 2026)
Scrisă de la zero, după specificațiile publice: RFC 6749, 7591, 7636, 8414, 8707, 9728, pagina de autorizare MCP
(2025-11-25) și pagina Claude despre autentificarea conectorilor (citită 20 dec). Codul: `punte.py`; proba: `proba-punte.py`.
**Oprită implicit:** pornește doar cu `--punte-cheie`, `--punte-public` și `--punte-acord`, date la pornire. Adresele nu se scriu în hub.
- **Legătura cu OS-ul** (`GET /punte`, forma din `integrare/cyber-universe/C-202_legatura_releu.md`):
  - locul se dă doar după dovada cheii; o legătură fără dovadă se închide după 15 s și nu dă afară OS-ul legat;
  - un al doilea OS primește `409` cât primul răspunde (sau lucrează la o cerere); unul mort e înlocuit;
  - `RELEU` se trimite abia după ce locul e al noului OS;
  - o cerere odată; o cerere lungă nu e tăiată de ping; o cerere căzută la mijloc primește `502` și nu se retrimite.
- **Cine intră: OAuth 2.1** (claude.ai are doar câmpul „Server URL”):
  - `POST /mcp` fără token → `401` cu `WWW-Authenticate: Bearer resource_metadata=…/.well-known/oauth-protected-resource/mcp`;
  - metadatele resursei și ale serverului (`/.well-known/oauth-protected-resource[/mcp]`, `/.well-known/oauth-authorization-server`);
  - `/register`: doar clienți publici și doar adresa de întoarcere `https://claude.ai/api/mcp/auth_callback` (altele, cu `--punte-intoarcere`);
  - **pagina de „da” (`/authorize`) e doar pe portul telefonului, în tailnet**: din internet nimeni nu poate spune „da”;
  - PKCE S256 obligatoriu; codul ține 60 s și merge o singură dată; tokenul de acces ține 1 h, cel de reînnoire 30 de zile și se schimbă la fiecare folosire;
  - tokenul e legat de adresa `/mcp` (RFC 8707); în fișierul de stare (`~/releu/punte-oauth.json`, drepturi 600) stau doar amprentele SHA-256.
- **Spre OS trec** doar `Content-Type`, `Accept`, `Origin`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`. Nu trec `Authorization` și `Cookie`.
  Corpul are cel mult 1 MiB (`413`). Fără OS legat: `503`.
- **Jurnalul:** ora, numele uneltei (antetul `Mcp-Name`), starea, octeții. Niciodată corpul, cheia sau un token.
- Proba (`python3 laborator-tuf/releu/proba-punte.py`, 20 dec): **48 / 48**. Releul vechi (`proba-releu.py`) și pagina (`proba-pagina.py`) trec la fel.
- Proba împreună (`python3 laborator-tuf/releu/proba-impreuna.py [--mcp-method] [--cu-semn]`, 21 dec): **28 / 28** cu OS-ul adevărat în QEMU (`punte-tine`, `8cab6ee`; pe `7be2071`: 27 / 27, fără `--mcp-method`; pe `f3a70576` cu `--cu-semn`: 28 / 28).
- **Urmează:** releul de pe TUF pornit cu puntea și conectorul legat
  din claude.ai de Adrian — doar unelte de citire la început.

## Fișiere
- `releu.py` — releul. Cu `--semn <fișier>` (P6-567, 21 dec): doar `GET /os/<semn>` ia locul OS-ului; `/os` simplu și orice alt semn primesc 404, ca un străin.
- `punte.py`, `proba-punte.py` — puntea Claude ↔ OS (C-202) și proba ei.
- `proba-impreuna.py` — proba împreună: releul + TLS de probă + OS-ul adevărat în QEMU (`punte-tine`) + claude.ai de probă (`--repo`, după `tools/build.sh`).
- `proba-releu.py` — proba locală a releului.
- `pagina/` — pagina de telefon (2.6).
- `proba-pagina.py`, `proba-pagina-os.sh` — probele paginii (Firefox headless; a doua cu OS-ul real în QEMU).
- `proba-releu-real.sh` — drumul real: serviciul de pe TUF + Tailscale, OS-ul în QEMU sună singur, pagina din tailnet.
- `releu-telecomanda.service` — releul ca serviciu al utilizatorului pe TUF.
