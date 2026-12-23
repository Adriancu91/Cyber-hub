# Sursele de date pentru context lung, în română (pasul 2)

Scris 23 dec 2026. Licențele citite la sursă în aceeași zi (fișa setului de pe Hugging Face, articolul Belebele).
Datele nu se pun în hub: aici stau adresele, sumele și programul care le scoate. Lista cu sume: `MANIFEST_SURSE.json`.

## Ce trebuie la context lung
Nu text nou, ci **documente lungi întregi**: ca modelul să învețe să folosească 2.000–4.000 de simboluri din urmă,
ferestrele de antrenare trebuie să cadă în interiorul unui singur document lung (nu bucăți lipite din texte scurte).
Deci prima sursă e **ce are deja Kronos**, reîmpachetat pe documente; a doua, documente lungi noi din același set.

## Sursele (în ordinea în care le propun)

| # | sursa | licența | mărimea | starea | ce trebuie |
|---|---|---|---|---|---|
| 1 | **W2 deja pe disc**: grupa `carti` (Wikisource RO, 1 dec 2023), `wiki` (Wikipedia RO), Europarl din `ro_alt` | CC BY-SA / domeniu public / Europarl (folosire liberă) — deja notate de Kronos în `docs/DATE_surse.md` | în W2 | **gata** | Kronos alege ferestrele lungi doar din documentele ≥ 8.000 de octeți; nimic de adus |
| 2 | **FineWeb-2 ron_Latn, fișierele de antrenare 1–19** (`train/000_00001…00019.parquet`), doar documentele lungi | ODC-By 1.0 (`license: odc-by` pe fișă); textele rămân ale site-urilor | 19 × ~4,6 GB = 86,8 GB de descărcat; ies ~3,9 % din documente, ~2 GB de text lung pe fișier (măsurat pe fișierul 0) | **acord deja dat** (C-127, bugetul ~25 GB pe disc) | `program/aduna_lungi.py` pe fiecare fișier; sumele fișierelor în `MANIFEST_SURSE.json` |
| 3 | Wikisource RO, copie mai nouă decât 1 dec 2023 (cărțile adăugate după) | domeniu public + CC BY-SA 4.0 | necunoscută (aici serverele Wikimedia au refuzat cererile: 429 / eroare) | de verificat | o descărcare nouă = „da” separat (`REGULI.md` §7) |

**Fișierul de antrenare 0** (`000_00000.parquet`, sursa grupei `web` din W2): `aduna_lungi.py` pe el arată cât iese
dintr-un fișier (cifra mai jos, măsurată aici, în cloud). Documentele lui sunt deja în W2, deci servesc doar la
reîmpachetare (ca sursa 1), nu ca date noi.

## Cât iese (măsurat pe fișierul 0, 23 dec, în cloud)
`aduna_lungi.py` pe `train/000_00000.parquet` (suma verificată, `fc26165c…`): din **3.143.000** de documente,
**122.290** trec regula (3,9 %), cu **1.992.795.643 de octeți** de text (~2,0 GB; în medie ~16.300 de octeți pe
document, adică ~4.500 de simboluri — exact ce trebuie pentru ferestre de 2.048–4.096). Ieșirea avea SHA-256
`941b8519…0c7b` (nu e păstrată: e text deja în W2). Pe fișierele 1–19 ar ieși cam la fel: **~2 GB de text lung nou pe
fișier**. Propunerea mea: 2–4 fișiere (4–8 GB de text lung, ~1,1–2,2 miliarde de simboluri) ajung pentru etapă și
încap în bugetul de disc din C-127 dacă se prelucrează unul câte unul (fiecare parquet ~4,6 GB; ștergerea lui după prelucrare e tot „da” separat).

## Respinse (și de ce)
- **Fișierul de test FineWeb-2** și **Belebele / FLORES-200 ron_Latn**: sunt examenul (C1–C3). Nu intră în antrenare.
- **Seturile de context lung în engleză** (LongBench, RULER, PG-19, „acul în carul cu fân” sintetic): nu sunt română;
  cele sintetice sunt text făcut de program, nu scris de oameni.
- **Traduceri automate** ale seturilor de mai sus și orice set de „instrucțiuni lungi” făcut cu un model: legea lui Kronos.
- **OpenLLM-Ro fineweb2-ro**, **Romanian-BabyLM**: fără licență clară pe fișă (deja respinse de Kronos).
- **Project Gutenberg RO**: doar 5 cărți (catalogul `pg_catalog.csv`, 23 dec), trei dintre ele sigur și în Wikisource
  (Eminescu, Slavici, Caragiale) — deci deja în W2; nu merită.
- **legislatie.just.ro** (legile, texte oficiale fără drept de autor — art. 9 din Legea 8/1996): serverul refuză
  cererile automate (403, 23 dec); de reluat doar dacă centrul vrea, cu acordul pentru descărcare.

## Programul, pe scurt
`program/aduna_lungi.py --parquet train/000_000NN.parquet --iesire lungi_NN.jsonl --manifest lungi_NN.json`:
verifică suma fișierului, păstrează doar documentele ≥ 8.000 de octeți, adunate până în CC-MAIN-2022-40 (înainte de
ChatGPT), cu diacritice, fără e-mail / telefon, fără reclame în engleză, fără Wikipedia (e deja în W2) și fără
depozite de documente; scrie textul + suma fiecărui document și un manifest al ieșirii. Nu schimbă niciun cuvânt.
