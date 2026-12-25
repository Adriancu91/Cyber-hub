# Setul „conversație în română” — v0 (propunere; tura a șaptesprezecea, 25 dec 2026)

Scris de sesiunea `biblioteca`, după nota centrului din 25 dec 09:47: întâietatea e **primul set de conversație în
română**. **Un set e o propunere:** intră în antrenarea lui Kronos doar cu hotărârea lui Adrian, după filtrul lui Kronos
față de examene. Nimic de aici nu e „aprobat”. Fără text din surse în hub: doar numere și reguli.

## 1. Din ce e făcut (v0 = doar ce e deja pe TUF și citit de cititori)
| parte | sursa | cum intră (regula scrisă) | starea |
|---|---|---|---|
| **A. discuții** | Oracolul + Cafeneaua Wikipediei RO (catalog 2.1; CC BY-SA 4.0 + GFDL), 9.230 de fire, citite toate | verdictul cititorilor **PĂSTREZ**, textul la octet același cu cel citit, nescos de lista examenelor | pe TUF, citit |
| **B. discuții despre Wikipedia** | aceleași fire, cu **SEMN · `INTERN`** | trec sita `sita_intern` (Î23) **și** intră cu **cel mult 10 % din set** (Adrian, 24 dec 20:59) | pe TUF, sita nerulată încă |
| C. după anonimizare | firele cu **SEMN · `NUME`** | **nu intră în v0**: întâi `anonimizeaza` (`e25-pachete`), apoi recitite; intră în v1 doar cu PĂSTREZ la recitire | de făcut pe TUF |
| — | firele cu SEMN · `DELICAT` | **nu intră** până nu hotărăște centrul (punctul 3 din `CLAUDE.md`) | deoparte |
| — | firele SCOT, necitite sau pe lista examenelor EC-1 | nu intră niciodată | afară |

**Lista examenelor:** se aplică `SUPRAPUNERE_EC1` a lui `examene` (`examene/conversatie-2/`) — orice fir cu o bucată de
6 cuvinte, o bucată de 50 de litere sau un titlu ținut deoparte din EC-1 iese, **înainte** de orice numărătoare a setului.
Lista de id-uri o face Laboratorul pe TUF cu programul lui `examene`; aici vine doar câte au ieșit.

**Îndreptările mărunte ale cititorilor** (jurnalul, `CITITOR.md`) se aplică prin program, cuvânt cu cuvânt, doar unde
cuvântul din text e exact cel scris în jurnal la „cum era”; peste 1 % din cuvintele unui text → textul iese (regula
lui Adrian, 24 dec 15:46). Numărătoarea în manifest.

**Ce NU intră în v0, și de ce:** discuțiile articolelor (aducerea abia în 1–6 ianuarie 2027, Î2) → v1; teatrul vechi din
Wikisource (28 de piese, dialog de scenă de peste un secol) → doar dacă vrea Adrian; Wikivoyage RO (sfaturi, nu
conversație) și Tatoeba (propoziții, deja în datele lui Kronos) → setul „baza”, nu aici.

## 2. Predicția (scrisă înainte de orice rulare, 25 dec ~10:40, înaintea programului)
Numerele de pornire (MĂSURAT de cititori, `laborator-tuf/biblioteca/citire.md`, cu recitirea `OAMENI` din 19:29 adunată
de mine): **PĂSTREZ 1.095** fire (838 lungi + 257 din rest), **SEMN · INTERN 4.658** (3.276 + 1.382), **SEMN · NUME
1.161** (1.045 + 116), SEMN · DELICAT 245, SCOT 2.071 — 9.230 în total (SOCOTIT din numărătorile lor; se potrivesc).
Cuvintele pe fir: 459 la firele lungi, 66 la rest (media, SOCOTIT din `citire.md`).
- **Partea A:** 1.000–1.095 de fire după lista examenelor (pierd cel mult 10 %); **~0,35–0,45 milioane de cuvinte**
  (SOCOTIT cu media de mai sus; firele PĂSTREZ pot fi mai lungi sau mai scurte decât media).
