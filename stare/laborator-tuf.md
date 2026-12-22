# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-22 18:35 (ora României) · **de:** sesiunea Laborator TUF — C-207 etapa 0: curierul TUF → Kronos de pe workstation MERGE.

## Acum
- **C-202 (puntea Claude ↔ OS): proba împreună a trecut** (`releu/proba-impreuna.py`): 21 dec 02:05 pe `7be2071` **27 / 27** (nu 28, cum am scris întâi), 04:05 pe `8cab6ee` **28 / 28** (plus clientul 2025-11-25 cu `Mcp-Method`, reparat de P6-563): releul adevărat + TLS de probă + OS-ul adevărat în QEMU
  (`punte-tine`, `7be2071`) + un claude.ai de probă: OAuth, apoi `stare`, `listeaza`, `scrie`, `citeste`, `copiaza` (și revizia 2026-07-28), 185 s ținută, închisă curat de OS.
  Partea releului: `releu/punte.py` + `proba-punte.py` (**48 / 48**). Oprită implicit; releul de pe TUF NU e repornit cu ea.
- **Bucla #97** sare acum ramurile `wip/*` unite în `main` sau neatinse de 2 zile (`ci/alege-ramura.sh`): pe 20 dec pierdea câte 2 h 20 min pe ramuri vechi de e-mail.
- **C-203:** băncile 3.4 / 3.5 unite în `main` (stick, SATA, NVMe, 126 MiB, `--kingston`: trec). `cand-766c` publicat după un HTTP 408; `candidat-ceas.sh` reia singur încărcarea.
- **E-mailul** e unit în `main` complet (până la agrafa din listă, P6-TUF-115 + P6-547); **oprit până după mutare** (C-203).
- **Discul TUF s-a umplut** (17 dec ~23:00, bucla CI oprită peste noapte): golite cu „da”-ul lui Adrian dosarele de compilare din copiile 4–6 (264 GB liberi); bucla le golește acum singură sub 80 GB liberi.
- **Pagina de telefon:** butoanele **Starea** și **Repornește** (cu cod de confirmare), probate; releul o servește.
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).

- **C-207 etapa 0 (Dispecerul), proba de trezire, 22 dec 18:29:** TUF: Claude Code 2.1.334 (aplicația desktop), lista agenților merge: vede „Kronos” de pe workstation prin Remote Control.
  Workstation (spus de executant): DESKTOP, Claude Code **2.1.355**. Mesajul de probă **a ajuns și a trezit sesiunea**: răspuns înapoi prin mesaj în **sub 1 min**.
  Ce a lipsit: executantul n-a scris în `stare/kronos.md` — regula lui (CLAUDE.md Kronos: în hub scrie doar `live/kronos.json`). Corect; răspunsul prin mesaj ajunge. Nicio setare schimbată.

## Urmează (ordinea C-203, apoi coada C-198)
1. **C-202 MERGE (22 dec 12:04):** OS-ul lui Adrian legat la releul de pe TUF prin `/os/<semn>`; conectorul claude.ai legat (OAuth, token, `tools/list`, 6 unelte).
   Reparat pe drum: pagina de acord oprea întoarcerea la claude.ai (`form-action`), `f86a9ea36`. Următorul: o unealtă folosită din claude.ai, urmărită în jurnal.
2. Candidatul `02b8f7a` (1.9): `cand-787a` publicat (11 / 11). `e0221df` (20 dec) nepublicat (HTTP 401), înlocuit de `os-786`.
3. Candidații fiecărei `CERERE DE PROBĂ` sub 1 h; bancul `banc-actualizare.sh` la fiecare versiune nouă (stick, SATA, NVMe, `--kingston`).
4. 3.1 de pe SSD: cheile sunt pe SSD de la P6-555; proba cozii de pe disc, dacă centrul o cere.
5. După mutare: e-mailul (webmail după N3b), rândurile 8 (D4), 9 și 11 (Navigatorul), 12 („DA” + firmware).

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - C-202: răspuns primit (P6-575): puntea se leagă singură după o cădere, nu după repornire; căderea de la 12:14 = OS repornit/oprit/fără rețea.
  - **C-205 / C-203 p. 3: cheia publică de semnare** pe `wip/tuf-cheie-publica` (`7fee3c4`, doar `boot/initrd/etc/cheie-actualizari.pub`, punct P-256 verificat); secretul `CHEIE_SEMNARE_ACTUALIZARI` e în GitHub. Uniți-o în `main`.
  - C-202: P6-563 verificat în proba împreună (21 dec 04:05, `8cab6ee`): clientul 2025-11-25 cu `Mcp-Method` e primit. Nimic altceva de cerut.
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware). Cheia de semnare: **făcută** (22 dec ~10:10); pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).