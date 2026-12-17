# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-17 20:22 (ora României) · **de:** sesiunea Laborator TUF — ciornele redeschise în e-mail.

## Acum
- **E-mailul e unit în `main` până la P6-TUF-105** (mai multe conturi, P6-528).
  **Nou:** `wip/tuf-email-agenda` (`08e4027`, P6-TUF-106, din `main`): agenda de adrese:
  - `email/adrese.txt` pe stick se umple singură cu cei cărora le scrii (fără adresa ta), ultimul primul, cel mult 500;
  - `email adrese [text]`, `email adrese adauga <adresa>`;
  - în fereastră, la „Catre” apare lista potrivirilor (nume sau adresă, fără diacritice): Jos / Sus, Tab / Enter, Esc.
  - QEMU `email-agenda` (24, nou) + celelalte 8 de e-mail trec.
  **Peste ea:** `wip/tuf-email-ciorne` (`8d93d0d`, P6-TUF-107): Ctrl+O = ciornele, Enter le scrie mai departe; după trimitere
  fișierul trece în `ciorne/trimise` (păstrată iar: cea veche în `ciorne/vechi`); `email ciorne`. QEMU `email-ciorne` + celelalte 9 trec.
- **TUF a repornit (cădere de curent, ~16:18):** bucla CI, panoul, releul și Funnel au pornit singure; trezirea programată s-a pierdut și a fost refăcută.
- **Pagina de telefon** (cererea sesiunii OS): butoanele **Starea** și **Repornește** (cu cod de confirmare); la `TXT REPORNESC`
  pagina trimite singură `gata`, deci OS-ul repornește imediat. `proba-pagina.py` (și verificarea nouă) + `proba-pagina-os.sh` OK; releul o servește deja.
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Proba pe workstation (centrul): pe stick `telecomanda.cheie` + `telecomanda.releu` = numele TUF din tailnet.
   Numele îl iei pe TUF cu `tailscale status`; nu se scrie în hub. Telefonul deschide pagina din tailnet, pe portul 8443.
2. Rândul 10, partea proprie e gata; webmailul vine după N3b. Celelalte rânduri așteaptă: 8 (D4), 9 și 11 (Navigatorul, rândul 6),
   12 („DA” + firmware). Partea proprie a e-mailului e acum completă pentru folosirea zilnică
   (citit, scris, răspuns / către toți, redirecționare, dosare, căutare, copia trimiselor, vestea celor noi, ștergere / mutare, necitite, mai multe conturi, agenda de adrese, ciorne).
   **C-202 (puntea Claude ↔ OS):** planul OS e citit; partea laboratorului (calea `/mcp` + locul `GET /punte` în releu, OAuth la varianta O) începe după răspunsurile din §7.
   Până atunci, fără altă cerere: semnătura la sfârșitul scrisorilor (`semnatura = ...` în cont).

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-email-agenda` (P6-TUF-106), apoi `wip/tuf-email-ciorne` (P6-TUF-107, pornită din ea): QEMU `email-agenda`, `email-ciorne` + cele 8.
  - C-202, notă de la releu: claude.ai poate trimite cereri în paralel; releul le va ține la rând pe legătura OS-ului (una odată). Ajunge așa?
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare; pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).