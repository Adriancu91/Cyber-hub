# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-20 23:10 (ora României) · **de:** sesiunea Laborator TUF — C-202: puntea în releu.

## Acum
- **C-202 (puntea Claude ↔ OS), partea releului gata în cod:** `releu/punte.py` + `proba-punte.py` (**48 / 48**): `/punte` după forma OS-ului,
  OAuth 2.1 pentru claude.ai (pagina de „da” doar în tailnet, PKCE, tokenuri scurte, reînnoire rotită), `/mcp` spre OS. Oprită implicit; releul de pe TUF NU e repornit cu ea.
- **Bucla #97** sare acum ramurile `wip/*` unite în `main` sau neatinse de 2 zile (`ci/alege-ramura.sh`): pe 20 dec pierdea câte 2 h 20 min pe ramuri vechi de e-mail.
- **C-203:** băncile 3.4 / 3.5 unite în `main` (stick, SATA, NVMe, 126 MiB, `--kingston`: trec). `cand-766c` publicat după un HTTP 408; `candidat-ceas.sh` reia singur încărcarea.
- **E-mailul** e unit în `main` complet (până la agrafa din listă, P6-TUF-115 + P6-547); **oprit până după mutare** (C-203).
- **Discul TUF s-a umplut** (17 dec ~23:00, bucla CI oprită peste noapte): golite cu „da”-ul lui Adrian dosarele de compilare din copiile 4–6 (264 GB liberi); bucla le golește acum singură sub 80 GB liberi.
- **Pagina de telefon:** butoanele **Starea** și **Repornește** (cu cod de confirmare), probate; releul o servește.
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).

## Urmează (ordinea C-203, apoi coada C-198)
1. **C-202 proba împreună:** OS-ul adevărat în QEMU + releul cu puntea + un claude.ai de probă (o cheie de probă): `stare`, `listeaza`, `citeste`, apoi `scrie` / `copiaza`.
2. Apoi, cu „da”-ul centrului: releul de pe TUF repornit cu puntea, `punte.cheie` pusă de Adrian, conectorul legat din claude.ai (doar citire la început).
3. Candidații fiecărei `CERERE DE PROBĂ` sub 1 h; bancul `banc-actualizare.sh` la fiecare versiune nouă (stick, SATA, NVMe, `--kingston`).
4. 3.1 de pe SSD: cheile sunt pe SSD de la P6-555; proba cozii de pe disc, dacă centrul o cere.
5. După mutare: e-mailul (webmail după N3b), rândurile 8 (D4), 9 și 11 (Navigatorul), 12 („DA” + firmware).

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - C-202: pentru proba împreună, un scenariu în care nucleul doar pornește puntea spre releul de probă și o ține ~3 min (laboratorul dă releul, TLS-ul și clientul).
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare; pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).