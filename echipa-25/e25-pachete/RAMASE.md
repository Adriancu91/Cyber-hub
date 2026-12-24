# RAMASE — ce verdicte rămân, Natura 2000 după `--plin`, pricinile golurilor rămase (runda 18; e25-pachete, 25 dec 2026)

Nota centrului din 25 dec 00:56. Totul e SIMULARE pe procesor, pe aceeași arhivă publică ca în runda 17
(`rowiki-20261201-pages-articles-multistream.xml.bz2`, 859.470.269 o., SHA-256 `5294ee26…a095d`, CC BY-SA 4.0 + GFDL), adusă din
nou în sesiune. În hub: doar numere și nume de șabloane. Predicțiile: `PREDICTIE.md`, „Runda 18”, scrise înainte de rulări.
`tipare.txt` al Laboratorului nu e în hub (e pe TUF): numărătorul îl primește ca fișier; aici l-am rulat cu tiparele scrise de
mine din ce a descris Laboratorul în poștă (§4).
Verificare: `cargo test --release --offline --test ramase --test plin` (4 + 13 trec); `masura_sabloane` rulat din nou dă
exact același JSON ca în runda 17 (aceleași numere, la octet).

## 1. `verdicte_ramase` — ce nu mai trebuie recitit
```sh
verdicte_ramase --nou articole_plin_20261201.jsonl --vechi felie_0001.jsonl [--vechi …] [--verdicte verdicte_0001.txt …] \
                [--camp text] [--lista ramase.tsv] > sumar.json
```
- Leagă textele după `id`. Nu ține textele în memorie: doar două amprente SHA-256 pe text (a octeților și a formei curățate ca
  la `wiki_nou`: `strip` + `normalizeaza`). Desfacerea nouă e citită o dată, rând cu rând.
- Soarta fiecărui text citit: `ACELASI` (la octet același: verdictul rămâne), `ACELASI-CURAT` (același după curățarea lui
  `wiki_nou` — contează doar dacă felia a fost făcută din textul curățat; altfel tratați-l ca schimbat), `SCHIMBAT` (intră la
  citit), `LIPSA` (id-ul nu e în fișierul nou: de văzut de om).
- `--verdicte` (fișierele cititorilor, `id · cuvinte · VERDICT · cod · îndreptări`, despărțite cu `·`, tab sau `|`): sumarul
  spune și câte PĂSTREZ / SCOT / SEMN (și separat `SEMN · GAURA`) rămân și câte se schimbă. `--lista`: un rând pe text vechi, în
  ordinea feliilor (`id`, soarta, câte `[…]` are textul nou, verdictul, codul). Pe ecran doar numere.
- **MĂSURAT pe toată arhiva** (vechi = `desface`, forma de azi; nou = `desface --plin`; 2 min 10 s, un fir): din 551.002
  articole, **236.225 la octet aceleași (42,9 %)** + 169 la fel după curățare; **314.608 schimbate**; 0 lipsă.
- **MĂSURAT pe articolele care nu sunt în W2 după id** (109.840, cam „Wikipedia nouă” din care vin feliile `wiki-nou-rest`):
  **doar 9.769 la octet aceleași (8,9 %)**, 29 la fel după curățare, **100.042 schimbate (91,1 %)**; dintre ele 65.776 (59,9 %)
  au încă cel puțin un `[…]` (în fraze sau în celulele tabelelor noi). Deci la Wikipedia nouă aproape tot se recitește, iar
  după regula „`[…]` în frază = SEMN · `GAURA`” multe vor ieși tot `GAURA` (§3: sunt mai ales valori din Wikidata).

## 2. Natura 2000 („suprafață de ,”) după `--plin`
- Alegerea, aceeași ca la Laborator: „sit de importanță comunitară” sau „arie de protecție specială avifaunistică” în primele
  400 de caractere **și** „suprafață de ,” în text. **Pe toată arhiva: 25.925 de cioturi** (Laboratorul: 24.368 + 87 în
  `wiki-nou-rest`, o parte din arhivă).
