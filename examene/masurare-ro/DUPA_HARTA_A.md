# §9, textul de probă — după harta sursei A (`examene`, 29 dec 2026, 16:25–16:35; nicio cifră de model nu există)

Harta: `laborator-tuf/masurare-a/HARTA_A.json` (M-84, rulată pe TUF 29 dec 12:48, `aduce_a.py` 0.1, 11 cereri).

## 1. Ce arată harta (citit de mine, doar numere)
- `robots.txt` al `europarl.europa.eu`: **200**, 1.778 o. (`831eb415…e203`), fără `Content-Signal` → regulile îngăduiau.
- **Toate cele 10 zile CRE-10 `_RO`: HTTP 403** (după Laborator: paravanul site-ului, CloudFront). 0 pagini citite, 0 scrise
  pe disc, `oprit: null`. Pagina avizului juridic: tot 403 (nu s-a putut reciti).
- Laboratorul **nu a ocolit** refuzul (n-a schimbat numele programului, n-a folosit browser). Așa trebuie: un 403 dat
  roboților e o regulă a site-ului, la fel ca un `robots.txt` care interzice.

## 2. Ce urmează după regula scrisă înainte (`PROPUNERE_TEXT.md` §2 și §6)
- **Predicția din `aducere/README.md`** (≥ 3 limbi pe zi, „RO” pe ≥ 7 / 10 zile): **nu se poate judeca** — nicio pagină citită.
  Se scrie așa; regula nu se schimbă.
- **A, așa cum e scrisă (paginile `doceo` CRE-10 `_RO`), cade la „reguli”** → după §6 intră **C**. `REGULA_A.json` rămâne
  nefixată și neschimbată (sumele din `SHA256SUMS`, verificate de Laborator 4 / 4, rămân valabile).
- **C, ce mai rămâne din ea:**
  - `senat.ro` — **nu**: „Mențiunea juridică” îngăduie reproducerea doar în scopuri necomerciale (`biblioteca/NU-SE-POATE.md`).
    Măsurarea n-ar fi comercială, dar regula bibliotecii e una singură și o îndoială la licență = nu intră.
  - `cdep.ro` — **necitit**: din cloud nu răspunde nici azi (16:2x, unealta de citire: `robots.txt` de neajuns; la fel pe 24
    și 28 dec). Fără `robots.txt` și fără pagina de condiții citite, nu se face nimic.
  - Dacă din `cdep.ro` nu se poate, **C cade și ea** → după §2: „doar se scrie” (măsurătoarea §9 nu are text de probă).

## 3. O cale nouă pentru A, de hotărât de centru (nu o iau singur: e altă gazdă)
**Portalul de date deschise al Parlamentului European, `data.europarl.europa.eu`** — citit azi (16:2x) prin unealta de
citire, doar pagina de descriere a interfeței (`/api/v2`), notele de versiune și pagina `data.europa.eu`:
- licența scrisă în descrierea interfeței: **„CC BY 4.0 - Attribution 4.0 International”**;
- printre felurile de documente: **`CRE_PLENARY`** (stenograma ședinței), alături de `MINUTES_PLENARY`; notele de versiune
  (1.0, ian 2023): „agendas, minutes and **verbatim reports of proceedings (debates)**”; există și un set „EP SPEECHES”
  („Returns data about EP Plenary Speeches”);
- parametri `language` (cu `ro`) și **`original-language`** („Original Language of the resource”) — adică s-ar putea dovedi
  limba ținută de vorbitor din date, nu din ghicit;
- limita scrisă: „Maximum number of requests 500 in 5min” (a noastră, o cerere la 2 s, e de ~3 ori sub ea).
**Ce NU știu (și nu ghicesc):** (1) dacă portalul dă **textul** intervențiilor sau doar fișa lor cu o legătură înapoi la
`doceo` (care dă 403 — atunci calea nu ajută); (2) căile exacte (le-am văzut doar într-un rezumat al paginii, nu cuvânt cu
cuvânt); (3) `robots.txt` al portalului (din cloud nu se citește: legătura e oprită); (4) dacă CC BY 4.0 a portalului acoperă
și textul stenogramei sau doar fișele (altfel rămâne avizul juridic al Parlamentului, ca la A).
Dacă centrul o primește (și cere „da”-ul lui Adrian pentru gazda nouă, ca la R4), pasul următor e tot **o hartă doar cu
numere** pe TUF: `robots.txt`, apoi 10 cereri de fișă pe aceleași zile, care spun doar „are text în română: da / nu”, „limba
originală: XX”, „octeți”. Programul îl scriu după ce Laboratorul aduce în hub căile citite de pe TUF (nu din rezumat).

## 4. Cererile (prin centru; doar citire, pe TUF, câteva cereri, nimic descărcat)
1. **Pentru C:** `https://www.cdep.ro/robots.txt` și pagina de condiții / mențiunea juridică a site-ului (adresa, ce scrie
   despre refolosire, cu suma paginii) → `laborator-tuf/`; biblioteca hotărăște dacă trece.
2. **Pentru A′ (doar dacă centrul o primește):** `https://data.europarl.europa.eu/robots.txt` și descrierea interfeței
   (`/api/v2`): căile pentru `CRE_PLENARY` / „speeches”, dacă dau text, licența, cererea despre numele programului.

## 5. Ordinea mea (scrisă acum, înainte de răspunsuri)
A′ (dacă vine „da” pentru gazdă și dacă dă text în original) → altfel C din `cdep.ro` → altfel „doar se scrie”.
Pragul rămâne cel din §6: **≥ 200 de documente și ≥ 500.000 de octeți** după scoateri, data > 2024-04-07; nimic din regula
§3 nu se schimbă. Dacă A′ și C ar intra amândouă, A′ e principala și C rezerva (nu se amestecă, ca să nu schimb verdictul
după ce văd mărimile).

## 6. După citirile de pe TUF (30 dec, 00:30)
Portalul PE: 503, închis până pe 4 ian; `cdep.ro`: fără condiții scrise → C nu intră. Programul hărții A′ (doar numere) și
regula de judecată, scrise înainte de orice număr: **`REGULA_A2.md`** (programul: `aducere/harta_a2.py`).
