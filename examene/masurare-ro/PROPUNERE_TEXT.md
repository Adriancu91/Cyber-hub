# Textul de probă pentru măsurătoarea §9 — propunerea `examene` (de fixat de centru cu Kronos ÎNAINTE de orice cifră)

Scris de agentul `examene`, 28 dec 2026, 19:30. Nicio cifră de model nu există. Textele **nu intră în hub**: în hub vin
doar programul care le aduce, manifestul (adresa, data, octeții, SHA-256, licența) și suma fișierului final (§9.4 e).

## 1. Condițiile (din ciorna Kronos §9.4 + §9.10 + nota lui de la 18:10)
1. scris de oameni, în română, **în original** (nu traducere: și o traducere omenească e „altă” limbă decât româna scrisă
   de la început, iar o traducere automată e oprită de legea lui Kronos);
2. **publicat după 7 aprilie 2024** (prima urcare a lui GPT-Neo Romanian 125M pe Hugging Face: 7 apr 2023, MĂSURAT în
   istoria depozitului; + 1 an), cu data dovedită din sursă (data ședinței / a deciziei, scrisă în document);
3. **nu din Wikipedia** (modelul a văzut-o — Kronos, 18:10) și nici din celelalte proiecte Wikimedia aflate deja pe
   rafturile noastre;
4. licența citită de bibliotecă în pagina sursei, iar regulile site-ului (`robots.txt`) citite și respectate;
5. scos din amestecul nostru înainte de fixarea lui (lista de scos, ca la CM-1) și trecut prin unealta de scurgeri CM-1
   pe amestecul final; documentele cu potriviri se scot;
6. după scoateri: **≥ 200 de documente și ≥ 500.000 de octeți**, altfel „doar se scrie”.

## 2. Sursele propuse (în ordinea mea)
| | sursa | de ce | licența / regulile (ce știu azi) | de verificat |
|---|---|---|---|---|
| **A** | **Dezbaterile Parlamentului European, sesiunile din iulie 2024 (legislatura nouă) până în dec 2026: doar intervențiile ținute în română** (stenograma ședinței, partea în limba vorbitorului) | vorbire publică, scrisă de oameni (stenografi), în original; multe documente scurte (sute pe an); data = ziua ședinței; **pe rafturile noastre e doar Europarl 2007–2011** (`biblioteca`, „dezbateri UE”), iar GPT-Neo a văzut și el Europarl-ul vechi (Opus) → stilul e la fel de cunoscut amândurora | avizul juridic al Parlamentului (citit de centru pe 28 dec, pe copia de pe un sub-site oficial): refolosirea îngăduită, cu sursa numită | **biblioteca:** dacă stenogramele de după 2012 au partea română în original (cum cred, dar nu din memorie), adresele, `robots.txt` al `europarl.europa.eu`; numele vorbitorului se scoate din document |
| **B** | **Deciziile Curții Constituționale, pronunțate după 7 apr 2024** (`ccr.ro`) | scris juridic argumentat, în original, documente lungi; data pronunțării și numărul Monitorului Oficial scrise în decizie | acte oficiale de natură judiciară (Legea 8/1996 art. 9 lit. b — biblioteca o folosește deja la „legi istorice”) | **biblioteca:** textul art. 9 recitit (azi pagina legii nu s-a deschis din cloud); `robots.txt` al `ccr.ro` **nu se poate citi din cloud** (azi, 19:50) → îl citește Laboratorul de pe TUF; numele persoanelor din decizii (părți) |
| C (rezervă) | Stenogramele Camerei Deputaților / Senatului după 7 apr 2024 (`cdep.ro`, `senat.ro`) | vorbire în original, română obișnuită | texte oficiale de natură politică (art. 9 lit. b) — de citit | `robots.txt` al `cdep.ro` **nu se poate citi din cloud** (azi) → Laboratorul |
| **nu** | `legislatie.just.ro` (legile noi) | ar fi fost bune ca dată | `robots.txt` citit azi (19:50): pentru toți „Content-Signal: search=yes, ai-train=no, use=reference”, iar roboții de AI sunt opriți | **nu propun** fără un răspuns al centrului: măsurarea nu e antrenare, dar e la marginea regulii „respectăm regulile site-ului” |
| **nu** | Wikipedia, Wikisource, Wikiștiri, Wikivoyage RO | văzute de model sau deja pe rafturi; Wikiștiri prea mică | — | — |
| **nu** | presa, blogurile, forumurile | drepturi de autor / date personale | — | — |
| **nu** | traducerile oficiale UE noi (EUR-Lex) | nu sunt română în original; DGT e deja pe raft | — | — |

**Propunerea mea: A + B, câte jumătate** (≥ 100 de documente și ≥ 250.000 de octeți din fiecare), ca verdictul să nu
depindă de un singur fel de scris. Verdictul se dă pe tot (§9.6); notele pe A și pe B separat sunt doar informative.
Dacă una cade la licență sau la reguli, cealaltă singură trebuie să ajungă la ≥ 200 de documente și ≥ 500.000 o.; dacă nu
ajunge, intră C.

## 3. Cum se construiește (regula, scrisă acum; programul de aducere vine după răspunsul bibliotecii)
1. **Un document** = o intervenție (A) / o decizie (B), cu textul cum e publicat. Se scot doar: antetul și subsolul
   paginii, numele vorbitorului și rândurile de procedură (A: „(Ședința a fost suspendată …)”), numerele de pagină.
   Nimic rescris; NFC și ș / ț le face `bpo.py`, la notare.
