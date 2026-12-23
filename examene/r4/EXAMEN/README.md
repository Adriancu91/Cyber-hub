# R4 — cum se rulează (întâi pe TUF, apoi pe workstation; textele rămân pe mașini)

**Regula lui Adrian (23 dec 2026 10:48): doar examen, niciodată text de învățare; textele nu intră în hub.**
**Rularea pe TUF (Adrian, 23 dec 19:44):** de Laborator, abia după ce centrul a verificat programul; date publice;
programul citește `robots.txt` și se oprește dacă interzice sau la orice eroare, **în afară de 404 / 410** („nu
există” = fără restricții, hotărârea lui Adrian 23 dec 23:09, scrisă în jurnal și în manifest la `"robots"`, din
versiunea 1.3); fișierele rămân pe TUF; fără să
încurce bancul și simulările (cel mult o cerere la 2 s, câteva zeci de fișiere mici).
**Pazele cerute de centru (23 dec 20:22), în `aduce.py` de la versiunea 1.1:** nicio redirecționare spre altă gazdă
(se refuză, rând în jurnal); cel mult **50 MB pe fișier** (`--max-fisier-mb`) și **3 000 MB în total** descărcați și
scriși (`--max-total-mb`) — la plafonul total se oprește curat, scrie manifestul cu ce are (`"oprit"`) și iese cu
codul 2; numele `.zip` trec prin aceeași curățare a caracterelor ca PDF-urile; pauza nu coboară sub 2 s.
`DEST` = un dosar în afara hub-ului și în afara datelor de antrenare (TUF: de ex. `~/kronos-r4`; workstation:
`D:/kronos/examene_r4`). Programele sunt doar Python standard; `scurgeri.py` cere numpy, la `.parquet` și pyarrow.
Nu se instalează nimic.

## Pe TUF (Laboratorul)
| pas | comanda (din `examene/r4/program/`) | ce iese | durata |
|---|---|---|---|
| 0 | `python3 -m unittest test_r4` | 15 teste „OK” (unul se sare fără `qpdf`) | secunde |
| 1 | `python3 aduce.py --dest DEST` | `DEST/fisiere/*.pdf`, `DEST/MANIFEST_R4_SURSE.json` | ~10 min – 2 h (la 250 kB/s: 100 MB ≈ 7 min, 1 GB ≈ 67 min) |
| 2 | `python3 aduce.py --dest DEST --verifica` | „N / N ok” | secunde |
| 3 | `python3 construieste.py --dest DEST --al-doilea pdftotext` (fără `--al-doilea` dacă lipsește `pdftotext`) | `itemi_r4.jsonl`, `raport_construire.json`, `previzualizare.txt`, `MANIFEST.json`, `SHA256SUMS` | minute |

Înapoi spre hub merg **doar**: `MANIFEST_R4_SURSE.json` (adrese și sume, fără texte), `raport_construire.json` (nume de
fișiere și numărători) și `SHA256SUMS` — de exemplu în `laborator-tuf/`, de unde le copiază agentul `examene` în
`examene/r4/`. **Niciodată** `itemi_r4.jsonl`, `text/`, `previzualizare.txt` sau PDF-urile.
Dacă pasul 1 găsește 0 fișiere ori pasul 3 dă 0 perechi: paginile au altă structură decât am presupus (nu le-am putut
citi din cloud). Se trimit manifestul + raportul (fără texte) și programul se repară; nu se taie nimic de mână.

## Pe workstation (executantul Kronos)
| pas | comanda | ce iese |
|---|---|---|
| 4 | `python aduce.py --dest DEST --compara MANIFEST_R4_SURSE.json` (manifestul de pe TUF, din hub) | aceleași fișiere; „0 diferite” (altfel stop: site-ul s-a schimbat) |
| 5 | `python construieste.py --dest DEST` (aceleași opțiuni ca pe TUF) | `SHA256SUMS` identic cu cel de pe TUF (altfel stop) |
| 6 | `python scurgeri.py --dest DEST --antrenare <W2 antrenare.txt> <conversația .jsonl> <hrana> … --iesire DEST/scurgeri_r4.json` | ce iese din examen și de ce; „potriviri rămase: 0” (~1–2 h pe W2) |
| 7 | unealta Kronos: biții pe fiecare rând din `itemi_r4.jsonl` → `biti.jsonl` `{"id", "biti", "octeti"}` (biți doar pe `raspuns`, `prompt` în față, tăiat din stânga) | `biti.jsonl` |
| 8 | `python noteaza.py --dest DEST --raspunsuri biti.jsonl --excluse DEST/scurgeri_r4.json --iesire nota_r4.json` | nota pe părți |

Din `scurgeri_r4.json` merg în hub doar numerele (`pe_parte`, `ani_scosi`, `motive`, `potriviri_ramase_in_ce_se_noteaza`).

## Formatul unui rând din `itemi_r4.jsonl`
`id`, `examen` (`R4-EN-MAT` / `R4-EN-RO` / `R4-BAC-MAT` / `R4-BAC-RO`), `grup`, `conditie` (`alegere` / `biti`), `prompt`,
`raspuns`, `corect` (la alegere: exact una din cele 4 variante e `true`), `pasaj`, `an`, `sesiune`, `url_subiect`,
`url_barem`, `sha256_subiect`, `sha256_barem`, `temei`.

## Cum verifică centrul programul (înainte de rularea pe TUF)
1. `python3 -m unittest test_r4` → 20 „OK”, ~50 s (`TestPaze` — redirecționarea, plafoanele; `TestViteza` — limita de
   viteză, centrul 23 dec 22:02; `TestRobotsLipsa` — 404 și 410 → continuă, 500 / 403 / „Disallow” → oprit, nimic
   descărcat, Adrian 23 dec 23:09); sumele programelor = `EXAMEN/SHA256SUMS_PROGRAME`.
2. Citirea codului `aduce.py`: o singură gazdă (`subiecte.edu.ro`); `robots.txt` citit întâi; 404 / 410 = fără restricții
   (`ROBOTS_LIPSA`, rândul `"robots"` în manifest); oprire la orice altă eroare
   (`OPRIT: robots.txt nu se poate citi`) sau la interdicție (`robots.txt nu dă voie`); doar adrese sub
   `https://subiecte.edu.ro/<an>/`; doar `.pdf` / `.zip` cu nume de română / matematică; pauză ≥ 2 s între cereri;
   redirecționările doar pe aceeași gazdă (`_DoarAceeasiGazda` + a doua pază după răspuns); plafoanele (`Client._citeste`,
   `Client.scrie`, membrii din `.zip` citiți cu plafon); limita de viteză `--viteza-max-kb` (implicit 250 kB/s, media pe
   fiecare răspuns: `Client._citeste` citește bucăți de cel mult 64 KB și doarme cât trebuie; 0 sau mai puțin = refuz);
   nicio scriere în afara lui `--dest`; nimic trimis nicăieri (doar cereri GET).
3. Proba pe un server local (cum am făcut aici): `aduce.py` are o opțiune ascunsă `--baza http://127.0.0.1:PORT`,
   doar pentru probe; pe TUF nu se folosește.
