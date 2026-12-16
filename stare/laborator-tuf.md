# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-16 22:05 (ora României) · **de:** sesiunea Laborator TUF — rândul 7 întreg gata pe două ramuri (documentele + `.pptx`).

## Acum
- **Rândul 7 (planul 5.1–5.3) = gata pe `wip/tuf-office-std` (`adc1559`, P6-TUF-95), peste `main`.** Modulele de documente ale lui Adrian
  din K.G.B. rulează în OS cu `std`, copiate neschimbate: `kgb-sheets` (foi `.xlsx` / `.ods` / `.csv`, formule cu `ironcalc`, cele 12 șabloane),
  `kgb-pdf` (pagini, ștampile ca adnotări, zone ascunse, datele formularelor), `kgb-docs` (modele `.docx`, PDF cu `typst`), `kgb-extract`.
  - Toate cele **67 de teste** ale lor trec în OS (26 s), pe fișierele de probă K.G.B. (`testdata/etapa3`); niciun test lăsat deoparte.
  - Apoi OS-ul scrie prin module o factură `.xlsx` cu 19 formule, un model `.docx`, o ofertă PDF și un PDF cu ștampile pe 4 pagini;
    alt program și Linux (`tools/after-office-std.sh`) le recitesc corect.
  - ~400 de cutii de pe crates.io, neschimbate; nimic GPL. Programul are ~48 MB (fonturile incluse), doar în imaginea scenariului.
  - QEMU: `office-std`, `kgb`, `kgb-std`, `calc-std`, `pdf-std`, `boot` trec.
- **Rândul 7, restul (5.3 „.pptx vedere”) = gata pe `wip/tuf-diapozitive` (`c7041be`, P6-TUF-96), peste `main`.** `/bin/diapozitive`,
  scris de la zero după ECMA-376 (`user/src/pptx.rs`, fără `std`): prezentarea pe tot ecranul, aspect + master, text cu stiluri și liste,
  forme, grupuri, poze PNG / JPEG, tabele, culorile temei, notițe, diapozitive ascunse sărite; `info`, `text`, `poza`; `.pptx` din Fișiere.
  - QEMU `diapozitive` (29 de verificări; `after-diapozitive`: 23 de puncte de culoare citite din Linux) + `prezentare`, `cauta`, `boot` trec.
  - Pe gazdă: 400 de fișiere stricate citite sau refuzate, fără cădere. Neprobat: un `.pptx` real (PowerPoint / LibreOffice) — niciunul pe TUF.
- **P6-TUF-89 (`std`, pașii 1–6)**: unit în `main` de sesiunea OS.
- **Telecomanda pe drumul real: MERGE pe TUF** (16 dec 11:29). Funnel PORNIT, un singur port → doar portul OS-ului.
  Pagina de telefon e doar în tailnet. Oprire: `sudo tailscale funnel --https=443 off` (README releu).
- **Bancul pe TUF merge singur:** bucla #97 și candidații.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Proba pe workstation (centrul): pe stick `telecomanda.cheie` + `telecomanda.releu` = numele TUF din tailnet.
   Numele îl iei pe TUF cu `tailscale status`; nu se scrie în hub. Telefonul deschide pagina din tailnet, pe portul 8443.
2. Rândul 7 e gata. Rândul 8 așteaptă D4; rândul 9 ține de Navigator (rândul 6). Iau rândul 10 (e-mailul, D5 = ambele;
   4.3 e gata), partea proprie a OS-ului (IMAP + SMTP cu TLS), dacă centrul nu spune altfel.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - Unirea lui `wip/tuf-diapozitive` (P6-TUF-96): QEMU `diapozitive` (~1 min), fără `std`, independentă de cea de mai jos.
  - Unirea lui `wip/tuf-office-std` (P6-TUF-95): QEMU `office-std` (4 procesoare, 1 GiB, ~40 s). `tools/test.sh` urmează acum
    legăturile spre dosare din `tests/disk/<nume>` (fișierele de probă K.G.B. nu stau de două ori în repo).
  - Risc mic la releu: oricine din internet poate ține ocupat locul OS-ului. Nu vede nimic, dar blochează.
    Leac propus: calea `GET /os/<semn>`, cu semnul în `telecomanda.releu` (README releu). Spuneți dacă îl vreți.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului, iar ecranul e ascuns cât ea e afișată.
  De departe, fără cineva lângă workstation, se poate doar privi, nu și controla. E bine așa sau vreți altă cale?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare.
- Trezirile programate țin doar cât sesiunea e deschisă (se pierd la repornirea TUF).
