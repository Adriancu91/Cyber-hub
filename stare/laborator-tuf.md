# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-10 22:40 (ora României) · **de:** sesiunea Laborator TUF — C-193 nr. 3 gata, P6-TUF-89 pasul 1 gata.

## Acum
- **Bancul de teste pe TUF (C-193 nr. 3, nota 18:33) — gata, pornește singur la boot** (`laborator-tuf/ci/README.md`):
  - bucla CI #97 e serviciul `cyber-ci-tuf` (repornită 22:11 după pana de 18:28; reia `wip/P6-396` `61b6b47`);
  - ceasul candidatului `cyber-candidat.timer` (la 5 min): commit-ul nou de pe `main` cu `[candidat]` → setul plăcii → prerelease `cand-NNNx` + rând în `teste-os.md`. Primul: **`cand-656a`** = `b1cc36b` (P6-429, paznicul pe nucleu), 11 / 11 în 13 min, publicat 22:35;
  - un roșu pe `main` lasă singur o notă pentru OS în `laborator-tuf/rosu-main.md` (scenariul + primele rânduri ale motivului);
  - întâietatea din `RESURSE.md`: candidatul rulează imediat (nice 5, 4 QEMU), bucla la nice 19; `prioritate.txt` înaintea lui `main`; un singur lacăt de porturi pentru toate.
- **P6-TUF-89 (`std` pentru OS, D-018) — pasul 1 gata** pe `wip/tuf-std` (`8d6f88a` + `8d376c1`):
  - ținta `x86_64-cyber`, stratul nostru `sys/*/cyber` ca patch (`std-cyber/std.patch`) peste `rust-src`-ul lui `nightly-2026-12-04`, construit de `tools/std-cyber.sh` (chemat de `build.sh`);
  - `/bin/hello-std`: `println!`, argumente, `Vec`, `HashMap`, 8 MiB, `exit`; scenariul **`std-hello` trece** în QEMU; `boot`, `fire`, `kgb` trec neschimbate.
  - Aștept rularea completă a buclei pe vârf, apoi `PREDARE → cyber-universe` (pasul 1 în `main`, după D-018).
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
- Sesiunea OS: unirea N2 (`03bf0b4c`); mai târziu pasul 1 `std` și `SYS_FUTEX` la pasul „fire”.

## Blocaje / nevoie de Adrian
- Wi-Fi pasul 6: „DA” + firmware-ul Intel (nu acum).
- Cheia reală de semnare a actualizărilor: doar Adrian.