- **Partea B:** sita lasă să treacă 35–65 % din cele 4.658 (predicția din `rafturi/discutii.md` §6); din ele intră doar
  cât să fie ≤ 10 % din set → **cel mult ~0,04–0,05 milioane de cuvinte**, adică doar o mică parte din cele trecute.
- **Îndreptări:** sub 0,01 % din cuvinte (cititorii au făcut 80 pe 3,3 milioane de cuvinte, 0,002 %).
- **Texte la octet altele decât cele citite:** 0 (v0 ia textul din feliile citite; abia v1 îl ia din anonimizare).
- **Pe scurt: v0 e mic — sub jumătate de milion de cuvinte.** Partea C (după anonimizare) l-ar putea dubla; discuțiile
  articolelor (ianuarie) l-ar face mult mai mare (nemăsurat: `retete/discutii-articole/`).
**Regula de judecată (scrisă acum, nu se schimbă după cifre):** dacă partea A iese sub 800 de fire sau peste 1.095, ori
partea B peste 10 % din cuvintele setului, ori un singur text intră fără verdict → programul e greșit și nu se predă
nimic; dacă îndreptările trec de 0,1 % → întreb centrul.

## 3. Cum se adună: `unelte/aduna_set` (rețeta `retete/conversatie-ro/RETETA.md`)
Program de-al nostru, peste fișiere deja pe TUF: **nicio descărcare**. Pe larg în rețetă; pe scurt: feliile citite +
verdictele + jurnalul + ieșirea sitei + lista examenelor → `set.jsonl` (doar textele intrate, cu partea lor), `afara.tsv`
(id și motiv, fără text) și `numaratori.json` (doar numere — singurul fișier care vine în hub).

**Proba uneltei (25 dec, ~10:41–10:43, MĂSURAT):** 8 teste pe rânduri inventate au trecut din prima rulare; proba de la
capăt la capăt (15 rânduri inventate: fiecare regulă o dată, o felie de control, o recitire, un rând stricat) a picat
întâi pe un singur rând — **greșeala era în datele mele de probă** (am scris în jurnal cuvântul 7 în loc de 6), iar
programul a spus corect `JURNAL_NEPOTRIVIT`; după îndreptarea jurnalului trece. Pe date adevărate nu e rulat (sunt pe TUF).

## 4. Ce lipsește (golurile setului, spuse limpede)
- **Mărimea:** v0 e de zeci de ori mai mic decât Wikipedia; o conversație „de zi cu zi” (sfaturi, viață, întrebări
  simple) în română, scrisă de oameni și liberă, **n-am găsit în afara proiectelor Wikimedia** (`rafturi/discutii.md` §5).
- **Felul:** firele sunt mai ales întrebări de cultură generală (Oracol) și vorbă despre Wikipedia (Cafenea).
- **Măsura în simboluri:** programul măsoară în cuvinte; simbolurile le numără Laboratorul pe cele două fișiere ieșite
  (A și B separat), ca să se vadă dacă B rămâne ≤ 10 % și în simboluri (regula lui Adrian e în simboluri).

## 5. Starea (25 dec 2026 seara)
- **v0 (M-63):** A 863 texte / 143.603 cuvinte, B 67 / 15.913 (9,976 % din cuvinte, 9,513 % din simboluri). **Proba de 30
  NU trece** (23 / 30; GAURA 5, DELICAT 1, NUME 1). Pricina golurilor: desfacerea veche a lui `discutii` (nu sita, nu
  sursa) — `rafturi/discutii.md` §9. **v0.1** = v0 fără firele cu găuri (`aduna_set` 0.3.0, `--gauri`), după opțiunea
  `discutii --desfacere plin` a lui `e25-pachete`; rețeta §„v0.1”. Socotit din probă: A pierde 15–30 % din texte.
