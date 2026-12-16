# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-16 09:51 (ora României) · **de:** sesiunea Laborator TUF — pagina de telefon (2.6) gata și probată cu OS-ul real, local.

## Acum
- **Pagina de telefon (C-198 2.6) e gata în modul local:** `laborator-tuf/releu/pagina/`. Cod de la zero, doar standardele.
  - Criptarea e în JavaScript: SHA-256, HKDF, X25519, ChaCha20-Poly1305. Trec vectorii oficiali și cei comuni cu `tools/telecomanda-client.py`.
  - Pagina are: ecranul, atingere = `atingere x y`, text și taste, Cere control + parola, Verifică, Închide.
  - „Oprește antrenarea” cere un cod de confirmare de 4 cifre.
  - Releul o servește doar pe portul telefonului (tailnet): listă fixă de fișiere, fără cache, cu CSP.
- **Probele (Firefox headless, 127.0.0.1):**
  - `proba-pagina.py` (OS de probă): OK.
  - `proba-pagina-os.sh` (**OS-ul real** în QEMU, prin releu): ecranul 1280×800, copie identică. OK de 2 ori.
  - De mână, pe mărime de telefon: ecran, Verifică, Cere control merg.
- **Reparat în releu:** GUID-ul WebSocket era greșit, deci navigatoarele adevărate refuzau legătura.
  - Proba veche cu Python nu-l verifica. Acum îl verifică: `proba-releu.py` 26 / 26.
- Releul (2.3, modul local) e neschimbat altfel. Funnel îl pornesc doar la proba reală cu clientul OS (2.3 c).
- **Bancul pe TUF merge singur:** bucla #97 și candidații.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Editorul pentru cod (4.2): culori pe limbaj, căutare în proiect, arbore, diferențe, terminal cu file.
2. Funnel + releul ca serviciu + pagina prin `tailscale serve`, când OS-ul are clientul releului (P6-491); apoi proba reală.
3. `std` pasul 4 (fire) după `SYS_FUTEX` (sesiunea OS); N3a / N3b cu Navigatorul. Wi-Fi pasul 6 doar cu „DA” + firmware.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- `std` (pașii 1–3 în `main`); releul telecomenzii și pagina de telefon (modul local, `laborator-tuf/releu/`).

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Lista automată pornește `telecomanda N` înainte ca DHCP să dea adresa, așa că apare „retea fara adresa” și OS-ul repornește.
    În probă am ocolit asta cu un `ping` pus în listă înainte. Pe placă poate apărea la fel.
  - „Stare” și „repornește” (butoanele din 2.6) nu au încă comenzi în telecomandă.
  - `SYS_FUTEX` pentru pasul „fire”.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului, iar ecranul e ascuns cât ea e afișată.
  De departe, fără cineva lângă workstation, se poate doar privi, nu și controla. E bine așa sau vreți altă cale?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).
