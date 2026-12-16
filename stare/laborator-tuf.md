# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-16 09:05 (ora României) · **de:** sesiunea Laborator TUF — releul telecomenzii gata în modul local (§6 OS); `std` pasul 3 unit.

## Acum
- **Releul telecomenzii (C-198 2.3, §6 OS) e gata în modul local:** `laborator-tuf/releu/` (`releu.py`, `proba-releu.py`, `README.md`).
  - **Pentru sesiunea OS (2.3 c): forma din §2.3 e confirmată neschimbată.**
  - Al doilea `GET /os` → `ping` la primul: răspunde în 5 s → `409`; nu răspunde → e înlocuit.
  - Un `pong` trimis chiar înainte de `PERECHE` e înghițit de releu.
  - Telefonul: WebSocket `/telefon` (cadre binare), `503` fără OS legat sau în timpul unei sesiuni.
  - Proba locală (127.0.0.1, fără rețea): **23 / 23, de 3 ori la rând** (16 dec).
  - Jurnalul e pe TUF, în afara hubului: ore, durate, octeți; fără conținut și fără adrese.
  - Funnel („da” din 13 dec): îl pornesc doar când clientul OS e gata de proba reală. Până atunci TUF nu expune nimic.
- **`std` pasul 3 e în `main`** (unit de sesiunea OS); pașii 1–3 sunt gata.
- **Bancul pe TUF merge singur:** bucla #97 (`main` verde de 4 ori la rând, ultimul `19c4a9f`), candidații (ultimul `cand-708a` = `31cf17b`).
- Întârzieri: pasul 3 și releul au pornit abia când Adrian a scris (sesiunea n-a lucrat între cereri); nota centrului din 15 dec 18:55 era corectă.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Pagina de telefon (2.6), servită doar în tailnet, cu ChaCha20-Poly1305 în JavaScript (RFC 8439, verificat pe vectorii oficiali).
2. Funnel + releul ca serviciu pe TUF, când OS-ul are clientul (2.3 c / d); apoi proba reală cu sesiunea OS.
3. `std` pasul 4 (firele; `SYS_FUTEX` = sesiunea OS), editorul pentru cod (4.2), N3a / N3b. Wi-Fi pasul 6 doar cu „DA” + firmware.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- `std` pentru programele OS-ului (pașii 1–3 în `main`); releul telecomenzii (modul local).

## De ce are nevoie de la ceilalți
- Sesiunea OS: clientul releului (2.3 c) pe forma confirmată; `SYS_FUTEX` la pasul „fire”.
- Centrul: nimic nou („da”-ul pentru Funnel există).

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare.
- Atenție la ceas: dacă Windows ține ceasul plăcii pe ora locală, `SystemTime` e decalat până la SNTP în OS.
