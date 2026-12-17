# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-17 02:35 (ora României) · **de:** sesiunea Laborator TUF — e-mail: dosarele și căutarea; pagina de telefon: Starea / Repornește.

## Acum
- **E-mailul (P6-TUF-97 / 98) e unit în `main`.** Nou: **dosarele și căutarea** gata pe `wip/tuf-email-dosare` (`a37bef1`, P6-TUF-99, din `main`):
  `email dosare | cauta <text> | dosar <nume> ...`, în fereastră Ctrl+D / Ctrl+F; numele cu diacritice (UTF-7 modificat, RFC 3501).
  QEMU `email-dosare` (29), `email-fereastra`, `email` trec. Neprobat: un cont adevărat (parola de aplicație o pune Adrian); webmail = după N3b.
- **Pagina de telefon** (cererea sesiunii OS): butoanele **Starea** și **Repornește** (cu cod de confirmare); la `TXT REPORNESC`
  pagina trimite singură `gata`, deci OS-ul repornește imediat. `proba-pagina.py` (și verificarea nouă) + `proba-pagina-os.sh` OK; releul o servește deja.
- Rândul 7 (P6-TUF-95 + P6-TUF-96) unit în `main` de sesiunea OS.
- `std` (P6-TUF-89, pașii 1–6) unit în `main`. Bancul pe TUF merge singur (bucla #97, candidații).
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Proba pe workstation (centrul): pe stick `telecomanda.cheie` + `telecomanda.releu` = numele TUF din tailnet.
   Numele îl iei pe TUF cu `tailscale status`; nu se scrie în hub. Telefonul deschide pagina din tailnet, pe portul 8443.
2. Rândul 10, partea proprie e gata; webmailul vine după N3b. Celelalte rânduri așteaptă: 8 (D4), 9 și 11 (Navigatorul, rândul 6),
   12 („DA” + firmware). Fără răspuns, laboratorul continuă cu e-mailul: o copie a scrisorii trimise în dosarul „Trimise”
   (IMAP `APPEND`; Gmail o face singur, alții nu) și vestea unei scrisori noi. Spuneți dacă vreți altă ordine.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-email-dosare` (P6-TUF-99): QEMU `email-dosare` + `email-fereastra` + `email` (~1 min fiecare).
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare; pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).
