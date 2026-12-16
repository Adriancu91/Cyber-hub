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
- Releul servește pagina pe portul telefonului (doar în tailnet, niciodată prin Funnel):
  - o listă fixă de fișiere; orice altceva → 404;
  - fără cache, fără rame, cu CSP (scripturi doar de pe aceeași adresă).

**Probele (16 dec 2026, pe TUF):**
- `python3 proba-pagina.py`: Firefox headless și un OS de probă. **OK.**
  - vectorii oficiali, plus cei comuni cu `tools/telecomanda-client.py`;
  - o sesiune întreagă prin WebSocket-ul releului (cadru CEC2, `atingere`, `text` cu diacritice, `verifica` → copie identică);
  - cheia greșită refuzată.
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
- **butoanele „stare” și „repornește”** din coadă: OS-ul nu are încă comenzi pentru ele în telecomandă (cerere către sesiunea OS).

## Pornirea pe TUF (următorii pași; nimic din ei nu e făcut încă)
1. `python3 releu.py`. Implicit: OS pe 127.0.0.1:8470, telefon (WebSocket) pe 127.0.0.1:8471.
2. Tailscale Funnel: un singur port public (443) spre portul OS (8470), deci TLS se termină la Funnel.
   - „Da”-ul există: Adrian, DECIZII 13 dec 21:31, doar pentru portul releului.
   - Îl pornesc când clientul releului din OS (2.3 c) e gata de proba reală. Până atunci TUF nu expune nimic.
3. Pagina telefonului (2.6) se servește doar în tailnet (`tailscale serve`), lângă `/telefon`.
4. Adresele (numele `.ts.net`, porturile publice) nu se scriu în hub sau în repo.

## Fișiere
- `releu.py` — releul.
- `proba-releu.py` — proba locală a releului.
- `pagina/` — pagina de telefon (2.6).
- `proba-pagina.py`, `proba-pagina-os.sh` — probele paginii (Firefox headless; a doua cu OS-ul real în QEMU).
