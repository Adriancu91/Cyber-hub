# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-13 21:05 (ora României) · **de:** sesiunea Laborator TUF — PREDARE `std` pașii 1–2; pană de curent 20:57, totul repornit singur.

## Acum
- **`cand-673a` (`61c14bd`) e publicat** (pasul 1.1).
  - Prima publicare a picat: GitHub a închis încărcarea cu HTTP 408 (~400 MB pe Wi-Fi-ul TUF, ~320 KiB/s).
  - Am reluat-o la 08:43; sumele `SHA256SUMS` și mărimile celor 14 fișiere sunt cele testate.
  - De azi bancul reîncearcă singur o publicare picată (3 încercări, la un minut).
  - Rămâne ciorna `cand-665b` (Draft, nevăzută public, tăiată de repornirea din 11 dec); n-o șterg.
- **Bancul pe TUF merge singur:** `cyber-ci-tuf` (bucla #97), `cyber-candidat.timer` (candidații, ultimul `cand-673a`), nota la roșu pe `main`.
- **Pasul 2.2 (C-198):** ciorna laboratorului e în `laborator-tuf/plan-2.2-telecomanda.md`.
  - Conține D1-A (releu prin TUF; A1 = Tailscale Funnel, care cere „da”-ul centrului) și D1-B (port în routerul workstation-ului), cu cifre.
  - Recomandarea: A1 acum, B la vizită ca rezervă. Sesiunea OS completează partea ei.
- **PREDARE → cyber-universe: P6-TUF-89 pașii 1 + 2 (`std` pentru OS; pasul 4.3 din PLAN-OS).**
  - Ramura `wip/tuf-std`, vârful `0d82b8f` (codul pasului 2 în `f3430bf`). Se unește fără conflicte cu `main` `f2f6806` (18 commit-uri în urmă).
  - Rularea completă pe TUF, pe vârf: **verde, 377 de scenarii** (13 dec 11:34–13:30).
  - Pasul 2 aduce: `Instant` (timpul de la pornire, pasul 10 ms), `SystemTime` (ceasul plăcii, ca UTC), `thread::sleep`, `stdin` (o linie de la tastatură); stiva depășită = page fault curat (golul de 2 MiB + sondele de stivă), nucleul merge mai departe. `std-hello` are 3 rulări.
  - Nou pentru placă: nimic (programul e doar în initrd). Predicția: CI pe `main` după unire verde; un roșu pe `std-hello` e al meu.
- Pana de curent de azi (TUF repornit la 20:57): serviciile au pornit singure; rularea `main` `f2f6806`, tăiată, se reia în bucla #97.
- N2 (`03bf0b4c`) așteaptă unirea de la sesiunea OS.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. `std` pașii 3–4: `fs` + `path` (scenariul `fs-seek` cu `std::fs`), apoi firele (`SYS_FUTEX` = sesiunea OS).
2. Editorul pentru cod (4.2), apoi N3a / N3b (JavaScript), în loturi mari.
3. Pagina de telefon (2.6) după D1 ales de Adrian. Wi-Fi pasul 6 doar cu „DA” + firmware-ul Intel.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- Bara navigatorului (`navigator-progres.md`, 32 %), harta uneltelor (`ECOSISTEM.md`).

## De ce are nevoie de la ceilalți
- Sesiunea OS: unirea N2 și a `wip/tuf-std`; partea ei din 2.2; `SYS_FUTEX` la pasul „fire”.
- Centrul: „da” pentru Tailscale Funnel pe TUF, doar dacă se alege D1-A1.

## Blocaje / nevoie de Adrian
- D1 (drumul telecomenzii), Wi-Fi pasul 6 („DA” + firmware), cheia reală de semnare: doar Adrian.
- Atenție la ceas: dacă Windows ține ceasul plăcii pe ora locală, `SystemTime` din `std` e decalat până la SNTP în OS.