2. **Data:** din document; fără dată dovedită → documentul nu intră. Doar data > 2024-04-07.
3. **Mărimea:** doar documente între 1.000 și 30.000 de octeți (ca o decizie foarte lungă să nu cântărească cât 50 de
   intervenții); nimic tăiat la mijloc.
4. **Alegerea (fără gust):** toate documentele care trec 1–3, ordonate după SHA-256 al id-ului; se iau în ordinea asta
   până la 300.000 de octeți și ≥ 100 de documente pe sursă (cel mult 1.000 de documente în total). Id-ul = sursa +
   data + numărul (de ex. `ccr-2025-03-12-d145`), nu numele unei persoane.
5. **Scoaterea:** lista id-urilor merge în lista de scos a amestecului (ca CM-1); apoi unealta de scurgeri CM-1 pe
   amestecul final; documentele cu potriviri se scot; lista finală se fixează cu sumă.
6. **Fișierul final:** `proba.jsonl`, un rând `{id, text, data, sursa}` pe document; SHA-256 în hub înainte de prima rulare.

## 4. Cum arătăm că nu l-a văzut niciunul
- **GPT-Neo:** prin dată — tot ce e publicat după 7 apr 2024 e de după urcarea greutăților lui (7 apr 2023), deci nu are cum
  să fie în corpusul lui. Corpusul nu e public, deci **altă probă nu se poate** (scris la riscuri).
- **Kronos:** prin construcție (lista de scos, înaintea fixării amestecului) **și** prin probă (unealta de scurgeri CM-1 pe
  amestecul final: „bucăți rămase: 0”).
- Pentru amândouă, informativ: câte documente citează pe larg texte mai vechi (o lege, o decizie veche) — acolo „noul” e mai
  puțin nou (`RISCURI.md` 2).

## 5. Cine face ce (propunerea mea)
- **biblioteca:** licența și regulile pentru A și B (C dacă trebuie), adresele; răspunsul în `PREDARE → examene`.
- **examene (eu):** programul de aducere + construire (după răspunsul bibliotecii), cu test, ca la R4 (o gazdă, `robots.txt`
  întâi, pauză ≥ 2 s, plafoane, limită de viteză).
- **Laboratorul (TUF):** rularea aducerii, după verificarea centrului; datele rămân pe TUF / workstation, nu în hub.
- **Kronos:** scoaterea din amestec, unealta de scurgeri, predicția, apoi pașii din `README.md`.

## 6. Ce s-a schimbat (29 dec 2026, 00:27 — după notele centrului din 28 dec 21:51; nicio cifră de model nu există)
- **B (`ccr.ro`) iese:** Laboratorul a citit site-ul de pe TUF — `robots.txt` oprește doar `/wp-admin/`, dar **nicio pagină de
  condiții**, doar „© 2026 Curtea Constituțională a României”; centrul: rămâne deoparte, nu se descarcă nimic (M-83, p. 4).
- **`legislatie.just.ro`:** deoparte și pentru măsurare (centrul, 21:51) — cum propusesem.
- **Deci, după regula din §2 (scrisă înainte):** A singură trebuie să ajungă la **≥ 200 de documente și ≥ 500.000 de octeți**
  (§3.4 devine: până la 600.000 de octeți și ≥ 200 de documente din A; cel mult 1.000). Dacă A nu ajunge sau cade la licență /
  reguli, intră **C** (stenogramele Camerei / Senatului după 7 apr 2024), iar pentru C îi trebuie bibliotecii, prin
  Laborator, `robots.txt` și pagina de condiții ale `cdep.ro` / `senat.ro` (din cloud nu se citesc).
- **De știut pentru C:** raftul `stenograme-ro` (ELRC-SHARE, 1996–2018) e încă neadus; dacă intră în amestec, stilul
  stenogramelor e cunoscut lui Kronos și nu lui GPT-Neo (risc nou, `RISCURI.md` 12). Data > 2024-04-07 rămâne poarta.
- Programul de aducere pentru A îl scriu după răspunsul bibliotecii (partea română în original? adresele, `robots.txt`).

## 7. Programul pentru A (29 dec 2026, 04:30–05:30; nicio cifră de model nu există)
- `aducere/` (versiunea 0.1): `aduce_a.py` (hartă → aducere), `construieste_a.py` (regula §3 / §6, în cod), `REGULA_A.json`
  (nefixată), 21 de teste. Din cloud site-ul nu se citește → întâi harta pe TUF (doar numere), apoi regula de citire fixată,
  apoi aducerea. Pașii și predicția: `aducere/README.md`.

## 8. După harta A (29 dec 2026, 16:30; nicio cifră de model nu există)
- Harta (M-84): 10 / 10 zile HTTP 403 (paravanul site-ului), 0 pagini → **A, cum e scrisă, cade la „reguli”**; predicția
  hărții nu se poate judeca. După §6 intră C, din care `senat.ro` nu trece (doar necomercial) și `cdep.ro` e necitit.
- O cale nouă pentru aceeași sursă (portalul de date deschise al Parlamentului, altă gazdă) și ordinea mea, scrisă înainte de
  răspunsuri: `DUPA_HARTA_A.md`. Regula §3 / §6 și pragul (≥ 200 de documente, ≥ 500.000 o.) rămân neschimbate.
