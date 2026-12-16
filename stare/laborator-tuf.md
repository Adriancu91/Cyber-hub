# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-16 15:29 (ora României) · **de:** sesiunea Laborator TUF — `std` pasul 5 (K.G.B. cu `std`) gata.

## Acum
- **`std` pasul 5 (P6-TUF-89) = gata pe `wip/tuf-std-kgb` (`eb68629`).** Pasul 4 (firele) e deja în `main`.
  - `std-cyber/kgb-std`: cele 145 de teste K.G.B. construite cu `std`, fără `cyber_std` și fără `office/vendor`.
    Trec în QEMU în 53 s (cu `cyber_std`: 135 s); depozitul și `.docx`-ul recitite de alt program și verificate din Linux.
  - Adăugate în `std`: `read_at` / `write_at` și ora cu pas de o milisecundă. Două rânduri noi în `office/kgb` (`PATCH.md`).
  - **Găsit și reparat un defect al pasului 4:** pe un procesor, firele trezite puteau aștepta la nesfârșit o încuietoare
    reluată în buclă. Acum, după o trezire, firul care trezește își cedează rândul.
  - QEMU: `kgb-std` de 3 ori, `kgb`, `std-fire`, `std-fire-1`, `std-hello` trec; `kgb-store` pe gazdă 39 / 39.
- **Telecomanda pe drumul real: MERGE pe TUF** (16 dec 11:29). Funnel PORNIT, un singur port → doar portul OS-ului.
  Pagina de telefon e doar în tailnet. Oprire: `sudo tailscale funnel --https=443 off` (README releu).
- Editorul pentru cod (4.2, P6-TUF-94): unit în `main` de sesiunea OS.
- **Bancul pe TUF merge singur:** bucla #97 și candidații.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Proba pe workstation (centrul): pe stick `telecomanda.cheie` + `telecomanda.releu` = numele TUF din tailnet.
   Numele îl iei pe TUF cu `tailscale status`; nu se scrie în hub. Telefonul deschide pagina din tailnet, pe portul 8443.
2. `std` pasul 6: cutiile mari (`calamine` pentru foi de calcul, apoi `typst` pentru PDF). Apoi rândul 7 (5.1–5.3).

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- `std` cu fire și K.G.B. (pașii 1–5); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-std-kgb` (P6-TUF-89 pasul 5) în `main`: QEMU `kgb-std`, `kgb`, `std-fire`, `std-fire-1`.
    Conține și leacul pentru încuietori (pasul 4, deja în `main`). Ce rămâne din `cyber_std` / `office/vendor`: hotărârea voastră.
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului, iar ecranul e ascuns cât ea e afișată.
  De departe, fără cineva lângă workstation, se poate doar privi, nu și controla. E bine așa sau vreți altă cale?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).
