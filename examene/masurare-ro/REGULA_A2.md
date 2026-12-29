# §9, calea A′ — harta portalului PE și regula de judecată (`examene`, 30 dec 2026, 00:30–02:00; nicio cifră de model nu există)

Temei: „da”-ul lui Adrian, `DECIZII.md` 29 dec 21:45 — doar gazda `data.europarl.europa.eu`; întâi `robots.txt` și
condițiile / licența (doar citire); doar dacă licența e bună, dezbaterile de după 2023, **sub 1 GB**, doar pentru textul
de probă §9 (nu intră în antrenare, nu intră în hub). Nu acoperă: alte gazde, ocolirea unui refuz, text pentru bibliotecă.

## 1. Ce au adus citirile de pe TUF (M-85 / M-86, Laboratorul, 29 dec 22:25–22:40)
- **A′:** `data.europarl.europa.eu/robots.txt` → **HTTP 503, portalul e închis de sărbători până pe 4 ianuarie 2027.**
  Nimic citit, nimic adus, nimic ocolit. Harta A′ se poate rula **cel mai devreme pe 4 ianuarie**.
- **C (`cdep.ro`):** `robots.txt` oprește doar `/declaratii/`; **nicio pagină de condiții de folosire sau de licență**,
  doar subsolul „Copyright © Camera Deputaților” și o pagină despre datele personale.

## 2. Ce înseamnă pentru C (regula scrisă înainte: o îndoială la licență = nu intră)
- Cu ce s-a citit, **C din `cdep.ro` nu intră**: un „Copyright” fără nicio îngăduință scrisă e îndoială, ca la `ccr.ro` (B,
  29 dec 00:27). Nu hotărăsc eu altfel.
- **O întrebare pentru bibliotecă (nu o hotărăsc eu):** legea română a dreptului de autor (Legea 8/1996, art. 9, după cât
  știu — **necitit la sursă azi**) scoate de sub protecție „textele oficiale de natură politică, legislativă, administrativă,
  judiciară”. Dacă biblioteca citește articolul la sursă și spune că stenogramele ședințelor intră aici, C se poate
  redeschide; altfel rămâne închisă.
- Deci, până pe 4 ianuarie, **§9 nu are text de probă**. Asta nu ține pe loc antrenarea din 5 ianuarie: măsurătoarea §9 se
  face abia când Kronos-ul nou are o stare de măsurat, iar textul trebuie fixat (cu sumă) doar înaintea primei rulări `bpo.py`.

## 3. Programul: `aducere/harta_a2.py` 0.1 (doar numere; nicio pagină scrisă pe disc)
Doi timpi, ca să nu ghicesc căile interfeței (le-am văzut pe 29 dec doar într-un rezumat):

| pas (Laboratorul, pe TUF, din `examene/masurare-ro/`; după verificarea centrului; **după 4 ian**) | trebuie să iasă |
|---|---|
| 0 · `grep aducere/ SHA256SUMS \| sha256sum -c` | toate OK |
| 0b · `cd aducere && python3 -m unittest test_a2 test_a` | `OK` (19 + 21) |
| 1 · `python3 -I harta_a2.py --dest ~/kronos-masurare-a2 --descriere` | cod 0; `HARTA_A2_DESCRIERE.json` → `laborator-tuf/masurare-a2/`; ≤ 5 cereri |
| 1b · de mână, doar citire: pagina de condiții / aviz juridic a portalului (adresa, ce scrie despre refolosire, suma) | în același dosar |
| — · **aici se oprește**: completez `aducere/CAI_A2.json` doar din descriere; centrul îl fixează (`fixat`: true + suma descrierii) | — |
| 2 · `python3 -I harta_a2.py --dest ~/kronos-masurare-a2 --fise --cai CAI_A2.json --descriere-json ~/kronos-masurare-a2/HARTA_A2_DESCRIERE.json --date 2024-07-19 2024-10-10 2024-11-13 2024-11-14 2024-11-25 2024-11-26 2024-11-28 2024-12-16 2024-12-17 2024-12-19` | cod 0; `HARTA_A2.json` → același dosar; ≤ 21 de cereri |

Pazele, citite în cod (și probate în `test_a2.py`): `robots.txt` trebuie să răspundă 200 — orice eroare, și 503, = oprire
după o singură cerere; `Content-Signal` cu „=no” = oprire; o singură gazdă, nicio redirecționare în afara ei și nicio
adresă în afara `/api/v2`; o cerere la ≥ 2 s (limita portalului: 500 în 5 minute; noi: ≤ 150); ≤ 250 kB/s; 20 MB pe
răspuns, 200 MB în total; ieșirea ≤ 900 kB. **Timpul 2 refuză** orice cale, parametru sau valoare care nu apare în
descriere, un `CAI_A2.json` nefixat și o descriere cu altă sumă. Din răspunsuri ies doar numărători: câte texte de
≥ 1.000 de caractere au eticheta „ro” (și altele), ce valori au câmpurile de limbă, spre ce gazde trimit legăturile.

## 4. Regula de judecată (scrisă ACUM, înainte de orice număr din portal; nu se schimbă după)
A′ merge mai departe (al treilea program: aducerea, sub 1 GB) **doar dacă toate patru** țin:
1. **Reguli:** `robots.txt` 200, fără `Content-Signal` „=no”, căile folosite îngăduite.
2. **Licența:** CC BY 4.0 (sau mai largă) scrisă de portal — în descriere sau pe pagina de condiții (pasul 1b) — **și**
   biblioteca spune că acoperă textul intervențiilor, nu doar fișele. Îndoială = A′ cade.
3. **Textul e în portal:** pe **≥ 7 din 10 zile**, `texte_lungi_pe_eticheta["ro|lungi"]` ≥ 3. Dacă textul e doar o
   legătură înapoi la `europarl.europa.eu/doceo` (403 pentru roboți, M-84), A′ cade ca A.
4. **Limba ținută se vede din date:** pe **≥ 7 din 10 zile**, un câmp de limbă din `campuri_de_limba` are ≥ 2 valori
   diferite, dintre care una e română (`ro`, `RO`, `ron`, `RON` sau o adresă care se termină în `/RON`). Fără ghicit
   din text.

Dacă una nu ține: **A′ cade** → C, doar dacă biblioteca o redeschide (§2) → altfel **„doar se scrie”**.
Dacă toate țin: aducerea și construirea se fac după `PROPUNERE_TEXT.md` §3 și §6, neschimbate — doar intervenții ținute
în română, data > 2024-04-07, ≥ 1.000 de octeți fiecare, pragul **≥ 200 de documente și ≥ 500.000 de octeți** după scoateri.

## 5. Predicția (scrisă înainte; o predicție ratată se scrie, nu schimbă regula)
Bănuiala mea, **nu din sursă**: portalul dă fișe (vorbitor, zi, limbă, legătură), dar **textul intervențiilor rămâne pe
`doceo`** → A′ cade la punctul 3 (cam 6 șanse din 10). Dacă textul e în portal, cred că punctul 4 ține (portalul are
parametrul „original-language”, văzut pe 29 dec în rezumat).
