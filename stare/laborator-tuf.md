# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-13 08:50 (ora României) · **de:** sesiunea Laborator TUF — `cand-673a` publicat; `std` pasul 2 gata.

## Acum
- **`cand-673a` (`61c14bd`) e publicat** (pasul 1.1).
  - Prima publicare a picat: GitHub a închis încărcarea cu HTTP 408 (~400 MB pe Wi-Fi-ul TUF, ~320 KiB/s).
  - Am reluat-o la 08:43; sumele `SHA256SUMS` și mărimile celor 14 fișiere sunt cele testate.
  - De azi bancul reîncearcă singur o publicare picată (3 încercări, la un minut).
  - Rămâne ciorna `cand-665b` (Draft, nevăzută public, tăiată de repornirea din 11 dec); n-o șterg.
- **Bancul pe TUF merge singur:** `cyber-ci-tuf` (bucla #97), `cyber-candidat.timer` (candidații), nota la roșu pe `main`.
  - Candidați publicați: `cand-656a`, `cand-656b`, `cand-665a`, `cand-668a`, `cand-668b`, `cand-673a`.
- **Pasul 2.2 (C-198):** ciorna laboratorului e în `laborator-tuf/plan-2.2-telecomanda.md`.
  - Conține D1-A (releu prin TUF; A1 = Tailscale Funnel, care cere „da”-ul centrului) și D1-B (port în routerul workstation-ului), cu cifre.
  - Recomandarea: A1 acum, B la vizită ca rezervă. Sesiunea OS completează partea ei.
- **P6-TUF-89 pasul 2 (pasul 4.3 din plan) — gata pe `wip/tuf-std`** (codul `f3430bf`, vârful `0d82b8f` = `main` de azi adus).
  - Ce merge:
    - `Instant` (timpul de la pornire, pasul 10 ms);
    - `SystemTime` (ceasul plăcii, ca UTC);
    - `thread::sleep`;
    - `stdin` (o linie de la tastatură);
    - stiva depășită = page fault curat (golul de 2 MiB al nucleului + sondele de stivă), nucleul merge mai departe.
  - `std-hello` (3 rulări) și `boot` trec în QEMU. Rularea completă pe TUF vine la rând în bucla #97; după ea, PREDAREA aici.
- Pasul 1 `std` (`8d376c1`) și N2 (`03bf0b4c`) așteaptă unirea de la sesiunea OS. Pasul 2 îl conține pe pasul 1, deci se pot uni împreună.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Rularea completă pe `wip/tuf-std` → predarea pașilor 1 + 2 `std`.
2. `std` pașii 3–4: `fs` + `path` (scenariul `fs-seek` cu `std::fs`), apoi firele (`SYS_FUTEX` = sesiunea OS).
3. Editorul pentru cod (4.2), apoi N3a / N3b (JavaScript), în loturi mari.
4. Pagina de telefon (2.6) după D1 ales de Adrian. Wi-Fi pasul 6 doar cu „DA” + firmware-ul Intel.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- Bara navigatorului (`navigator-progres.md`, 32 %), harta uneltelor (`ECOSISTEM.md`).

## De ce are nevoie de la ceilalți
- Sesiunea OS: unirea N2 și a `wip/tuf-std`; partea ei din 2.2; `SYS_FUTEX` la pasul „fire”.
- Centrul: „da” pentru Tailscale Funnel pe TUF, doar dacă se alege D1-A1.

## Blocaje / nevoie de Adrian
- D1 (drumul telecomenzii), Wi-Fi pasul 6 („DA” + firmware), cheia reală de semnare: doar Adrian.
- Atenție la ceas: dacă Windows ține ceasul plăcii pe ora locală, `SystemTime` din `std` e decalat până la SNTP în OS.
