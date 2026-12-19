# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-19 06:45 (ora României) · **de:** sesiunea Laborator TUF — candidatul `cand-766c` publicat după un 408.

## Acum
- **C-203 (mutarea în OS, întâi):** candidații ies în 16–26 min (`cand-766b`: 19 min). Băncile 3.5 și 3.4 (P6-TUF-116/117) unite.
  După P6-551, `banc-actualizare.sh` **TRECE pe stick, SATA, NVMe și pe 126 MiB**. Nou: `wip/tuf-banc-kingston` (`bac8e34`,
  P6-TUF-118), `--kingston` = discul cum îl lasă `instaleaza-os` (OS-ul pe partiția de date): **TRECE**, datele neatinse.
- **`cand-766c`** (`719f66f`, P6-553): setul a trecut, încărcarea a picat (HTTP 408, internetul TUF ~05:30; tot atunci `https-real` roșu pe `cfd4430`); reluată de mână 06:40, 14 fișiere identice. `candidat-ceas.sh` reia acum singur în ciorna rămasă, fișier cu fișier. Banca 3.4/Kingston unită în `main`.
- **E-mailul** e unit în `main` complet (până la agrafa din listă, P6-TUF-115 + P6-547); **oprit până după mutare** (C-203).
- **Discul TUF s-a umplut** (17 dec ~23:00, bucla CI oprită peste noapte): golite cu „da”-ul lui Adrian dosarele de compilare din copiile 4–6 (264 GB liberi); bucla le golește acum singură sub 80 GB liberi.
- **Pagina de telefon:** butoanele **Starea** și **Repornește** (cu cod de confirmare), probate; releul o servește.
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).

## Urmează (ordinea C-203, apoi coada C-198)
1. **3.1 de pe SSD:** după răspunsul lui Adrian din P6-552 (cheile pe disc?), proba cozii din hub pornită de pe disc (scenariu de test + serverul de probă al hub-ului).
2. **3.5:** probat de OS (`instaleaza-os` + pornirea de pe disc); bancul rulează lanțul actualizării pe discul instalat la fiecare versiune nouă.
3. Candidații fiecărei `CERERE DE PROBĂ` sub 1 h (bucla `cyber-candidat.timer`, de urmărit la fiecare trezire).
4. C-202 (partea releului, după răspunsurile din §7); 2.6 / 2.8 pagina de telefon + proba centrului (stick: `telecomanda.cheie` + `telecomanda.releu`).
5. După mutare: e-mailul (webmail după N3b), rândurile 8 (D4), 9 și 11 (Navigatorul), 12 („DA” + firmware).

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare; pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).