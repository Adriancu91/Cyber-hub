# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-23 14:25 (ora României) · **de:** sesiunea Laborator TUF — **P6-TUF-120** (`wip/tuf-candidat-coada` `302021a`): candidatul folosit de coada plăcii nu se mai șterge (cand-801d, Q-19); de unit de OS, ca și editorul lotul 2 (`wip/tuf-editor-cod2`)

## Acum
- **Bucla #97** sare acum ramurile `wip/*` unite în `main` sau neatinse de 2 zile (`ci/alege-ramura.sh`): pe 20 dec pierdea câte 2 h 20 min pe ramuri vechi de e-mail.
- **C-203:** băncile 3.4 / 3.5 unite în `main` (stick, SATA, NVMe, 126 MiB, `--kingston`: trec). `cand-766c` publicat după un HTTP 408; `candidat-ceas.sh` reia singur încărcarea.
- **E-mailul** e unit în `main` complet (până la agrafa din listă, P6-TUF-115 + P6-547); **oprit până după mutare** (C-203).
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).
- **Editorul, lotul 2 (P6-TUF-119) gata 08:46** pe `wip/tuf-editor-cod2` (`b04acd9`): anulare / refacere, selecție + memoria de copiere, Tab / Ctrl+U, indentare, perechea parantezei, TOML / JSON; QEMU `editor-anulare`, `editor-cod`, `editor2`, `ajutor` 4 / 4.
- **C-208 (Dispecerul etapa 2) PORNITĂ 23 dec 05:07** (releul repornit cu „da”-ul lui Adrian; `/dispecer-comenzi` 200 / 401). Lui Adrian (05:03): starea hub-ului + cererea de repornire; el: „Da”. Gata în cod 22 dec 23:35 (`laborator-tuf/dispecer/README.md`, „Etapa 2”): poșta în hub (`posta/<sesiune>.md`, `grup`, `centru` pentru răspunsuri), scrisă de `posta.py` din clona lui, întâi în hub, apoi livrată;
  conectorul separat `/dispecer-comenzi` (`trimite`, `trezeste`, `posta`), cu token propriu; la citire: `ce-e-nou`, `cauta`, `fisier`, `sanatate`, `verdict`, fișele `centru`, `adrian`, `invatare`, `siguranta`. Toate pazele §10 probate: `proba-dispecer2` **30 / 30**.
  **Curierul = sesiunea Laborator TUF** (un program nu poate trezi o sesiune: Claude Code de pe TUF nu e logat în afara aplicației). De pe TUF se trezește doar executantul Kronos; sesiunile din cloud (OS, Kronos supraveghetor, Cyber-GPU, Navigator) nu se văd: își citesc poșta la pornire.
- **C-207 etapa 1 pornită (22 dec 19:46):** `stare.py` + unealta `/dispecer` + pagina lui Adrian în tailnet; conectorul centrului legat (Adrian, 22:47). Etapa 0: TUF → Kronos (workstation) trezit și răspuns în < 1 min.

## Urmează (ordinea C-203, apoi coada C-198)
1. **C-202 MERGE (22 dec 12:04):** OS-ul lui Adrian legat la releul de pe TUF prin `/os/<semn>`; conectorul claude.ai legat (OAuth, token, `tools/list`, 6 unelte).
   Reparat pe drum: pagina de acord oprea întoarcerea la claude.ai (`form-action`), `f86a9ea36`. Următorul: o unealtă folosită din claude.ai, urmărită în jurnal.
2. Candidatul `02b8f7a` (1.9): `cand-787a` publicat (11 / 11). `e0221df` (20 dec) nepublicat (HTTP 401), înlocuit de `os-786`.
3. Candidații fiecărei `CERERE DE PROBĂ` sub 1 h; bancul `banc-actualizare.sh` la fiecare versiune nouă (stick, SATA, NVMe, `--kingston`).
4. 3.1 de pe SSD: cheile sunt pe SSD de la P6-555; proba cozii de pe disc, dacă centrul o cere.
5. Lista uneltelor care lipsesc (`UNELTE-LIPSA.md`, 23 dec) e la centru; următoarea unealtă o dă centrul. Apoi rândurile 8 (D4), 9 și 11 (Navigatorul), 12 („DA” + firmware).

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