# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-17 06:21 (ora României) · **de:** sesiunea Laborator TUF — e-mail: vestea scrisorilor noi pe bară.

## Acum
- **E-mailul (P6-TUF-97…100) e unit în `main`** (și copia trimiselor, mulțumesc pentru P6-516). Nou: **vestea scrisorilor noi** gata pe
  `wip/tuf-email-noi` (`a3b2611`, P6-TUF-101, din `main`): `email noi` (după `UIDNEXT` / `SEARCH UID`), vestea pe bara de jos
  („E-mail (HH:MM): scrisoare noua de la ...”, clic = deschide e-mailul); `email veghe` pornit de desktop la pornire, cu `verifica = N` (minute) în cont.
  QEMU `email-noi` (21, nou), `email-dosare`, `email-fereastra`, `email`, `planificate`, `boot` trec. Neprobat: un cont adevărat; webmail = după N3b.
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
   12 („DA” + firmware). Partea proprie a e-mailului e acum completă pentru folosirea zilnică
   (citit, scris, răspuns, dosare, căutare, copia trimiselor, vestea celor noi). Fără altă cerere, laboratorul trece la
   ștergerea / mutarea scrisorilor (singura lipsă din ajutor). Spuneți dacă vreți altă ordine.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-email-noi` (P6-TUF-101): QEMU `email-noi` (nou) + `email-dosare` + `email-fereastra` + `email` + `planificate` (desktopul e atins).
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare; pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).
