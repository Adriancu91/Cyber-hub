# §9, sursa A — programul de aducere și construire a textului de probă (`examene`, 29 dec 2026, versiunea 0.1)

Pentru măsurătoarea §9 (Kronos-ul nou față de GPT-Neo Romanian 125M, doar măsurat). Sursa A din `../PROPUNERE_TEXT.md`:
**stenogramele Parlamentului European, legislatura 10 (din iulie 2024), doar intervențiile ținute în română**. Textele
**nu intră în hub și nu intră în nicio antrenare**. În hub vin doar programele, harta (numere), manifestul (adrese și sume)
și, la sfârșit, suma lui `proba_a.jsonl`.

| fișier | ce e |
|---|---|
| `aduce_a.py` | `--harta` (o dată, doar numere, nicio pagină pe disc) → `HARTA_A.json`; `--aduce` → `pagini/` + `MANIFEST_A.json`; `--verifica` |
| `construieste_a.py` | paginile → `proba_a.jsonl` + `proba_a.raport.json`, după `PROPUNERE_TEXT.md` §3 / §6 |
| `REGULA_A.json` | cum se citește pagina (blocul-intervenție, vorbitorul, procedura, semnul limbii) — **NEFIXATĂ**: se completează după hartă |
| `test_a.py` | 21 de teste, pe un site inventat pe 127.0.0.1 (`python -m unittest test_a`, ~11 s, doar biblioteca standard) |
| `harta_a2.py` | **calea A′** (portalul de date al PE, 30 dec): `--descriere` → `HARTA_A2_DESCRIERE.json`; `--fise` → `HARTA_A2.json`; doar numere — pașii și regula în `../REGULA_A2.md` |
| `CAI_A2.json` | căile pentru `--fise` — **NEFIXAT**: se completează doar din descriere, se fixează de centru |
| `test_a2.py` | 19 teste, pe un portal inventat pe 127.0.0.1 (`python -m unittest test_a2`, ~8 s) |

## De ce în doi timpi (hartă, apoi aducere)
Din cloud site-ul nu se citește (29 dec, 04:30: paginile răspund 200, dar conținutul nu ajunge; `robots.txt` nu s-a putut
citi). Sigur se știe doar **forma adresei**, din rezultatele unei căutări publice de azi:
`https://www.europarl.europa.eu/doceo/document/CRE-10-AAAA-LL-ZZ_RO.html` („Stenograma dezbaterilor - Joi, 28 noiembrie 2024”).
Cum e marcată limba fiecărei intervenții și dacă o zi trimite la alta **nu le ghicesc**: le arată harta. Ca la R4 (1.4).

## Pazele (citite în cod)
- `robots.txt` întâi și trebuie să răspundă 200; **orice eroare, și 404, = oprire** (hotărârea „404 = fără restricții” e doar
  pentru `subiecte.edu.ro`); un rând `Content-Signal` cu „=no” = oprire (ca la `legislatie.just.ro`); fiecare adresă doar dacă
  `robots.txt` o îngăduie și numelui programului, și lui `*`.
- O singură gazdă, nicio redirecționare în afara ei; pe gazdă, **doar** `/doceo/document/CRE-10-…_RO.html` (+ `robots.txt`).
- Doar zile după 7 apr 2024 și până la `--pana`; o cerere la ≥ 2 s (în cod, fără opțiune de ocolit); ≤ 250 kB/s; 20 MB pe
  pagină, 2.000 MB în total, cel mult `--max-pagini` (400) pagini; oprire curată cu codul 2.
- Harta: niciun rând din intervenții, nicio pagină scrisă; ≤ 900 kB.

## Pașii pe TUF (Laboratorul, după verificarea centrului; nimic descărcat înainte de „da”-ul pentru sursă)
| pas | comanda (din `examene/masurare-ro/aducere/`) | trebuie să iasă |
|---|---|---|
| 0 | din `masurare-ro/`: `grep aducere/ SHA256SUMS \| sha256sum -c` | 4 / 4 OK |
| 0b | `python3 -m unittest test_a` | `OK` (21) |
| 1 | `python3 -I aduce_a.py --dest ~/kronos-masurare-a-harta --harta --date 2024-07-19 2024-10-10 2024-11-13 2024-11-14 2024-11-25 2024-11-26 2024-11-28 2024-12-16 2024-12-17 2024-12-19` | cod 0, `HARTA_A.json` → în hub, `laborator-tuf/masurare-a/` |
| — | **aici se oprește**: din hartă fixez `REGULA_A.json` (și centrul cu Kronos o semnează), cu sumă nouă | — |
| 2 | `python3 -I aduce_a.py --dest ~/kronos-masurare-a --aduce --date <aceleași zile> --pana 2026-12-29` | cod 0; `MANIFEST_A.json` → în hub |
| 3 | `python3 -I aduce_a.py --dest ~/kronos-masurare-a --verifica` | `N / N ok` |
| 4 | `python3 -I construieste_a.py --dest ~/kronos-masurare-a --regula REGULA_A.json` | `proba_a.raport.json` → în hub (doar numere, id-uri, sume) |
Apoi, ca în `../PROPUNERE_TEXT.md` §3.5: id-urile merg în lista de scos a amestecului, unealta de scurgeri CM-1 pe amestecul
final, a doua rulare a pasului 4 cu `--scoate`, suma finală în hub înainte de prima rulare a lui `bpo.py`.

Harta are 10 zile, cele văzute azi în căutare; 10 cereri + `robots.txt`, la 2 s: sub un minut.

## Predicția (scrisă înainte de hartă; regula de judecată: o predicție ratată se scrie, nu schimbă nimic din regulă)
Bănuiala mea, **nu din sursă**: pagina română a unei zile pune fiecare intervenție în limba vorbitorului, cu un semn „(XX)” la
început pentru limba ținută. Dacă e așa: harta arată pe fiecare zi citită ≥ 3 limbi la `semne_limba_la_inceput_de_bloc`, iar
„RO” pe ≥ 7 din cele 10 zile. Dacă nu e așa (de ex. toate traduse sau limba doar în atribute), **nu se lipește nimic**: se
scrie în stare și centrul decide (C rămâne rezerva). Pentru A întreagă (iul 2024 – dec 2026): ≥ 200 de intervenții în română
de ≥ 1.000 de octeți — pragul de 1.000 o. taie multe intervenții de un minut (~900–1.100 o.), de aceea nu mai mult de atât.
