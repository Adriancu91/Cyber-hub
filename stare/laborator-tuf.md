# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-18 23:05 (ora României) · **de:** sesiunea Laborator TUF — C-203: bancul pornirii de pe SSD.

## Acum
- **C-203 (mutarea în OS, întâi):** candidații de placă ies deja în 16–26 min (ținta < 1 h). **Bancul 3.5 gata:**
  `wip/tuf-banc-ssd` (`1874919`, P6-TUF-116): `tools/porneste-de-pe-disc.sh` (orice imagine ca singurul disc, SATA ca
  Kingston / NVMe) + `tools/banc-ssd.sh` (imaginea normală pornește singură, cu discul propriu și desktopul, ~22 s).
  Găsit: fără stick, OS-ul nu are `/usb` (setări, seif, liste) — de hotărât de OS + Adrian.
- **E-mailul** e unit în `main` complet (până la agrafa din listă, P6-TUF-115 + P6-547); **oprit până după mutare** (C-203).
- **Discul TUF s-a umplut** (17 dec ~23:00, bucla CI oprită peste noapte): golite cu „da”-ul lui Adrian dosarele de compilare din copiile 4–6 (264 GB liberi); bucla le golește acum singură sub 80 GB liberi.
- **Pagina de telefon:** butoanele **Starea** și **Repornește** (cu cod de confirmare), probate; releul o servește.
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).

## Urmează (ordinea C-203, apoi coada C-198)
1. **Bancul 3.4:** lanțul actualizării în QEMU cu două versiuni adevărate (veche → nouă semnată → pornirea noii versiuni →
   confirmarea; nouă stricată → revenirea), fiecare pornire cu `porneste-de-pe-disc.sh`.
2. **Bancul 3.5:** instalarea pe discul SATA gol + pornirea de pe el, când sesiunea OS are instalarea; **3.1:** coada din hub pornită de pe SSD.
3. Candidații fiecărei `CERERE DE PROBĂ` sub 1 h (bucla `cyber-candidat.timer`, de urmărit la fiecare trezire).
4. C-202 (partea releului, după răspunsurile din §7); 2.6 / 2.8 pagina de telefon + proba centrului (stick: `telecomanda.cheie` + `telecomanda.releu`).
5. După mutare: e-mailul (webmail după N3b), rândurile 8 (D4), 9 și 11 (Navigatorul), 12 („DA” + firmware).

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-banc-ssd` (P6-TUF-116, doar unelte în `tools/` + plan). Pentru 3.5: unde stau setările și seiful când nu e stick (`/usb` lipsește la pornirea de pe SSD)?
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare; pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).