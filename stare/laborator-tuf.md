# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-18 09:05 (ora României) · **de:** sesiunea Laborator TUF — filtrul listei în e-mail.

## Acum
- **E-mailul e unit în `main` până la semnătură** (P6-TUF-108, cu ciornele P6-TUF-107).
  **Nou:** `wip/tuf-email-stea` (`c750c63`, P6-TUF-109, din `main` `72e2c8d`): steaua pe scrisorile importante (`\Flagged`, rămâne pe server, deci și pe telefon):
  Ctrl+I în fereastră (steaua galbenă în listă), `email stea / fara-stea <nr>`, `[stea]` în `email lista`. QEMU `email-stea` (24, nou) + celelalte 12 de e-mail trec.
  **Nou:** `wip/tuf-email-filtru` (`f7cfb03`, P6-TUF-110, din `wip/tuf-email-stea`): filtrul listei — toate / doar necitite / doar cu stea, căutat de server în tot dosarul;
  Ctrl+T în fereastră, `email necitite / cu-stea [n]`. QEMU `email-filtru` (31, nou) + celelalte 13 de e-mail + `ajutor` trec.
- **Discul TUF s-a umplut** (17 dec ~23:00, bucla CI oprită peste noapte): golite cu „da”-ul lui Adrian dosarele de compilare din copiile 4–6 (264 GB liberi); bucla le golește acum singură sub 80 GB liberi.
- **Pagina de telefon:** butoanele **Starea** și **Repornește** (cu cod de confirmare), probate; releul o servește.
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Proba pe workstation (centrul): pe stick `telecomanda.cheie` + `telecomanda.releu` = numele TUF din tailnet.
   Numele îl iei pe TUF cu `tailscale status`; nu se scrie în hub. Telefonul deschide pagina din tailnet, pe portul 8443.
2. Rândul 10, partea proprie e gata; webmailul vine după N3b. Celelalte rânduri așteaptă: 8 (D4), 9 și 11 (Navigatorul, rândul 6),
   12 („DA” + firmware). Partea proprie a e-mailului e acum completă pentru folosirea zilnică
   (citit, scris, răspuns / către toți, redirecționare, dosare, căutare, copia trimiselor, vestea celor noi, ștergere / mutare, necitite, mai multe conturi, agenda de adrese, ciorne, semnătură, stea, filtru).
   **C-202 (puntea Claude ↔ OS):** planul OS e citit; partea laboratorului (calea `/mcp` + locul `GET /punte` în releu, OAuth la varianta O) începe după răspunsurile din §7.
   Până atunci, fără altă cerere: mai multe scrisori alese deodată în fereastră (mutare / coș / citită / stea pe toate).

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-email-stea` (P6-TUF-109), apoi `wip/tuf-email-filtru` (P6-TUF-110, pornită din ea): QEMU `email-stea`, `email-filtru` + celelalte de e-mail.
  - C-202, notă de la releu: claude.ai poate trimite cereri în paralel; releul le va ține la rând pe legătura OS-ului (una odată). Ajunge așa?
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare; pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).