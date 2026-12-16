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
- 23 de verificări:
  - 404 / 426 / 503, `101` + `ASTEPT`, ping / pong în ambele sensuri, 409;
  - octeți neschimbați OS ↔ telefon prin TCP (64 KiB + 200 KiB) și prin WebSocket (cadre mascate, 70 000 de octeți);
  - `pong`-ul de dinainte de `PERECHE` înghițit, al doilea telefon refuzat, locul liber după sesiune;
  - OS tăcut înlocuit, OS tăcut închis după timp;
  - jurnalul fără conținut.
- **Rezultat 16 dec 2026, pe TUF: OK, de 3 ori la rând.**

## Pornirea pe TUF (următorii pași; nimic din ei nu e făcut încă)
1. `python3 releu.py`. Implicit: OS pe 127.0.0.1:8470, telefon (WebSocket) pe 127.0.0.1:8471.
2. Tailscale Funnel: un singur port public (443) spre portul OS (8470), deci TLS se termină la Funnel.
   - „Da”-ul există: Adrian, DECIZII 13 dec 21:31, doar pentru portul releului.
   - Îl pornesc când clientul releului din OS (2.3 c) e gata de proba reală. Până atunci TUF nu expune nimic.
3. Pagina telefonului (2.6) se servește doar în tailnet (`tailscale serve`), lângă `/telefon`.
4. Adresele (numele `.ts.net`, porturile publice) nu se scriu în hub sau în repo.

## Fișiere
- `releu.py` — releul.
- `proba-releu.py` — proba locală.
