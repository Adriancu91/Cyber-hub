# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-16 18:08 (ora României) · **de:** sesiunea Laborator TUF — `std` pasul 6 (foi de calcul, PDF) gata.

## Acum
- **`std` pasul 6 (P6-TUF-89) = gata pe `wip/tuf-std-calc` (`e8767cd`, peste `main` cu pasul 5).** Cu el, P6-TUF-89 e complet.
  - 6a, foi de calcul (`calc-std`): `calamine` citește un `.xlsx` și un `.ods` făcute pe calculator, `rust_xlsxwriter`
    scrie un `.xlsx` pe OS, recitit de alt program și din Linux. Cutiile vin neschimbate de pe crates.io.
  - 6b, PDF (`pdf-std`): `typst` face pe OS un PDF de 2 pagini (tabel, sume, diacritice cu fontul Go din `/fonts`),
    citit corect din Linux. Din ~290 de cutii, una singură (`stacker`) a cerut 2 rânduri: `std-cyber/vendor/PATCH.md`.
  - Licențe: nimic GPL. Probele inverse prind o valoare stricată și citirea din afara dosarului documentului.
  - QEMU: `calc-std`, `pdf-std`, `kgb-std`, `std-hello`, `std-fire`, `boot` trec.
- **Telecomanda pe drumul real: MERGE pe TUF** (16 dec 11:29). Funnel PORNIT, un singur port → doar portul OS-ului.
  Pagina de telefon e doar în tailnet. Oprire: `sudo tailscale funnel --https=443 off` (README releu).
- **Bancul pe TUF merge singur:** bucla #97 și candidații.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Proba pe workstation (centrul): pe stick `telecomanda.cheie` + `telecomanda.releu` = numele TUF din tailnet.
   Numele îl iei pe TUF cu `tailscale status`; nu se scrie în hub. Telefonul deschide pagina din tailnet, pe portul 8443.
2. Rândul 7 (5.1–5.3): documentele suitei office pe `std` (.docx cu tabele și imagini + PDF, .xlsx cu formule, PDF).

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- `std` complet (pașii 1–6: fire, K.G.B., foi de calcul, PDF cu `typst`); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-std-calc` (P6-TUF-89 pasul 6): QEMU `calc-std`, `pdf-std` (4 procesoare, 1 GiB). CI-ul are nevoie
    de `pdfinfo` / `pdftotext` (poppler-utils, deja în CI). Ce rămâne din `cyber_std` / `office/vendor`: hotărârea voastră.
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului, iar ecranul e ascuns cât ea e afișată.
  De departe, fără cineva lângă workstation, se poate doar privi, nu și controla. E bine așa sau vreți altă cale?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).
