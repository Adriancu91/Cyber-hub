# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-17 00:55 (ora României) · **de:** sesiunea Laborator TUF — rândul 10, partea proprie întreagă (terminal + fereastră).

## Acum
- **Fereastra e-mailului = gata pe `wip/tuf-email-fereastra` (`ec6355e`, P6-TUF-98), peste `wip/tuf-email`.** `email` fără cuvinte:
  lista → scrisoarea → răspuns / scriere (Către, Subiect, atașamente, text), atașamente salvate, `.eml` din Fișiere, ciornele păstrate.
  QEMU `email-fereastra` (25 + `after-email-fereastra`: răspunsul cu `In-Reply-To`, scrisoarea nouă și atașamentul citite de Python), `email`, `boot` trec.
- **Rândul 10 (5.6, D5 partea proprie) = gata pe `wip/tuf-email` (`034832c`, P6-TUF-97), peste `main`.** `/bin/email`: lista, citirea,
  atașamentele salvate (niciodată peste alt fișier), trimiterea cu atașamente; IMAP + SMTP doar prin TLS 1.3 verificat (porturile 993 / 465).
  `user/src/mail.rs` de la zero după RFC-uri (MIME, `base64` / `quoted-printable`, diacritice în ISO-8859-2 / -16, Windows-1250 / -1252).
  Contul: `/usb/email.conf` + parola în `/usb/email.parola` (pe stick, niciodată afișată). Căsuța e doar citită (nimic marcat, nimic șters).
  - QEMU `email` (34 de verificări, server de probă IMAP + SMTP cu TLS; `after-email`: atașamentul are aceiași octeți și după drumul
    SMTP → IMAP, scrisoarea scrisă de OS citită de Python fără defecte) + `https`, `claude-cli`, `boot` trec. Fuzz: 1 200 de variante, fără cădere.
  - Neprobat: un cont adevărat (Gmail / Outlook cer parolă de aplicație); webmail = după N3b.
- Rândul 7 (P6-TUF-95 + P6-TUF-96) unit în `main` de sesiunea OS.
- `std` (P6-TUF-89, pașii 1–6) unit în `main`. Bancul pe TUF merge singur (bucla #97, candidații).
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Proba pe workstation (centrul): pe stick `telecomanda.cheie` + `telecomanda.releu` = numele TUF din tailnet.
   Numele îl iei pe TUF cu `tailscale status`; nu se scrie în hub. Telefonul deschide pagina din tailnet, pe portul 8443.
2. Rândul 10, partea proprie e gata; webmailul vine după N3b. Celelalte rânduri așteaptă: 8 (D4), 9 și 11 (Navigatorul, rândul 6),
   12 („DA” + firmware). Fără răspuns, laboratorul ia la rând mici reparații la e-mail (dosare, căutare). Spuneți dacă vreți altă ordine.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-email-fereastra` (P6-TUF-98, îl conține pe `wip/tuf-email` / P6-TUF-97): QEMU `email` + `email-fereastra`
    (~1 min fiecare; `tools/before-email*.sh` pornesc serverul de probă pe 18453 / 18454).
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare; pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).
