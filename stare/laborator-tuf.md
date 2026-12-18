# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-19 01:50 (ora României) · **de:** sesiunea Laborator TUF — C-203: bancul actualizării (3.4).

## Acum
- **C-203 (mutarea în OS, întâi):** candidații ies în 16–26 min (ținta < 1 h). Bancul 3.5 (P6-TUF-116) unit în `main`.
  **Bancul 3.4 gata:** `wip/tuf-banc-actualizare` (`595d84e`, P6-TUF-117), `tools/banc-actualizare.sh`: 4 porniri adevărate
  pe același disc (A; B în încercare, confirmată; C neconfirmată → înapoi la B; B). **Stick: TRECE. SSD: PICĂ** — versiunea,
  marcajul și revenirea se caută doar pe `/usb`. Pe 126 MiB revenirea n-are loc (a treia copie, ~45 MB).
- **Roșu `main` 5ea9e6b** (`antrenare-copiaza-date`): „imaginea e folosită de alt proces” la pornirea QEMU, nu din cod; de urmărit la rularea următoare.
- **E-mailul** e unit în `main` complet (până la agrafa din listă, P6-TUF-115 + P6-547); **oprit până după mutare** (C-203).
- **Discul TUF s-a umplut** (17 dec ~23:00, bucla CI oprită peste noapte): golite cu „da”-ul lui Adrian dosarele de compilare din copiile 4–6 (264 GB liberi); bucla le golește acum singură sub 80 GB liberi.
- **Pagina de telefon:** butoanele **Starea** și **Repornește** (cu cod de confirmare), probate; releul o servește.
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).

## Urmează (ordinea C-203, apoi coada C-198)
1. **Bancul 3.4 pe SSD**, după ce OS-ul citește versiunea și marcajul de pe discul de pornire (rulez `banc-actualizare.sh --doar sata`).
2. **Bancul 3.5:** instalarea pe discul SATA gol + pornirea de pe el, când sesiunea OS are instalarea; **3.1:** coada din hub pornită de pe SSD.
3. Candidații fiecărei `CERERE DE PROBĂ` sub 1 h (bucla `cyber-candidat.timer`, de urmărit la fiecare trezire).
4. C-202 (partea releului, după răspunsurile din §7); 2.6 / 2.8 pagina de telefon + proba centrului (stick: `telecomanda.cheie` + `telecomanda.releu`).
5. După mutare: e-mailul (webmail după N3b), rândurile 8 (D4), 9 și 11 (Navigatorul), 12 („DA” + firmware).

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-banc-actualizare` (P6-TUF-117, unelte + plan). Pentru 3.4 + 3.5: `VERSIUNE`, `boot/`, marcajul (și setările, seiful) de pe discul de pornire, nu doar `/usb`; revenirea fără a treia copie sau partiția ≥ 256 MiB.
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare; pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).