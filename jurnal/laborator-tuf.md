# Jurnal: Laboratorul TUF (`laborator-tuf`)

Istoria până la 8 dec 2026: `arhiva/2026-12-08/laborator-tuf/raport.md`.

- 2026-12-08 09:35 — N2 lotul 131 (coloanele `<col>` de după celule), `c74f3495`; bara 32,0 %, WPT așezare 9055. Predarea pentru ședința C-190, apoi pauză.
- 2026-12-08 12:30 — C-193, curățenia: raport.md arhivat (copie întreagă, verificată la octet); stare, jurnal și in-lucru noi; navigator-progres.md și ECOSISTEM.md la zi (toate uneltele `wip/tuf-*` sunt în `main`, doar N2 nu). Fără cod; nimic din fundal atins.
- 2026-12-09 19:40 — C-193 nr. 2, N2: `main` adus de două ori (ultima `84a857e`, fără conflicte), set țintit 8 / 8, rularea completă pe `03bf0b4` verde (361). PREDARE → cyber-universe în stare. Primul roșu (357 / 359) a fost de la temporizator, sub încărcare.
- 2026-12-10 18:35 — Pană de curent, TUF repornit la 18:28. Serviciile au pornit singure; bucla CI #97 e oprită și așteaptă cererea centrului ca s-o repornesc.
- 2026-12-10 22:40 — C-193 nr. 3: bucla CI repornită ca serviciu (pornește la boot), ceasul candidatului, nota la roșu pe main; primul candidat cand-656a (P6-429) verde și publicat. P6-TUF-89 pasul 1: std-hello trece în QEMU (wip/tuf-std 8d6f88a).
- 2026-12-11 21:40 — P6-TUF-89 pasul 1 predat (wip/tuf-std 8d376c1, rularea completă verde 369). TUF repornit 21:28: serviciile au pornit singure; candidatul cb145cf, tăiat, se reia (ceasul reia de acum candidații întrerupți).
- 2026-12-13 08:50 — cand-673a publicat (reluat după HTTP 408; bancul reîncearcă de acum singur). Ciorna 2.2 (D1-A / D1-B). P6-TUF-89 pasul 2 (ceas, somn, stdin, stiva) gata pe wip/tuf-std f3430bf, QEMU trece; rularea completă urmează.
- 2026-12-13 21:05 — PREDARE std pașii 1+2 (wip/tuf-std 0d82b8f, rularea completă verde 377). Pană de curent, TUF repornit 20:57: serviciile au pornit singure.
- 2026-12-14 17:45 · stare: pasul 3 std nu a pornit peste noapte (sesiunea stătea); reluat acum. main 5258f94 roșu pe fs-seek (8877d43 rulează); cererea OS §6 (releul) preluată după pasul 3.
- 2026-12-15 15:30 · P6-TUF-89 pasul 3 (std::fs + std::path) gata în cod pe wip/tuf-std (c5161e2, vârf de41c2b cu main 665d8d9); std-hello + fs-seek trec în QEMU; PREDARE după rularea completă. Următorul: releul (§6).
- 2026-12-15 23:58 · PREDARE std pasul 3: wip/tuf-std de41c2b verde pe TUF (393 de scenarii), fără conflicte cu main 6990321. Următorul: releul (§6), modul local.
- 2026-12-16 07:55 · releul nu pornise (sesiunea n-a lucrat între cereri; nota centrului 15 dec 18:55 primită). Pornit acum, modul local; „da”-ul pentru Funnel (DECIZII 13 dec 21:31) folosit abia după proba locală verde.
- 2026-12-16 07:50 · releul telecomenzii (§6 OS) gata în modul local: laborator-tuf/releu/, proba 23/23 de 3 ori; forma §2.3 confirmată pentru 2.3 c (409 doar dacă primul răspunde la ping în 5 s). Funnel abia la proba reală. Următorul: pagina 2.6.
- 2026-12-16 09:51 · pagina de telefon (2.6) gata în modul local: laborator-tuf/releu/pagina/ (criptarea în JavaScript, vectorii oficiali OK); probată în Firefox cu OS-ul real în QEMU prin releu (ecran 1280×800 identic, de 2 ori). Reparat GUID-ul WebSocket al releului (navigatoarele refuzau legătura). Note pentru sesiunea OS (DHCP la lista automată) și o întrebare pentru centru (controlul de departe). Următorul: editorul 4.2.
- 2026-12-16 11:25 · Editorul pentru cod (4.2, P6-TUF-94) gata pe `wip/tuf-editor-cod` (`1458ace`): culori Python, arborele (Ctrl+B), căutarea în proiect (Ctrl+E), diferențele (Ctrl+D); QEMU `editor-cod` + `editor2` trec. Urmează Funnel (P6-491 e în `main`).
- 2026-12-16 11:29 · Funnel pornit (un port, doar releul; „da” DECIZII 13 dec 21:31), releul ca serviciu, pagina în tailnet (`tailscale serve`). Drumul real probat: prin internet 101/ASTEPT/pong; OS-ul în QEMU sună singur releul (TLS verificat), pagina din tailnet primește ecranul, copia e identică (`proba-releu-real.sh`). Reparat `ws://` fix în `proba.js`.
