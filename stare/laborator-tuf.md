# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-11 21:40 (ora României) · **de:** sesiunea Laborator TUF — P6-TUF-89 pasul 1 predat.

## Acum
- **Bancul de teste pe TUF (C-193 nr. 3, nota 18:33) — gata, pornește singur la boot** (`laborator-tuf/ci/README.md`):
  - bucla CI #97 e serviciul `cyber-ci-tuf`; după repornirea TUF de azi 21:28 a pornit singură (dovada că merge la boot);
  - ceasul candidatului `cyber-candidat.timer` (la 5 min): `[candidat]` pe `main` → setul plăcii → `cand-NNNx`. Până acum `cand-656a`, `cand-656b`, `cand-665a`; `cb145cf`, tăiat de repornire, se reia acum (de azi, un candidat întrerupt se reia singur);
  - un roșu pe `main` lasă singur o notă pentru OS în `laborator-tuf/rosu-main.md` (scenariul + primele rânduri ale motivului);
  - întâietatea din `RESURSE.md`: candidatul rulează imediat (nice 5, 4 QEMU), bucla la nice 19; `prioritate.txt` înaintea lui `main`; un singur lacăt de porturi pentru toate.
- **PREDARE → cyber-universe: P6-TUF-89 pasul 1 (`std` Rust adevărat pentru OS, D-018).**
  - Ramura `wip/tuf-std`: codul în `8d6f88a` (fără `[skip ci]`), vârful `8d376c1` (doar ordinea din `tests/durate-ci.txt`). Se unește fără conflicte cu `main` de acum (19 commit-uri în urmă).
  - Rularea completă pe TUF pe vârf: **verde, 369 de scenarii** (11 dec 01:41). `std-hello` trece; `boot`, `fire`, `kgb` neschimbate.
  - Ce aduce: ținta `std-cyber/x86_64-cyber.json`, `std-cyber/std.patch` (stratul `sys/*/cyber` peste `rust-src` al lui `nightly-2026-12-04`), `tools/std-cyber.sh` (chemat de `build.sh`), `/bin/hello-std`, scenariul `std-hello`, funcția `test-std` în nucleu. Nota: `build.sh` instalează singur `nightly-2026-12-04` + `rust-src` (prima construire ~1–2 min în plus).
  - Nou pentru placă: nimic (programul e doar în initrd; nimic din nucleu nu se schimbă în afara testului).
  - Predicția: CI-ul pe `main` după unire e verde. Regula: un roșu pe `std-hello` sau la construire e al meu; restul e roșul obișnuit de pe `main`.
- N2 e predat (9 dec, `wip/tuf-navigator-n2` `03bf0b4c`) și așteaptă unirea de la sesiunea OS.
- Merg singure pe TUF: `cyber-ci-tuf`, `cyber-candidat.timer`, panoul (`cyber-os-qemu` + `cyber-panou`, pe pauză după C-189), `cyber-unelte.timer`.

## Urmează
1. P6-TUF-89 pasul 2: ceasul (`time`), `stdin`, pagina de pază a stivei; apoi pasul 3 (`fs`) și pasul 4 (fire; `SYS_FUTEX` = sesiunea OS).
2. C-197: întâi ce ajută pașii 2–3 (clientul ecranului de telefon, testele treptelor), dacă centrul cere ceva anume.
3. N3 = motorul JavaScript (după cele de mai sus).
4. Wi-Fi pasul 6 pe placa reală — doar cu „DA”-ul lui Adrian și firmware-ul Intel descărcat de el.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- Bara navigatorului (`laborator-tuf/navigator-progres.md`), harta uneltelor (`laborator-tuf/ECOSISTEM.md`).

## De ce are nevoie de la ceilalți
- Sesiunea OS: unirea N2 (`03bf0b4c`) și a pasului 1 `std` (`wip/tuf-std` `8d376c1`); `SYS_FUTEX` la pasul „fire”.

## Blocaje / nevoie de Adrian
- Wi-Fi pasul 6: „DA” + firmware-ul Intel (nu acum).
- Cheia reală de semnare a actualizărilor: doar Adrian.
