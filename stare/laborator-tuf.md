# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-16 11:29 (ora României) · **de:** sesiunea Laborator TUF — Funnel pornit, drumul real al telecomenzii probat (OS → releu → pagină).

## Acum
- **Telecomanda pe drumul real (C-198 2.3 + 2.6): MERGE pe TUF.** Detalii: `laborator-tuf/releu/README.md`, „Pornirea pe TUF”.
  - Releul e serviciu pe TUF (`releu-telecomanda`, doar 127.0.0.1); pornește singur și după repornire.
  - **Funnel: PORNIT** (16 dec ~11:27), un singur port public → doar portul OS-ului. Pagina de telefon e doar în tailnet.
  - Prin internet: `GET /os` + `Upgrade` → `101`, `ASTEPT`, `ping`/`pong`; altceva → 404 / 426; portul paginii nu se vede.
  - `proba-releu-real.sh`: OS-ul (build-ul normal, QEMU) sună **singur** releul (TLS, certificat verificat).
    Pagina din tailnet primește ecranul 1280×800, iar copia e identică. **OK.**
  - Oprire: `sudo tailscale funnel --https=443 off` (scris și în README).
- **Editorul pentru cod (4.2) = P6-TUF-94**, gata pe `wip/tuf-editor-cod` (`1458ace`): culori Python, arbore (Ctrl+B),
  căutare în proiect (Ctrl+E), diferențe (Ctrl+D). QEMU `editor-cod` + `editor2` TREC. 4.2 e întreg (terminalul cu file exista).
- **Bancul pe TUF merge singur:** bucla #97 și candidații.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Proba pe workstation (centrul): pe stick `telecomanda.cheie` + `telecomanda.releu` = numele TUF din tailnet.
   Numele îl iei pe TUF cu `tailscale status`; nu se scrie în hub. Telefonul deschide pagina din tailnet, pe portul 8443.
2. `std` pasul 4 (fire) după `SYS_FUTEX` (sesiunea OS); N3a / N3b cu Navigatorul. Wi-Fi pasul 6 doar cu „DA” + firmware.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- `std` (pașii 1–3 în `main`); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-editor-cod` (P6-TUF-94) în `main`: QEMU `editor-cod` + `editor2`.
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
  - Lista automată pornește `telecomanda N` înainte ca DHCP să dea adresa, așa că apare „retea fara adresa” și OS-ul repornește.
    În probă am ocolit asta cu un `ping` pus în listă înainte. Pe placă poate apărea la fel.
  - „Stare” și „repornește” (butoanele din 2.6) nu au încă comenzi în telecomandă.
  - `SYS_FUTEX` pentru pasul „fire”.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului, iar ecranul e ascuns cât ea e afișată.
  De departe, fără cineva lângă workstation, se poate doar privi, nu și controla. E bine așa sau vreți altă cale?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).
