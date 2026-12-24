# Rețeta „programare în engleză, partea 1: SICP și documentația Go” (B7) — scrisă 24 dec 2026, de rulat pe TUF după aprobare

Fișa raftului (regulile, proba, ce pierdem): `biblioteca/rafturi/programare.md`. Hotărârile: Î31 (23:13) pentru felul
licențelor; tăietura „scris înainte de 2023” (Î10 / Î12 / Î28).
**Aprobarea:** după 24 dec 23:59, orice descărcare nouă cere „da”-ul lui Adrian, adus de centru (`HOTARARI.md`, 23:13).
Mărimea întreagă: **~12 MB** (punctul 7, sub 5 GB).

## A. SICP — *Structure and Interpretation of Computer Programs*, ed. 2 (Abelson, Sussman, Sussman; MIT Press, 1996)
- **Adresa:** `https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6515/sicp.zip/full-text/book/`
- **Licența (citită de mine azi, în pagina `…/sicp.zip/index.html`, „Last modified: Thu Apr 5 2018”):** cartea e sub
  **Creative Commons Attribution-ShareAlike 4.0 International**, „by the MIT Press”. Cere: numele autorilor și al
  editurii lângă text; ce facem din ea rămâne sub aceeași licență (CC BY-SA 4.0). Doar textul cărții: temele de laborator,
  manualul profesorului și codul de pe site nu sunt luate (licența e scrisă doar lângă textul cărții).
- **Regulile site-ului:** `robots.txt` lipsește (404, citit azi). Paginile cărții au `<meta name=robots content="noindex,follow">`
  → **Î32: centrul (25 dec 00:15) — e doar pentru motoarele de căutare, nu oprește aducerea**; hotărăsc licența și `robots.txt`.
- **Ce se aduce:** cele **30 de pagini** din `sicp-fisiere.tsv` (cuvântul înainte, cele două prefețe, capitolele 1–5),
  **1.938.734 o.** (MĂSURAT), **câte una la 2 secunde** (~1 minut). Afară (regula S1, scrisă aici): paginile 1–4 (copertă,
  serie, dedicație, cuprins), 8 (mulțumiri: o listă de nume), 36–38 (bibliografie, lista exercițiilor, index).
- **Verificarea:** SHA-256 al fiecărei pagini egal cu cel din `sicp-fisiere.tsv`; una diferită → nu intră, se scrie în
  manifest. (Serverul dă „Last-Modified: 28 Jan 2022” paginilor; textul e al ediției din 1996.)
- **Curățarea:**
  `doc_text --iesire <dosar>/sicp --sursa "SICP ed. 2" --licenta "CC BY-SA 4.0, Harold Abelson, Gerald Jay Sussman, Julie Sussman, MIT Press" --glife glife-sicp.tsv book-Z-H-*.html`
- **Predicția (scrisă acum, din rularea mea pe aceleași fișiere):** 30 de pagini intră, **177.929 de cuvinte**, 1.074 de
  bucăți de cod, 161 de glife înlocuite, 131 de paragrafe scoase lângă formule și tabele (5.186 de cuvinte);
  `numaratori.json` identic cu `asteptat-sicp.json` (aceleași fișiere, același program).

## B. Documentația Go (`go.dev`), din depozitul public al site-ului, copia de la sfârșitul lui 2022
- **Adresa:** `https://github.com/golang/website`, commitul **`7a2ed92457263fe7224b16741580ace014e9bacf`** (28 dec 2022,
  ultimul înainte de 1 ian 2023; MĂSURAT cu `git rev-list -1 --before=2023-01-01`).
- **Licența (citită de mine azi):** `go.dev/copyright` și `_content/copyright.md` din același commit: „Except as noted, the
  contents of this site are licensed under the **Creative Commons Attribution 4.0** License, and code is licensed under a
  BSD license” (fișierul `LICENSE` din depozit, BSD cu 3 clauze, „The Go Authors”). „As noted” trimite la regulile
  site-urilor de documentație ale aceleiași firme (pagina `developers.google.com/terms/site-policies`, citită azi): în
  afara licenței rămân **mărcile și semnele firmei** și **imaginile, sunetul, filmele sau paginile din alte locuri**, dacă nu
  scrie altfel. Noi luăm **doar textul**: imaginile ies la D5. Am căutat în fișierele alese alte note de licență: doar
  fonturile Go (licența programului), temele de prezentare și desenele gopher (CC BY 4.0) — nimic care să oprească textul.
- **Cere:** atribuirea „The Go Authors” (și autorul postării, din câmpul `autori`) și adresa paginii; codul din pagini e
  BSD — textul licenței BSD se ține lângă date (din `LICENSE`, commitul de mai sus).
- **Regulile site-ului:** `go.dev/robots.txt`: `Allow: /` (citit azi). Oricum nu citim site-ul: luăm depozitul din git.
- **Ce se ia (regula S2, scrisă aici):** fișierele `.html` și `.md` din `_content/doc/`, `_content/ref/`, `_content/blog/`,
  `_content/security/`, fără `doc/devel/{weekly,pre_go1,release}.html` (liste de schimbări), `doc/tos.html`,
  `doc/conduct.md`, `doc/copyright.md` (texte juridice). Afară: `talks/` (diapozitive), `solutions/` (studii de caz ale
  firmelor, reclamă și mărturii), `tour/` (copie parțială), `AUTHORS` / `CONTRIBUTORS` (liste de nume), șabloanele.
  Rezultă **385 de fișiere, 4.028.266 o.** (MĂSURAT), listate cu id-ul lor git în `go-fisiere.tsv`.
- **Cum se aduce (~10 MB în tot, MĂSURAT):**
  `git clone --filter=blob:none --no-checkout https://github.com/golang/website.git` →
  `git sparse-checkout set --no-cone` cu cele 385 de căi (prefixate cu `/_content/`) → `git checkout 7a2ed92…`.
- **Verificarea:** `git rev-parse HEAD:_content/<cale>` egal cu id-ul din `go-fisiere.tsv`, pentru toate 385.
- **Curățarea (din `_content/`, cu căile relative, ca `id` să fie calea):**
  `doc_text --iesire <dosar>/go --sursa "go.dev (golang/website 7a2ed92)" --licenta "CC BY 4.0, The Go Authors" <cele 385 de căi>`
- **Predicția:** 263 de pagini intră, 122 ies ca prea scurte (D9; 3.666 de cuvinte: anunțuri, pagini-tabel ale
  sondajelor), **427.099 de cuvinte**, 1.584 de bucăți de cod, 514 incluziuni de cod scoase, 183 de paragrafe scoase lângă
  ele (4.530 de cuvinte); `numaratori.json` identic cu `asteptat-go.json`.

## C. Ce intră în hub, ce rămâne pe TUF
În hub: `biblioteca/manifeste/programare-en.json` (adresele, licențele, commitul, octeții, sumele, cele două
`numaratori.json`). Pe TUF, lângă date: `texte.jsonl` (câte un rând pe pagină, cu `autori` și licența), textul licenței
BSD și o notă de atribuire pentru SICP (CC BY-SA 4.0). Pe raft intră abia după citirea întreagă de cititori (§5 din fișă).
**Unealta:** `biblioteca/unelte/doc_text` **din commitul hub-ului `0433e529ab6bcbfb2d024520de2985ed21b46bf5`** (`git worktree add … 0433e529`, apoi `cargo build --release`; testele: `cargo test`, 20 trec). Versiunile de după (25 dec: D2c, D6b, D8b, `--fara-sabloane`, pentru paginile Sphinx) pot schimba cifrele din `asteptat-*.json`.
