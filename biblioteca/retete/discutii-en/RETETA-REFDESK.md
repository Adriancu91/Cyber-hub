# Rețeta `discutii-en` D1: aducerea arhivelor „Reference desk” ale Wikipediei EN, până în 2022 (după Î10, Î24, Î30)

Scrisă de sesiunea `biblioteca`, 25 dec 2026, 01:05. Doar **aducerea** paginilor brute pe TUF; curățarea (R1–R9,
F1–F15, `NUME`) vine într-un program Rust separat, apoi cititorii, apoi proba a patra (`rafturi/discutii.md` §3d).
În hub nu e niciun text: doar adrese, sume și numărători. **Aprobarea e a lui Adrian** (sursă nouă de adus, punctul 7).

## Sursa și licența
- **Arhiva:** `https://dumps.wikimedia.org/enwiki/20261201/`, fișierele `enwiki-20261201-pages-articles-multistream*.xml-p*.bz2`
  (71 de părți) și indicii lor `…-multistream-index*.txt-p*.bz2` (71 de fișiere, 285.960.574 o. în tot, MĂSURAT din
  `dumpstatus.json`). Nu se aduce nicio arhivă întreagă: doar indicii (citiți în flux) și **bucățile bz2** care au paginile.
- **Licența:** CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`, citită 24 dec; catalog 9.7). Atribuirea: titlul
  paginii și „Wikipedia contributors”; ce facem din ea rămâne CC BY-SA 4.0.
- **Regulile site-ului:** `en.wikipedia.org/robots.txt` oprește programele pe `/w/` și `/api/` → nimic din site; doar din
  `dumps.wikimedia.org`, câte o cerere la 2 secunde, cu un nume de program limpede (`User-Agent`).

## Ce se ia (regula A1, scrisă înainte)
1. Lista: `martor/refdesk_index.sh` (citește în flux cei 71 de indici, păstrează rândurile `Wikipedia:Reference desk/`).
2. Din ea, doar paginile de arhivă cu anul ≤ 2022 (Î10): titlul se potrivește cu
   `^Wikipedia:Reference desk/Archives/<birou>/<an> <Lună>( <zi>)?$`, anul ≤ 2022.
   **Așteptat (MĂSURAT pe 25 dec, 00:53):** 41.405 pagini de arhivă cu forma aceasta, **36.172 până în 2022**, pe birouri:
   Humanities 5.775, Science 5.764, Language 5.234, Computing 5.199, Miscellaneous 5.127, Entertainment 4.732,
   Mathematics 4.335, „Computers and technology” 6. Lista filtrată (rândurile `fișier⇥offset:id:titlu`, în ordinea din
   indici) are **5.659.999 o.**, **SHA-256 `8ee41062b0f5d9820bf5d21b51f1104b1b105b6b7ccf378a1e147bb99107109f`**.
   (La §2 din fișă erau 41.413 / 36.180, cu o potrivire mai largă a titlului; cifrele de aici sunt cele care contează.)
3. **Bucățile bz2:** 6.594 de perechi (fișier, offset) distincte, în 53 de fișiere. O bucată = un flux bz2 de la offset
   până la următorul offset din indice (100 de pagini). Mărimea: pe 8 bucăți luate la întâmplare, **136.126 o. în medie**
   comprimat (MĂSURAT) → **~0,9 GB** în tot (SOCOTIT). Din fiecare bucată se păstrează doar paginile din listă (după `id`).

## Cum se aduce
- Cererile `Range: bytes=<offset>-<offsetul următor − 1>` (offsetul următor din indice; dacă e ultima bucată a
  fișierului, până la capăt), **una la 2 secunde** → 6.594 × 2 s ≈ **3 h 40 min**; prioritate mică; se poate opri și
  relua (se ține minte ultima bucată adusă).
- Fiecare pagină păstrată: `id`, titlul, revizia (`<revision><id>`, ora), textul brut, SHA-1 dat de arhivă
  (`<text sha1=…>`), într-un `refdesk-2022.jsonl` pe TUF, în dosarul bibliotecii (`biblioteca-kronos`).

## Cum se verifică
1. SHA-256 al listei filtrate = cel de mai sus; numărul de pagini = 36.172.
2. Pentru fiecare pagină: SHA-1 al textului (base36, cum îl scrie arhiva) = cel din `<text sha1=…>`.
3. În hub: `biblioteca/manifeste/refdesk-2022.json` — adresele, licența, data arhivei, octeții aduși, numărătorile pe
   birouri și pe ani. **Nimic din texte în hub.**

## Ce nu face rețeta
Nu curăță și nu pune nimic pe raft. Paginile brute au semnături, nume de utilizator și adrese IP: rămân doar pe TUF,
până trec prin programul de curățare și prin cititori (Î2, Î10, Î15).

## Pasul 2, după aducere: curățarea pe TUF (programul `unelte/curata_refdesk/`, 25 dec, 01:50)
Fără nicio descărcare: programul nostru peste `refdesk-2022.jsonl` adus la pasul 1. Rândurile trebuie să aibă câmpurile
**`titlu`** (ex. `Wikipedia:Reference desk/Archives/Science/2006 August 12`) și **`text`** = conținutul lui `<text>`
**exact cum e în XML** (cu `&lt;`, `&amp;` … neschimbate: programul le desface de două ori, ca martorul).
```
cd biblioteca/unelte/curata_refdesk && cargo build --release && tests/proba/ruleaza.sh
nice -n 19 ./target/release/curata_refdesk --pagini <biblioteca-kronos>/refdesk-2022.jsonl --iesire <biblioteca-kronos>/refdesk-curat
```
- **Ieșirea (pe TUF, nu în hub):** `fire.jsonl` (firele care trec: pagina, secțiunea, titlul, textul curățat, câte nume
  înlocuite), `oprite.tsv` (pagina, secțiunea, motivele — fără text), `numaratori.json` (doar numere: pe motive și pe birouri).
- **Timpul:** ~9 minute pentru 36.172 de pagini (SOCOTIT din 89 de pagini măsurate aici); un singur fir de procesor.
- **Cum se verifică:** `numaratori.json` are `"pagini": 36172` și `"randuri_stricate": 0`; în hub vine doar
  `numaratori.json`, ca `biblioteca/manifeste/refdesk-2022-curat.json`. Așteptat (SOCOTIT din 60 de pagini la întâmplare,
  `rafturi/discutii.md` §3e): ~81 % din fire trec, ~55 de milioane de cuvinte; sub 60 % sau peste 95 % → mă uit la reguli
  înainte de cititori.
- **Ce urmează pe TUF:** cititorii, întreg, pe `fire.jsonl` (foaia `CITITOR.md`), apoi proba a patra (§3d, fără cele 89 de
  pagini deja văzute de programele mele).