- Pricina, citită în wikitext: „suprafață de `{{dim|15904.8|[[hectar|ha]]}}`” și „coordonatele `{{coord|45.48|25.22|display=i}}`”
  — șabloane de unități și de coordonate scrise chiar în articol, pe care desfacerea de azi le scotea cu totul.
- **După `--plin` (MĂSURAT): 25.925 din 25.925 ies cu valoarea** („suprafață de 15.904,8 ha”, „5291 ha”: mii despărțite doar
  de la 5 cifre, ca în română); coordonatele ies „45,484011°, 25,224625°”. Toate 25.925 sunt `SCHIMBAT` (niciun verdict vechi
  nu rămâne). Pe tiparele din §4: „suprafață de ,” 25.925 → **0**, „coordonatele .” 25.914 → **0**, „de ,” 25.925 → **0**.
- Ce mai rămâne în ele: **92 de texte**. 88 au „Situl X () a fost declarat…”: codul sitului e scris ca legătură
  `[[Cod:SCI:ROSCI0120|ROSCI0120]]`, iar desfacerea (pasul legăturilor, comun cu forma W2) ia „cod:” drept prefix de limbă și
  aruncă legătura — se poate repara, dar ar schimba și forma W2, deci n-am atins-o (doar notat). 4 au `[…]` (6 locuri): țara
  dintr-un șablon de steag și coordonatele scrise altfel.
- Lista Natura 2000 a Laboratorului se poate întoarce la citit după ce `wiki_nou --plin` / `desface --plin` rulează pe TUF.

## 3. Restul golurilor din fraze — primele 10 pricini (MĂSURAT, `pricini_goluri`, 3 min 20 s)
`pricini_goluri` numără fiecare `[…]` după șablonul care l-a lăsat (în frază / în celulă de tabel) și citește din aceeași
arhivă pagina „Format:” a șablonului (cu redirecționările urmate), ca să spună ce fel e. Numără 397.995 de goluri în fraze
(cele 362.705 din runda 17 + 35.290 de pe rânduri rămase doar cu `[…]`, pe care desfacerea le scoate apoi) și 504.363 în tabele.
| # | șablonul | goluri în fraze | articole | ce e (pagina „Format:”) | se poate fără să ghicim? |
|---|---|---|---|---|---|
| 1 | Date înlănțuite de la Wikidata | 90.447 (22,7 %) | 33.239 | `#invoke:Wikidata` | **nu** — valoarea e în Wikidata, nu în arhivă |
| 2 | Date biografice | 69.328 (17,4 %) | 69.320 | `#invoke:Biodata` | **nu** — datele nașterii / morții, *probabil* tot din Wikidata |
| 3 | Este | 31.583 (7,9 %) | 31.577 | `#invoke:IsOrWas` | **nu** — „este / a fost” după data morții, *probabil* din Wikidata |
| 4 | Listă de la Wikidata | 25.946 (6,5 %) | 20.516 | `#property` + `#invoke:Wikidata` | **nu** |
| 5 | Cod aeroport | 7.345 (1,8 %) | 7.345 | `#property:P238` (cu parametri locali) | **parțial**: doar unde codul e scris în articol |
| 6 | Ill-wd | 6.910 (1,7 %) | 1.452 | `#invoke:Ill-wd` | **nu** — fără text dat, se arată eticheta din Wikidata |
| 7 | Introducere așezare | 6.814 (1,7 %) | 6.800 | `#invoke:StandardWikidataIntro` | **nu** |
| 8 | `#if:` scris în articol | 5.752 (1,4 %) | 5.708 | funcție a analizorului | **da**, când condiția nu cheamă alt șablon necunoscut |
| 9 | `#invoke:` scris în articol | 5.652 (1,4 %) | 5.642 | program Lua | doar rescriind modulul chemat |
| 10 | Ill-WD | 5.396 (1,4 %) | 2.177 | `#invoke:Ill-wd` | **nu** (ca 6) |
- Primele 10 = **255.173 (64,1 %)** din golurile din fraze; **cele mai multe (#1–4, 6, 7, 10: 236.424, 59,4 %) sunt valori luate la afișare din
  Wikidata**: fără arhiva Wikidata (~100 GB) nu se pot pune, iar a le ghici (ex. „este” în loc de „a fost”) ar pune greșeli în
  text. Așa că `[…]` e alegerea cinstită pentru ele. Dintre cele 10, sigur se poate doar **#8** (și `Plural`, al 12-lea, 4.918:
  regula pluralului e scrisă în modulul lui, în arhivă).
