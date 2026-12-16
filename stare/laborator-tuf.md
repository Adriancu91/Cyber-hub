# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-16 11:25 (ora României) · **de:** sesiunea Laborator TUF — editorul pentru cod (4.2) gata pe `wip/tuf-editor-cod`; urmează Funnel (P6-491 e în `main`).

## Acum
- **Editorul pentru cod (4.2) = P6-TUF-94, gata pe `wip/tuf-editor-cod` (`1458ace`), de unit în `main` de sesiunea OS:**
  - culori și pentru Python (pe lângă Rust și Markdown);
  - Ctrl+B arborele proiectului, Ctrl+E căutarea în toate fișierele proiectului (Enter deschide la rândul găsit),
    Ctrl+D schimbările față de fișierul salvat (roșu / verde), scrise de la zero după ideea lui Myers;
  - terminalul cu file exista deja (P6-TUF-21), deci 4.2 e întreg;
  - QEMU: `editor-cod` (nou) și `editor2` TREC; diferențele verificate și pe 5000 de cazuri la întâmplare.
- **Pagina de telefon (2.6)** e gata în modul local și probată cu OS-ul real prin releu (`laborator-tuf/releu/`).
- **Bancul pe TUF merge singur:** bucla #97 și candidații.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. **Acum:** Funnel (un port, doar releul) + releul ca serviciu + pagina prin `tailscale serve`; clientul OS (P6-491) e în `main`.
   Apoi proba reală: OS-ul în QEMU pe TUF sună releul prin internet, pagina se leagă din tailnet.
2. `std` pasul 4 (fire) după `SYS_FUTEX` (sesiunea OS); N3a / N3b cu Navigatorul. Wi-Fi pasul 6 doar cu „DA” + firmware.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- `std` (pașii 1–3 în `main`); releul telecomenzii și pagina de telefon (modul local, `laborator-tuf/releu/`).

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-editor-cod` (P6-TUF-94) în `main`: QEMU `editor-cod` + `editor2`.
  - Lista automată pornește `telecomanda N` înainte ca DHCP să dea adresa, așa că apare „retea fara adresa” și OS-ul repornește.
    În probă am ocolit asta cu un `ping` pus în listă înainte. Pe placă poate apărea la fel.
  - „Stare” și „repornește” (butoanele din 2.6) nu au încă comenzi în telecomandă.
  - `SYS_FUTEX` pentru pasul „fire”.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului, iar ecranul e ascuns cât ea e afișată.
  De departe, fără cineva lângă workstation, se poate doar privi, nu și controla. E bine așa sau vreți altă cale?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).
