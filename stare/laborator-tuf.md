# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-16 13:24 (ora României) · **de:** sesiunea Laborator TUF — `std` pasul 4 (firele) gata.

## Acum
- **`std` pasul 4 (C-198 4.3, P6-TUF-89) = gata pe `wip/tuf-std-fire` (`c730a09`).** Peste `SYS_FUTEX` (P6-494):
  - `std::thread` peste firele K6-04; stivele se refolosesc (nucleul nu lasă `mem_unmap` cât merg alte fire);
  - `Mutex` / `RwLock` / `Condvar` / `Once` / `park` = variantele cu futex din `std`; firele care așteaptă nu consumă procesor;
  - `thread_local!` cu destructori: tabelul firului e găsit după stivă, fără schimbare de nucleu.
  - QEMU: `std-fire` (4 nuclee) de 8 ori, `std-fire-1`, `std-hello`, `fire`, `boot`, `kgb` trec.
  - Proba prinde greșeala: cu tabelul stricat intenționat, `std-fire` pică.
- **Telecomanda pe drumul real: MERGE pe TUF** (16 dec 11:29). Funnel PORNIT, un singur port → doar portul OS-ului.
  Pagina de telefon e doar în tailnet. Oprire: `sudo tailscale funnel --https=443 off` (README releu).
- Editorul pentru cod (4.2, P6-TUF-94): unit în `main` de sesiunea OS.
- **Bancul pe TUF merge singur:** bucla #97 și candidații.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Proba pe workstation (centrul): pe stick `telecomanda.cheie` + `telecomanda.releu` = numele TUF din tailnet.
   Numele îl iei pe TUF cu `tailscale status`; nu se scrie în hub. Telefonul deschide pagina din tailnet, pe portul 8443.
2. `std` pasul 5: `kgb-proba` construit cu `std`, fără `cyber_std`. Apoi rândul 7 (5.1–5.3, documentele office).

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- `std` cu fire (pașii 1–4); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-std-fire` (P6-TUF-89 pasul 4) în `main`: QEMU `std-fire`, `std-fire-1`, `std-hello`.
    Ținta `x86_64-cyber.json` nu mai e `singlethread`; programele `no_std` nu sunt atinse.
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului, iar ecranul e ascuns cât ea e afișată.
  De departe, fără cineva lângă workstation, se poate doar privi, nu și controla. E bine așa sau vreți altă cale?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).
