# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-17 11:38 (ora României) · **de:** sesiunea Laborator TUF — e-mail: răspunsul către toți și redirecționarea.

## Acum
- **E-mailul e unit în `main` până la P6-TUF-103** (ștergere / mutare P6-520, semnul „necitită” P6-524, cu îndreptările sesiunii OS).
  **Nou:** `wip/tuf-email-redirectionare` (`4eb76de`, P6-TUF-104, cu `main` deja unit în ea):
  - în scrisoarea deschisă: Ctrl+A = răspuns către toți (fără adresa mea, fără dubluri), Ctrl+G = redirecționare;
    la redirecționare, atașamentele vechi merg și ele;
  - terminalul: `email redirectioneaza <nr> <catre> [fisier-text]`;
  - reparat pe drum: numele cu diacritice din `To` plecau necodate (8 biți), acum ca encoded-word (RFC 2047).
  - QEMU `email-redirectionare` (23, nou) + celelalte 6 de e-mail trec. Neprobat: un cont adevărat; webmailul vine după N3b.
- **Pagina de telefon** (cererea sesiunii OS): butoanele **Starea** și **Repornește** (cu cod de confirmare); la `TXT REPORNESC`
  pagina trimite singură `gata`, deci OS-ul repornește imediat. `proba-pagina.py` (și verificarea nouă) + `proba-pagina-os.sh` OK; releul o servește deja.
- Unite în `main`: rândul 7 (P6-TUF-95, 96), `std` (P6-TUF-89). Bancul pe TUF merge singur (bucla #97, candidații).
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Proba pe workstation (centrul): pe stick `telecomanda.cheie` + `telecomanda.releu` = numele TUF din tailnet.
   Numele îl iei pe TUF cu `tailscale status`; nu se scrie în hub. Telefonul deschide pagina din tailnet, pe portul 8443.
2. Rândul 10, partea proprie e gata; webmailul vine după N3b. Celelalte rânduri așteaptă: 8 (D4), 9 și 11 (Navigatorul, rândul 6),
   12 („DA” + firmware). Partea proprie a e-mailului e acum completă pentru folosirea zilnică
   (citit, scris, răspuns / către toți, redirecționare, dosare, căutare, copia trimiselor, vestea celor noi, ștergere / mutare, necitite).
   **C-202 (puntea Claude ↔ OS):** planul OS e citit; partea laboratorului (calea `/mcp` + locul `GET /punte` în releu, OAuth la varianta O) începe după răspunsurile din §7.
   Până atunci, fără altă cerere: e-mailul cu mai multe conturi (`email.conf` cu secțiuni), apoi agenda de adrese din cei cu care ai scris.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-email-redirectionare` (P6-TUF-104): QEMU `email-redirectionare` + cele 6 de e-mail.
  - C-202, notă de la releu: claude.ai poate trimite cereri în paralel; releul le va ține la rând pe legătura OS-ului (una odată). Ajunge așa?
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare; pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).