- **Pe fel, tot ce rămâne** (fraze / tabele): `modul` 151.526 / 57.571 · `wikidata` 135.016 / 436 · **`simplu` 54.312 / 258.211** ·
  **`functii` 40.150 / 171.387** · funcție în articol 14.780 / 14.867 · fără pagină 2.211 / 1.891.
- **Ce se mai poate recupera fără să ghicim (SOCOTIT, margine de sus):** șabloanele `simplu` (text cu `{{{1}}}`, fără funcții —
  „Fb”, „N/a”, „Nu”, „Nom”, „Won”, codurile de țară „FRA” / „ITA” …) și cele cu `#if` / `#switch` / `#ifeq` (ex. `FlagIOC`,
  43.232 de celule) se desfac exact cum le desface MediaWiki, din paginile lor din arhivă: **până la ~94.000 de goluri din fraze
  (24 %) și ~429.000 din tabele (85 %)**. E un „desfăcător de șabloane” mic (parametri + `#if` / `#ifeq` / `#switch` + paginile
  „country data …”), de scris de noi; n-am apucat în runda asta — e cea mai mare bucată rămasă și o propun ca runda următoare.
- **Goluri nemarcate** (nu le prinde `[…]`): formulele `<math>` din mijlocul frazei — 48.890 în 3.575 de articole (din 66.410
  formule), scoase și azi, și cu `--plin`, fără semn (pasul 3, comun cu forma W2). 7.025 dintre ele sunt o singură literă sau cifră
  (se pot pune sigur); restul ar trebui marcate `[…]`. Asta explică „formulele pierdute” văzute de Laborator la felia 752.

## 4. „Câte texte mai au goluri” (MĂSURAT, `goluri_tipare`, 40 s pe 2 fișiere)
```sh
goluri_tipare [--tipare tipare.txt] [--ids lista.tsv] [--doar <subșir>] [--doar-inceput N] [--scrie f.jsonl] a.jsonl b.jsonl > n.json
```
Tiparele implicite (urmele unei valori scoase, după ce a descris Laboratorul): „suprafață de ,” / „.”, „coordonatele .” / „,”,
„( %)”, „()”, „( )”, „(, ”, „(; ”, „este o  ”, „este un  ”, „de  locuitori”, „de ,”, „din  ”; cele largi (`@spatiu-dublu`,
`@spatiu-virgula`) doar la cerere, fiindcă prind și greșelile de tastare ale autorilor. Laboratorul pune în fișier tiparele lui.
| pe toată arhiva (551.002) | `desface` (azi) | `desface --plin` |
|---|---|---|
| texte cu cel puțin un tipar (gol nemarcat) | **118.135 (21,4 %)** | **3.178 (0,6 %)** (−97,3 %) |
| texte cu `[…]` (gol marcat) | 292 (`[…]` scris de autori) | 156.282 (28,4 %), 880.039 de semne |
| texte cu oricare dintre ele | 118.316 | 158.385 (28,7 %) |
Cele mai multe rămase: „din  ” 1.826 texte, „()” 642, „de ,” 375 (pricina din §2 și formulele din §3). Pe cioturile Natura 2000:
25.925 → 88 (doar „()”), plus 4 cu `[…]`.
**Ce înseamnă:** după `--plin` aproape nimic nu mai lipsește *în tăcere*; ce lipsește e marcat. Dar 28 % din articole au cel
puțin un `[…]`, cele mai multe din Wikidata (§3) — dacă regula rămâne „`[…]` în frază = SEMN · GAURA”, ele rămân semnate. O
regulă mai blândă (ex. GAURA doar peste 1 `[…]` la 1.000 de litere) e hotărârea centrului / a bibliotecii, nu a mea.
