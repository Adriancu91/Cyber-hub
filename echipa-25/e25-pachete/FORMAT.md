# FORMAT.md — pachetul de antrenare Kronos pentru OS, scris din cod (e25-pachete, 23 dec 2026)

Scris din **citirea codului** `unelte/pachet_os.py` și `unelte/laborator_date.py` (depozitul public `Adriancu91/cyberspace`,
clona din 23 dec 2026) și din **rularea** lui pe procesor (PyTorch 2.14.1+cpu, ca în `requirements.txt`). Ce scrie
„măsurat” vine din rulări (`proba/`, `pachet_kronos/tests/`); ce scrie „din cod” e citit de două ori. Întrebările: §7.
Felul în care OS-ul citește pachetul (`kernel/src/shell/antrenare_*.rs` în `Adriancu91/cyber-universe`) l-am citit doar
cât să știu ce fișiere cere; legarea e a OS-ului (§8).

## 1. Dosarul pachetului

Făcut de `python -X utf8 unelte/pachet_os.py --din-rulare <rulare> --rulari-referinta <rulări…> --iesire <dosar>`
(opțiuni: `--samanta`, `--pasi`, `--init-procesor` | `--fara-start`, `--fara-sume-date`). Unealta refuză un dosar care
există deja.

| fișier | ce e | cine îl poate face fără Python |
|---|---|---|
| `ferestre.bin` | începutul și grupa fiecărei ferestre (§2–§4) | **crate-ul** (identic la octet, §9) |
| `FORMAT.md` | text fix din unealtă (`pachet_os.FORMAT_MD`) | **crate-ul** (identic la octet) |
| `reteta.json` | setările rulării + sumele (§5, §12) | **crate-ul** (identic la octet, din `rezultat.json` al rulării, §12) |
| `start_f32.kgr` | greutățile de la pasul 0, KGR1 F32 (`integrare/kronos/format_greutati.md`), lipsește cu `--fara-start` | nu (se trag pe placă, §7, Î5) |
| `SHA256SUMS` | suma fiecărui fișier de mai sus | **crate-ul** (din fișierele date) |

Ordinea scrierii (din cod): `ferestre.bin`, `FORMAT.md`, `start_f32.kgr`, apoi `reteta.json` (care conține sumele
celorlalte), apoi `SHA256SUMS` (care le conține pe toate, și pe `reteta.json`).

**Sfârșitul rândurilor (măsurat):** fișierele text (`FORMAT.md`, `reteta.json`, `SHA256SUMS`) se scriu cu
`Path.write_text`, care pe Windows face din `\n` un `\r\n`. Pachetele reale sunt făcute pe Windows: `FORMAT.md` din ele are
1.262 de octeți și suma `4df1d0d9…` (hub `integrare/kronos/PACHET_OS.md`); aceeași unealtă pe Linux scrie 1.238 de octeți,
suma `911b897a…`. Crate-ul le face pe amândouă (`Randuri::Windows` / `Randuri::Linux`); testul
`format_md_ca_in_pachetele_reale_din_windows` verifică suma reală. `ferestre.bin` e binar: nu depinde de sistem.

## 2. `ferestre.bin` (KFE1, versiunea 1), câmp cu câmp

Totul little-endian. N = pași × adunare × lot. G = numărul de grupe.

| loc (octeți) | câmp | tip | valoarea la pachetele de azi |
|---|---|---|---|
| 0 | `KFE1` | 4 octeți ASCII | — |
| 4 | versiunea | u32 | 1 |
| 8 | pași | u64 | ex. 16.296 (S160) |
| 16 | adunare (loturi pe pas) | u32 | 2 |
| 20 | lot (ferestre pe lot) | u32 | 12 |
| 24 | context | u32 | 512 |
| 28 | K (`setari_model.k_bucata`: `--k` la rețeta 1, 1 la rețeta 0) | u32 | 4 sau 1 |
| 32 | G | u32 | 7 |
| 36 | G nume, fiecare: lungimea u32 + octeții UTF-8 (fără 0 la sfârșit) | — | `en wiki web carti ro_alt cod numere`: 7 × 4 + 29 = 57 de octeți, deci P = 93 |
| P | N începuturi, în simboluri, în șirul de date | i64 × N | — |
| P + 8N | N grupe: indicele în lista de nume; **255** = fără amestec (tragere uniformă) | u8 × N | — |
| P + 9N | sfârșitul fișierului (mărimea trebuie să fie exact asta) | — | S160: 93 + 9 × 391.104 = 3.520.029 (= `PACHET_OS.md`) |

Fereastra i = (pas × adunare + lot_din_pas) × lot + j. Lungimea ei: context + K cât bucla e pe bucăți (după ceas),
context + 1 după; începuturile nu depind de fază. Lista de nume e **mereu** cele 7 grupe W2, și la tragerea uniformă.

Citirea în unealtă (`citeste_ferestre`) refuză: alt început decât `KFE1`, altă versiune decât 1, mărime ≠ P + 9N.

## 3. Tragerea ferestrelor (din cod: `pachet_os.tragator` + `trage_ferestre`)

Un singur generator, `torch.Generator("cpu").manual_seed(samanta)`, folosit pe rând de `pasi × adunare` trageri a câte
`lot` ferestre (ordinea ferestrelor din fișier = ordinea tragerilor). `lungime` = context + K (cea mai lungă fereastră).

**Fără `--amestec` (uniform):** fiecare început = `torch.randint(simboluri_total − context − K)`; grupa 255.
`simboluri_total` = `harta.simboluri_total`.

**Cu `--amestec` (pe grupe, `TragereGrupe.trage`):** pentru fiecare grupă g (ordinea GRUPE), din sursele ei `[a, b)` din
hartă (`harta.grupe[g].intervale`, în ordinea din hartă): locuri pe sursă = max(0, b − a − lungime + 1); `cumul` = sumele
cumulate; `valide[g]` = totalul. La fiecare lot:
1. `grupe = torch.multinomial(ponderi, lot, replacement=True)` (ponderi float64, ordinea GRUPE);
2. `u = torch.rand(lot, dtype=float64)`;
3. pentru fiecare fereastră, în ordine: `loc = min(int(u × valide[g]), valide[g] − 1)` (înmulțire în float64, tăiere spre 0);
   `sursa` = câte valori din `cumul[g]` sunt ≤ loc; început = `a[sursa] + loc − cumul[sursa − 1]` (0 dacă sursa = 0).

Ponderile (`citeste_amestec`): „natural” = `harta.grupe[g].parte_reala` așa cum sunt (neîmpărțite); altfel textul
`g=v,g=v,…` (spațiile tăiate, bucăți goale sărite, grupă lipsă = 0, v ≥ 0 și finit), suma Python a celor 7 (Python 3.12+
adună **compensat**, Neumaier) trebuie să fie 1 ± 1e-6, apoi fiecare se împarte la sumă. O grupă cu pondere > 0 și 0 locuri
e refuzată.

Unealta mai refuză: `--amestec-2` (tragere schimbată după ceas), `--ferestre-trepte` (L3), o fereastră care iese din șir.

## 4. Generatorul, exact (măsurat pe PyTorch 2.14.1+cpu, `pachet_kronos/tests/generator.rs`)

1. **MT19937** standard (Matsumoto & Nishimura 1998; `std::mt19937`), pornit cu **cei 32 de biți de jos** ai seminței
   (`manual_seed(2^40 + 7)` = `manual_seed(7)`).
2. **64 de biți** = prima tragere de 32 de biți sus, a doua jos.
3. **`randint(n)`**: sub 2^28 o tragere de 32 de biți `% n`; **de la 2^28 în sus** una de 64 de biți `% n`. Pragul e
   măsurat exact (2^28 − 1 → 32 de biți, 2^28 → 64). La datele W2 (peste 2^28 simboluri) se ia mereu 64.
4. **`rand(float64)`**: (64 de biți & (2^53 − 1)) × 2^−53.
5. **`multinomial(p, n ≥ 2, replacement=True)`**: suma cumulată a lui p (float64, în ordine), împărțită la total, ultima
   valoare pusă 1 (din citirea felului în care lucrează PyTorch; în cazurile măsurate nu schimbă nimic, deci testele nu o pot deosebi); pentru fiecare tragere un `rand(float64)` u și prima poziție j cu `cumul[j] ≥ u` (căutare binară).
   Consumă exact n numere de 64 de biți. **Cu n = 1 PyTorch ia alt drum** (măsurat: 108 din 200 de semințe dau altă
   grupă decât prima tragere cu n = 2), deci lot 1 cu amestec e refuzat de crate.

## 5. `reteta.json` (din cod; crate-ul îl scrie din pasul 8, §12)

`json.dumps(…, ensure_ascii=False, indent=1)`. Cheile, în ordine: `ce_este`, `din_rulare`, `samanta`, `argumente` (toate
argumentele `laborator_date` ale rulării, din `rezultat.json`, cu sămânța schimbată), `comanda_windows`, `setari_model`
(`laborator_trepte.setari_model` + `cale_tokenizer` = `date/ws/bpe_16384.json` + `dispozitiv` al rulării), `optimizator`,
`precizie`, `faze` (`buget_secunde`, `bucati_secunde`, `k_bucata`, lungimile ferestrelor), `amestec` (textul + ponderile),
`la_sfarsit`, `ferestre` (`pasi`, `ferestre`, `pe_grupe`, `rezerva_fata_de_cea_mai_lunga`), `referinta` (rulările din
Windows: pașii, pe faze, `pasi_ceruti` = ⌈1,3 × cea mai lungă⌉), `start`, `date` (lipsește cu `--fara-sume-date`: SHA-256
pentru bucățile W2, harta, tokenizerul), `sha256` (fișierele dosarului în afară de `reteta.json`, în ordinea numelor).
Pașii pachetului = `--pasi` sau ⌈1,3 × pașii celei mai lungi rulări de referință⌉. OS-ul ia din el `comanda_windows`
(`antrenare_reteta::comanda_windows`).

`SHA256SUMS`: câte un rând `<64 hex mici>  <nume>\n` (două spații), fișierele în ordinea numelor (`sorted` din Python).

## 6. Ce refuză crate-ul `pachet_kronos`

Tot ce refuză unealta la ferestre (grupă cu pondere fără locuri, sumă ≠ 1, grupă necunoscută, fereastră în afara șirului,
pași/adunare/lot 0), plus: **lot 1 cu amestec** (§4.5), alt număr de grupe decât 7 la scriere, fișiere KFE1 stricate la
citire (început, versiune, mărime, nume ne-UTF-8), sume greșite sau lipsă în `SHA256SUMS`.

## 7. Întrebări (ce nu e clar din cod)

- **Î1 — (închisă)** mărimea S160 din `PACHET_OS.md` (3.520.029 o) se potrivește cu §2 (P = 93).
- **Î2 — versiunea PyTorch.** Regulile §4 sunt măsurate pe 2.14.1. Pachetele reale au fost făcute cu ce era pe workstation
  (`reteta.json` → `referinta.rulari[].versiuni`). Dacă versiunea diferă și o regulă s-a schimbat (mai ales pragul 2^28),
  crate-ul dă alte ferestre. Proba hotărâtoare e Î3.
- **Î3 — proba pe un pachet real.** Harta `lucru/laborator/harta_surse_w2.json` și `rezultat.json` ale rulărilor nu sunt în
  depozitele publice. Cu ele, crate-ul trebuie să dea `ferestre.bin` cu suma `324c1e68…` (S160, 1163) — de făcut de
  Kronos / OS acolo unde stau fișierele.
- **Î4 — `reteta.json` fără Windows (deschisă, la Kronos).** Crate-ul scrie acum rețeta exact ca `pachet_os.py` (§12),
  dar tot pornind de la `rezultat.json` al unei rulări din Windows (`--din-rulare`). O rulare pregătită direct în OS n-are
  `rezultat.json`: ce pune atunci în `argumente`, `referinta` (pașii de referință) și `versiuni` rămâne de hotărât.
- **Î5 — `start_f32.kgr`.** Încorporările se trag cu generatorul plăcii (CUDA): nu se poate repeta pe procesor. Rămâne
  pe Windows sau se copiază din pachetul vechi (cum face `pachet_os_amestec.py`).
- **Î6 — rândurile `\r\n`.** Pachetele noi făcute în OS: `\r\n` (aceleași sume ca până acum) sau `\n`? Crate-ul face
  implicit cum ceri; cititorul crate-ului primește ambele.
- **Î7 — (închisă) `pachet_os_amestec.py` (S219).** Generatorul lui Python se reface exact (§13): Kronos nu trebuie să
  schimbe nimic ca pachetele S219 să se poată face fără Python. Rămâne doar startul copiat (`--start`, vezi Î5 și §13).
- **Î8 — câmpurile de ceas și de mașină.** `index.json` (§11) și șirul unic (§13) au `scris_la`, `secunde`,
  `ram_varf_mb`, `sursa.octeti` (mărimea fișierului `.pt`) și `legare`: nu vin din date, deci nimeni nu le poate reface.
  Proba „identic” le ia din ieșirea Python. Pentru pachetele făcute în OS: le scrie OS-ul cu ceasul lui (propunere), sau
  Kronos le scoate din formatul care se compară?

## 8. Ce citește OS-ul (doar ca să știm granița)

`antrenare copiaza-pachet` / `--ferestre-pachet` / `--start-pachet` cer în dosar `SHA256SUMS`, `reteta.json`,
`ferestre.bin` (+ `start_f32.kgr`), verifică sumele, ia comanda din `reteta.json` și potrivește antetul KFE1 cu ea
(`check_windows`). Crate-ul se poate lega acolo (e `no_std + alloc`), ca OS-ul să-și facă singur `ferestre.bin`.

## 9. Proba de aur (rezultat)

7 cazuri (uniform și cu amestec; date mici sub 2^28 și mari peste 2^32; rețetele 0 și 1; lot 3 și 12; până la 93.600 de
ferestre): `ferestre.bin`, `FORMAT.md` și `SHA256SUMS` scrise de crate sunt **identice la octet** cu cele ale unealtei.
Detalii și cifre: `stare/e25-pachete.md`, `pachet_kronos/tests/aur/pachete/REZUMAT.json`.

## 10. Tokenizarea textului (pasul 4)

Tokenizerul și vocabularul **sunt publice**: lipirile liniei W2 (`date/ws/bpe_16384.json`: 16.127 de lipiri + `<|endoftext|>`
= 16.384 de simboluri) stau în cheia `tokenizer.bpe` a fișierului din hub `integrare/kronos/vectori/mic_f32.kgr`, iar
regula e descrisă complet în `integrare/kronos/format_greutati.md` → „Tokenizerul”. Crate-ul are `tokenizer::Tokenizer`
(scris după acea descriere): speciale → tăierea în bucăți (cele 6 variante) → grupele de 1–3 cifre ASCII direct → lipirile
BPE; decodarea cu U+FFFD. Clasele de caractere (`isalnum`, `isdecimal`, `isspace`) vin din tabele scoase din **Python 3.12
(Unicode 15.0)**, versiunea lui Kronos; Python 3.13 (Unicode 15.1) ar da altfel pe cele 622 de semne CJK „Extensia I”
(U+2EBF0–U+2EE5D).

Măsurat: pe 1.539 de texte (cele de control, bucăți din textele proiectului, 1.500 de șiruri grele la întâmplare)
simbolurile crate-ului = cele ale `module/tokenizer_bpe.py`; clasa fiecărui caracter Unicode = cea din Python 3.12 (SHA-256
peste toate); cele 3 texte din `vectori.json` dau aceleași simboluri.

**Ce lipsește ca OS-ul să facă singur datele W2 din text** (nu e în sarcina asta): (a) scrierea șirului de simboluri pe
bucăți (`bucata_NNNNN.bin` + `index.json`, `unelte/date_bucati.py scrie`) — formatul se poate scrie din cod, ca §2;
(b) harta grupelor (`harta_surse_w2.json`: intervalele și `parte_reala`) — o face `unelte/harta_surse_w2.py` din surse;
(c) sursele W2 și curățarea lor (descărcare, filtrare, amestec), care nu sunt în depozitele publice ca text.
Regulile `cod` (versiunea 3, `BUCATI_COD`) și `gpt2` (versiunea 1) nu sunt făcute: crate-ul le refuză.

## 11. Șirul de simboluri pe bucăți (pasul 6; `unelte/date_bucati.py scrie`, din cod)

`date_bucati.py scrie --sursa lucru/cache/simboluri_<cheie>.pt --iesire <dosar> [--marime 50000000] [--tokenizer …]
[--minim-liber-gb 20]`. Sursa e un tensor 1D `int16` sau `int32` (`torch.save`). În dosar:
- `bucata_NNNNN.bin` (5 cifre, de la 0): câte `marime` simboluri, ultima cu restul; doar octeții little-endian ai
  tipului, fără antet. Bucata i începe la simbolul i × `marime`.
- `index.json`: `json.dumps(…, indent=1, ensure_ascii=False)`, fără rând nou la sfârșit (`\r\n` pe Windows), cheile în
  ordinea: `versiune` (1), `tip` (`int16` / `int32`), `ordine_octeti` (`little`), `marime_bucata`, `simboluri_total` (cele
  scrise), `simboluri_sursa`, `partial`, `sha256_tot` (SHA-256 pe toate bucățile la rând), `sursa` {`fisier` = calea
  `.pt` cum a fost dată, cu `/`; `octeti` = mărimea ei}, `tokenizer` ({`fisier`, `sha256`} sau `null`), `bucati` (listă de
  {`fisier`, `inceput`, `simboluri`, `sha256`}), `scris_la` (`%Y-%m-%dT%H:%M:%S`, ora locală), `secunde` (rotunjit la
  2 zecimale), `ram_varf_mb` (Windows: întreg; altfel `null`), și doar dacă e parțial `nota_partial`
  („scrise k/n bucăți: restul ar fi lăsat discul sub X GB liberi”).
- **Parțial:** dacă discul ar coborî sub `--minim-liber-gb`, se scriu doar primele bucăți care încap. Crate-ul primește
  „câte încap” (`Metadate::doar_primele`), nu se uită la disc.
- **Ce nu vine din date (Î8):** `sursa.fisier`, `sursa.octeti`, `scris_la`, `secunde`, `ram_varf_mb`. Crate-ul le
  primește în `bucati::Metadate`; cu ele, `index.json` e identic la octet.
- Citirea (`CititorBucati`): refuză altă versiune decât 1; tipul din index. `verifica`: SHA-ul fiecărei bucăți și al
  șirului întreg. Crate-ul: `bucati::citeste_index`, `bucati::verifica` (plus mărimea și începutul fiecărei bucăți).

## 12. `reteta.json` scrisă de crate (pasul 8; `pachet_os.main`, din cod și măsurat)

`reteta::pachet_os` face tot dosarul (`FORMAT.md`, `ferestre.bin`, `reteta.json`, `SHA256SUMS`) ca unealta cu
`--fara-start`. Ce contează la octet (fiecare verificat pe probă):
- **`argumente`:** în ordinea parserului `laborator_date.parser()` (27 de chei, de la `reteta` la `qk_norm`); din
  `rezultat.json` se iau doar cheile parserului (cele în plus cad), cu valorile **așa cum sunt** (un `1` rămâne `1`, nu
  `1.0`); lipsă una → refuz. Refuzuri ca unealta: rețeta 1 cu k < 2 sau `minute_bucati` ≤ 0, `amestec_2`, `ferestre_trepte`.
- **`comanda_windows`:** `python -X utf8 unelte/laborator_date.py --reteta <r>` + fiecare argument diferit de implicit
  (egalitatea Python: `60 == 60.0`, `True == 1`), plus mereu `--iesire`; adevărat → doar `--opțiune`; `None` → nimic;
  altfel `--opțiune str(v)` (`1e-05`, `38.0`). **Asta citește OS-ul azi** (`antrenare_reteta::comanda_windows`, refuză `\`).
- **`setari_model`:** `laborator_trepte.setari_model` (`incalzire_secunde` = minute × 60.0 etc.; `k_bucata` = `k` la
  rețeta 1, altfel 1; `minute_bucati` = al rulării la rețeta 1, altfel 0.0), cu `cale_tokenizer` = `date/ws/bpe_16384.json`.
- **Numerele reale** ca `repr` din Python (cel mai scurt, iar dintre cele mai scurte cel mai apropiat; `1e-08`, `1e+16`);
  `rezerva_fata_de_cea_mai_lunga` = pași ÷ pașii celei mai lungi; `pasi_ceruti` = ⌈1,3 × cea mai lungă⌉ (în virgulă mobilă).
- **`referinta.rulari[].dosar`** = `Path(d).as_posix()` (`/` de la sfârșit tăiat); `versiuni` = `null` dacă lipsește.
- **`date`** (fără `--fara-sume-date`): sumele tuturor fișierelor din `lucru/bucati/w2_amestec_be12` (și `index.json`),
  în ordinea numelor, plus harta și tokenizerul, cu căile fixe din unealtă (nu cele ale rulării).
- **Ce nu face:** `start_f32.kgr` (placa, Î5); cu start, `reteta.start` ar avea `parametri` și `init_pe`.
- Pe Windows, `sorted` pe căi nu ține cont de litere mari / mici; numele de azi sunt toate mici, deci nu contează.

## 13. Pachetul S219 pe șirul unic (pasul 7; `unelte/pachet_os_amestec.py`, din cod și măsurat)

**`sir`:** bucățile surselor, în ordine; numele primei surse rămân, un nume deja folosit devine `bucata_<nr>` cu nr =
1 + cel mai mare număr de până atunci. `index.json` nou: ca §11, dar `sursa` = {`fel`: „șir unic (S219)”, `surse`
(granițele: `sursa`, `inceput`, `simboluri`, `sha256_tot`), `legare`: `hard link` / `copiere`}, fiecare bucată are și `din`,
fără `ram_varf_mb`, `tokenizer` = al primei surse (toate trebuie să aibă același tip și tokenizer). Crate: `s219::leaga_sir`.

**`pachet`:** din pachetul vechi (`ferestre.bin`, `reteta.json`): N ferestre, m = `round(N × procent / 100)` (rotunjire la
par); `rng = random.Random(samanta)`; indicii = `sorted(rng.sample(range(N), m))`; apoi m × `rng.randint(lo, hi)`, cu
lo = începutul ultimei surse, hi = lo + simbolurile ei − (context + K). Ferestrele alese primesc începuturile noi, în ordinea
indicilor, și grupa 7 = `conversatie` (a 8-a). `FORMAT.md` = textul fix al unealtei S219; `index.json` = copia celui al
șirului; `reteta.json` = cea veche cu `ce_este`, `ferestre`, `start`, `sha256` (și `date`) schimbate pe loc și
`din_pachet`, `amestec_conversatie`, `sir` adăugate la sfârșit (`%g` pentru procent: `12.5`, `87.5`). Crate: `s219::pachet`.

**Generatorul lui Python, exact** (`pyrandom.rs`, verificat pe 10 semințe, și negative și peste 2^64):
1. pornirea: MT19937 cu „init_by_array” pe cuvintele de 32 de biți ale lui |samanta| (de jos în sus; 0 → [0]);
2. `getrandbits(k)`: cuvinte de 32 de biți, primul = partea de jos, ultimul tăiat la biții de sus de care e nevoie;
3. `_randbelow(n)`: `getrandbits(n.bit_length())` până iese < n; `randint(a, b)` = a + `_randbelow(b − a + 1)`;
4. `sample(range(n), k)`: drumul „listă” dacă n ≤ 21 + (4^⌈log₄ 3k⌉ dacă k > 5), altfel drumul „mulțime” (trage din nou
   cât iese un indice deja ales). Logaritmul e socotit pe întregi (3k nu e niciodată o putere a lui 4); crate-ul refuză
   k > 2^40, unde virgula mobilă a lui Python ar putea alege altfel.

**Ce nu face:** `--start` (copierea modelului antrenat după verificarea formei KGR1); `reteta.start` rămâne `null`.

## 14. Proba de aur a pașilor 6–8 (rezultat)

`proba/proba_aur_2.py` rulează uneltele neschimbate pe o copie a clonei Kronos (Python 3.12.3, PyTorch 2.14.1+cpu): 3 texte
ale proiectului (6.000 / 2.500 / 1.200 de caractere) → tokenizerul W2 (din `mic_f32.kgr`) → 3 șiruri pe bucăți (int16 cu
7 și 5 bucăți, int32 cu 8) → 3 pachete `pachet_os` (uniform, amestec text cu `--samanta` și `--pasi`, „natural”; cu și
fără sumele datelor) → șirul unic (12 bucăți) → 3 pachete S219 (10 % / 50 % / 12,5 %; drumul „mulțime” și drumul „listă”;
sămânță negativă). `tests/pachet_intreg.rs` face tot lanțul **doar cu crate-ul, din text**: toate cele 63 de fișiere
de ieșire (32 de bucăți, 4 `index.json`, 27 de fișiere în cele 6 pachete) sunt **identice la octet**. Din Python se iau doar câmpurile Î8.
`tests/python.rs`: `repr` și `%g` pe ~950 de numere reale, `json.dumps` pe texte și structuri, generatorul pe 160 de rânduri.

## 15. Curățarea textului brut (runda a treia, pasul 10; `unelte/curata_date_ws.py`, din cod și măsurat)
Lanțul întreg din fața pachetului e în `LANT-DATE.md`; regulile curățării, cu rândurile, în `LANT-DATE.md` §3.
Crate: `curatare::Curatare` (texte date pe rând, în ordinea unealtei) / `curatare::curata` (tot, în memorie), pentru
sursele `wikipedia_ro`, `wikisource_ro`, `fineweb2_ro` (cu limita de 3 GB), `fabule_ro`, `cod_instruct`. Ies exact
`antrenare.txt`, `validare.txt` și `info.json` (ora `curatat` o dă cine cheamă; `info.json` cu `\n`, ca pe Linux — pe
Windows unealta scrie `\r\n`, Î9). Pentru asta crate-ul are, scrise de noi: forma NFC (`text_py::nfc`, UAX #15, datele
din Python 3.12 = Unicode 15.0), `lower()` / `isalpha()` / `isspace()` / `strip()` / `split()` ca Python (`text_py`) și
BLAKE2b (`blake2b`, RFC 7693).

**Proba (pragul din `PREDICTIE.md`, neschimbat):** unealta neschimbată (SHA-256 `2383adcb…`), Python 3.12.3 + pyarrow
25.0.1, pe 155 de texte `wikipedia_ro` (28 scrise de noi pentru cazurile rare + 127 de articole Wikipedia; 17 prea scurte,
4 stricate, 2 duplicate, 13 sedile, 130 antrenare, 2 validare) și 7 rânduri `cod_instruct` (+1 sărit, cu `None`):
`antrenare.txt`, `validare.txt`, `info.json` **identice la octet** (`tests/curatare.rs`; sumele în
`tests/aur/curatare/SUME.sha256`). În plus: NFC și `lower()` identice cu Python pe fiecare caracter Unicode și pe 1.500 de
șiruri amestecate; BLAKE2b identic pe cei 256 de vectori publici fără cheie și pe `hashlib` cu 8 octeți.

## 16. Textul cu numere (runda a patra, veriga 4; `unelte/numere_ws.py` `text_numere`, din cod și măsurat)
- Ce face (`text_numere(octeti, samanta=0)`): `random.Random(samanta)`; cât timp textul are sub `octeti` octeți UTF-8,
  o bucată: `randint(6, 30)` rânduri, fiecare ales cu `choices` din 6 feluri (greutăți 0,30 / 0,14 / 0,12 / 0,14 /
  0,14 / 0,16: calcule, date, prețuri, măsuri, ordine, propoziții), unite cu `\n`, plus `\n<|endoftext|>\n`. Iese deci
  puțin peste `octeti` (ex. 260.000.000 → 260.001.094).
- Fișierul real: `date/ws/curat/numere/antrenare.txt` = `text_numere(260_000_000)` (`NUMERE_OCTETI`), scris cu
  `newline="\n"` (deci la fel pe Windows și pe Linux); refăcut doar dacă lipsește, e mai mic sau nu are
  `<|endoftext|>` în primii 200.000 de octeți (`scrie_numere`).
- Ce a cerut crate-ul în plus față de generatorul din pasul 7: `random()` (53 de biți: `(a >> 5) · 2^26 + (b >> 6)`),
  `choices` (sume cumulate de la stânga, `bisect_right` pe `random() · total`), `choice`, `randrange`, `sample` pe o listă
  de 14 nume (drumul „listă”); calendarul gregorian de la 1 ianuarie 1900 (o zi de luni), `f"{n:,}"`, `capitalize`.
- Crate: `numere::text_numere(octeti, samanta)` sau `numere::Numere` (bucată cu bucată, pentru fișierul mare).
- **Proba de aur** (`tests/numere.rs`, date `tests/aur/numere.txt` din `tests/aur/valori_numere.py`): 10 cazuri (semințe
  0, 1, 7, −5, 2^40 + 3, 123.456.789; 1 octet … 10 MB) și cazul real de 260 MB, sămânța 0 (SHA-256
  `263097d3dd98c71e50289a1421efcf54bd6bb27ac6b96a527da3ddf4e035a8a4`): **identice la octet**. Cazul mare rulează cu
  `cargo test --release --test numere -- --include-ignored` (~4 s).

## 17. Amestecul W2 (runda a patra, veriga 5; `unelte/pregateste_amestec_ws.py` `scrie_amestecul`, din cod și măsurat)
- Intră: fișierele de antrenare ale celor 10 surse din `AMESTEC` (`unelte/antreneaza_tokenizer_ws.py:38–44`), citite ca
  octeți, plus numerele (§16). `total = mărimea(TinyStories) / 0,45` (număr real); pentru fiecare sursă, în ordinea
  dicționarului: `dorit = int(total · parte · parte_sursă)` (înmulțirile de la stânga, tăiat spre zero).
- TinyStories intră întreg; celelalte prin `inceputul`: dacă fișierul are cel mult `dorit` octeți, tot; altfel ultimul
  `<|endoftext|>\n` aflat **în întregime** în primii `dorit` octeți (`rfind(..., 0, dorit)`), tăiat după el; fără el, după
  ultimul `\n`; fără niciun `\n`, gol. Apoi `\n` la capăt dacă lipsește și `<|endoftext|>\n` dacă textul fără spațiile
  ASCII de la coadă nu se termină cu despărțitorul. Octeții se lipesc neschimbați (deci și `\r\n`-urile din surse).
- `info.json`: `{"surse": {<sursa>: {categorie, octeti, octeti_doriti, toata_sursa, parte_reala}}, "octeti",
  "parti_pe_categorii"}` (sursă lipsă: `{categorie, octeti: 0, lipseste: true, parte_reala: 0.0}`), cu `parte_reala =
  round(octeti / scris, 4)`; `json.dumps(indent=1, ensure_ascii=False)`, fără rând nou la sfârșit, scris cu `write_text`
  **fără `newline=`** — pe Windows are `\r\n`, pe Linux `\n` (aceeași întrebare ca Î9).
- Crate: `amestec::scrie_amestecul(&|cale| octeții fișierului sau None)` → `antrenare` + `info_json`.
- **Proba de aur** (`tests/amestec.rs`, date `tests/aur/amestec/` din `tests/aur/proba_aur_4.py`): 3 cazuri cu surse de
  umplutură (toate sursele; cazuri rare: fără `\n` la capăt, fără despărțitoare, `\r\n`, fișier gol, despărțitor urmat
  de spații, surse lipsă; TinyStories minuscul) și fișierul de numere adevărat: `antrenare.txt` și `info.json`
  **identice la octet**; `inceputul` pe 1.861 de tăieturi și `round(x, 4)` pe 3.012 valori, identice.
- Neportat (încă): codificarea amestecului în simboluri e deja în crate (`tokenizer`), dar unealta îl citește cu
  `read_text` (`\r\n` → `\n`) și îl taie în bucăți după `<|endoftext|>` (`bucati_intre_texte`) — simbolurile ies la fel
  ca pe textul întreg (despărțitorul e simbol special); nedovedit încă pe amestec întreg.

## 18. Pregătirea TinyStories (runda a patra, veriga 3; `module/date_tinystories.py` `pregateste`, din cod și măsurat)
- Configurarea reală (`config/laptop_antrenare_lunga_2.toml:33`): `director = "date/tinystories_tot"`, `megaocteti =
  2230.0` (≥ tot fișierul de 2.227,8 MB), `procent_validare = 0.011`, `validare_din = "date/tinystories_r2"`. Cu
  `validare_din`, `p = 0`: se citesc `int(2230e6)` octeți de la începutul fișierului de antrenare (adică tot).
- Bucata descărcată: UTF-8 cu `errors="ignore"`, tăiată la `<|endoftext|>`, **fără prima și ultima bucată** (chiar
  dacă fișierul e citit întreg), `strip()` (spațiile Unicode ale lui Python), fără cele goale.
- Validarea: cu `validare_din`, `validare.txt` de acolo copiat octet cu octet (`shutil.copyfile`), iar poveștile lui
  citite cu `read_text` (`\r\n` → `\n`); fără, o bucată `int(total · p)` din fișierul oficial de validare.
- Se scot din antrenare poveștile din `fara_povestile_din` și cele care apar identic în validare
  (`scoase_ca_in_validare`); fără `validare_din`, din validare cele din antrenare și din `fara_povestile_din`. Poveștile
  repetate în antrenare rămân (nu se scot duplicatele între ele).
- Se scrie `"\n<|endoftext|>\n".join(povesti) + "\n"` cu `write_text` **fără `newline=`**: pe Windows fiecare `\n` devine
  `\r\n` (de aici `\r\n`-urile din amestec, §17), iar `octeti_antrenare` numără textul **dinainte** (deci pe Windows
  fișierul e mai mare decât `octeti_antrenare`). `octeti_validare` (cu `validare_din`) = mărimea după `read_text`.
- `info.json`: cheile din `cerute` (`versiune`, `megaocteti`, `procent_validare`, `url_antrenare`, `url_validare`,
  [`decalaj_antrenare_mo`, `decalaj_validare_mo`, `fara_povestile_din`], [`validare_din`]), apoi `sursa`,
  `povesti_antrenare`, `povesti_validare`, `scoase_din_antrenare`, `scoase_din_validare`, `octeti_antrenare`,
  `octeti_validare`, [`scoase_ca_in_validare`]; `json.dumps(indent=2, ensure_ascii=False)`, fără `newline=`.
- Crate: `tinystories::pregateste(&Cerute, &Intrare { bucățile de octeți }, Randuri)`; `Cerute::bucata_antrenare()` spune
  ce octeți ar descărca unealta, `felie` îi taie dintr-un fișier local. Descărcarea rămâne în afara crate-ului.
- **Proba de aur** (`tests/tinystories.rs`, `tests/aur/proba_aur_5.py`): 3 cazuri pe **texte de umplutură** în formatul
  TinyStories (nu TinyStories, vezi Î13): identice la octet; pe Windows crate-ul scrie aceleași texte cu `\r\n`
  (nedovedit pe Windows: aici nu e Windows).

## 19. Curățarea perechilor OPUS și a codului din The Stack (runda a patra, restul verigii 2; din cod și măsurat)
- **Perechile** (`tatoeba_en_ro`, minim 3; `europarl_en_ro`, minim 15; `texte_perechi`): pentru fiecare arhivă `*.zip`
  (în ordinea numelor), primul membru `*.en` și primul `*.ro`, citite rând cu rând ca octeți (tăiate după `\n`), până la
  cel mai scurt (`zip`); fiecare rând `decode("utf-8", "replace")` + `strip()`; se păstrează doar dacă ambele sunt nevide și
  `0,3 < len(en) / len(ro) < 3,3` (caractere, strict); textul e `EN: <en>\nRO: <ro>` și merge apoi pe drumul obișnuit
  (`normalizeaza` cu sedile, stricat fără verificarea literelor, amprentă, validare 1 %). Crate: `curatare::perechi(en, ro)`
  → texte pentru `Curatare::adauga`.
- **Codul** (`cod_stack`, minim 200, limita 0,68 GB; `fisiere_cod` + `de_ce_nu_cod`): rândurile din
  `cod_stack_smol/**/*.json` (JSON pe rând, fără `surse.json`, rândurile goale sărite), apoi din `cod_stack_dedup/**/*.parquet`
  (coloanele `content`, `max_stars_repo_licenses`, `max_stars_repo_name`, `max_stars_repo_path`, `hexsha`). Fiecare rând se
  numără la `citite`; conținutul care nu e text se sare fără motiv; apoi, în ordine, motivele: `fara_licenta_permisiva`
  (nicio licență sau vreuna din afara celor 11), `marime_nepotrivita` (sub 200 sau peste 100.000 de octeți UTF-8),
  `randuri_prea_lungi` (un rând peste 1.000 de caractere sau media peste 100 de octeți pe rând), `generat_automat`
  (`GENERAT` cu `re.IGNORECASE` în primele 8 rânduri; în Python 3.12 „i” prinde și „İ”, „ı”), `prea_putine_litere`
  (`isalnum()` sub 25 % din primele 5.000 de caractere). Cele bune: NFC, fără caractere de control și `<|endoftext|>`,
  fără spațiile de la capăt de rând, cel mult un rând gol, `strip()` — **fără** înlocuirea sedilelor; apoi minim,
  stricat, amprentă, validare 1 %, ca la celelalte. Pentru fiecare păstrat, un rând în
  `date/ws/brut/cod_stack_atribuiri.jsonl`: `{"sursa", "depozit", "cale", "licente", "amprenta", "in"}`
  (`json.dumps` fără `indent`, `ensure_ascii=False`).
- `info.json` la cod: `citite` = toate fișierele văzute (nu doar cele bune), iar după `octeti_validare` vine
  `aruncate_cod` (motivele în ordinea primei apariții). Crate: `curatare::curata_cod(sursa, &[FisierCod])` →
  `antrenare`, `validare`, atribuirile și `Curatare` (pentru `info_json`). Citirea arhivelor zip, a JSON-ului pe rând și
  a parquet-ului rămâne în afara crate-ului (crate-ul primește membrii `.en` / `.ro` și rândurile gata scoase).
- Limită cunoscută: un `content` cu surogate singure (posibile în JSON prin `\ud800`) nu se poate da crate-ului ca text
  Rust; unealta le-ar număra ca `?` la mărime. Nu apare în proba noastră; necunoscut dacă apare în The Stack.
- **Proba de aur** (`tests/curatare_r4.rs`, `tests/aur/proba_aur_6.py`, pyarrow 25.0.1): identice la octet pe cele 3 surse.

## 20. Amestecul → simboluri și numele din cache (runda a patra, veriga 7; din cod și măsurat)
- `pregateste_amestec_ws.main`: textul amestecului se citește cu `read_text` (UTF-8 strict, `\r\n` și `\r` → `\n`), deci
  simbolurile nu depind de `\r\n`-urile lăsate de Windows (§17, §18). Se taie cu `bucati_intre_texte(text, 8_000_000)`:
  de la `start`, bucata se termină imediat după primul `<|endoftext|>` care începe la `start + 8.000.000` sau mai departe
  (indici în **caractere**), sau la capătul textului. Fiecare bucată se codifică separat (`_codifica`, int16
  little-endian), iar `torch.cat` le pune cap la cap. Măsurat: identic cu codificarea textului întreg.
- Numele din cache (`module/model_continuu.py:53–62`): `simboluri_` + primele 16 cifre hex ale SHA-1 peste textul UTF-8
  (după `read_text`) urmat de octeții fișierului tokenizerului + `.pt`. Pentru W2 (`simboluri_be12c6d88276d79d.pt`) trebuie
  exact octeții lui `date/ws/bpe_16384.json` (cu `info`-ul lui), care nu sunt publici (Î12); cu tokenizerul din
  `mic_f32.kgr` numele iese altul.
- Crate: `simboluri::read_text`, `simboluri::bucati_intre_texte(text, marime)`, `simboluri::simboluri(&tok, text, marime)`,
  `simboluri::ca_int16`, `simboluri::nume_cache(text, octeti_tokenizer)`; SHA-1 în `sha1`. Fișierul `.pt` nu se scrie
  (veriga 8 face bucățile din simboluri; câmpul `sursa.octeti` din `index.json` rămâne dat de cine cheamă, §11).
- **Proba de aur** (`tests/simboluri.rs`, `tests/aur/valori_simboluri.py`): identic pe toate cele 20 de rânduri.

## 21. Harta surselor W2 (runda a patra, veriga 9; `unelte/harta_surse_w2.py` `construieste`, din cod și măsurat)
- Intră: `info.json` al amestecului (ordinea și octeții surselor), `antrenare.txt`, bucățile int16 (`index.json`: `tip`,
  `ordine_octeti`, `bucati[].fisier / inceput / simboluri`, `sha256_tot`), tokenizerul (lungimea în octeți a fiecărui
  simbol, speciale ca text) și începutul fișierului fiecărei surse.
- Granițele: octeții cumulați din `info.json` minus `\r\n`-urile fiecărei surse (numărate în felia ei din amestec; un
  `\r\n` rupt între două surse nu se numără), căutate **exact** între simboluri (căutare binară la stânga în începuturile
  simbolurilor; o graniță chiar la capăt = numărul total de simboluri).
- Verificările (toate trebuie să fie adevărate ca harta să se scrie): totalurile (`octeti` din `info.json` = mărimea
  fișierului = suma surselor; octeții simbolurilor = mărimea minus `\r\n`); niciun `\r` singur; ordinea surselor = ordinea
  din `AMESTEC`; granițe exacte; începutul fiecărei surse (200 de caractere) la fel în trei locuri: simbolurile decodate
  („replace”), fișierul sursei (402 caractere citite fără traducere, apoi traduse) și amestecul (1.608 octeți „replace”,
  traduși); suma părților (cu `sum()` din Python 3.12, adunare **compensată Neumaier**) la 1e-12 de 1; toate sursele într-o
  grupă (`GRUPE`).
- **De știut:** (a) o sursă care lipsește (`"lipseste": true` în `info.json`) face unealta să se oprească cu eroare (vrea
  să-i citească fișierul); (b) o sursă care intră cu sub 200 de caractere în amestec face harta să pice (începutul ei
  include deja sursa următoare); (c) o sursă care ar începe cu spații ar rupe un simbol la graniță. Niciuna nu apare la
  W2-ul real (sursele sunt de megaocteți și curățate cu `strip()`).
- Crate: `harta::construieste(&Intrare)` → (JSON-ul hărții, `toate_ok`), `harta::scrie` (`indent=1`); `secunde` (ora
  rulării) îl adaugă doar `main`. Căile din JSON sunt cele implicite ale unealtei (`BUCATI`, `AMESTEC_TXT`, `INFO`, `TOKENIZER`).
- **Proba de aur** (`tests/harta.rs`, `tests/aur/proba_aur_7.py`, numpy 2.5.2): identic la octet pe cele 5 cazuri.

## 22. Expresiile regulate ale lanțului de conversație (runda a cincea, înaintea verigilor C2–C3; din documentația `re` și măsurat)
**De ce:** `conversatie_chat.py` și cele 6 unelte pe care le importă (`conversatie_wikipedia`, `conversatie_text`,
`conversatie_tipuri`, `romana_raspunsuri`, `genereaza_conversatie`, `ortografie_ro`; plus `module/model_conversatie`)
scot faptele din Wikipedia aproape numai cu `re`. Inventarul (`proba/inventar_re.py`, Kronos commit `8414767`, fișierele
neschimbate de la `dbe6d26`; ieșirea în `inventar_re.json`): 139 de tipare scrise întregi în apeluri, 100 compilate la
nivel de modul, 45 construite din bucăți (44 rezolvate; rămâne `regula_sablonului` din `romana_raspunsuri.py:810`,
făcut din `re.escape` pe un șablon, folosit la S76c, nu în C2) → **176 de tipare diferite**. Steagurile: fără (166),
`I` (7), `S` (1), `M` (1), `I|M` (1). Apelurile: `search` (~120), `compile` (112), `sub` (22), `findall` (20),
`finditer` (8), `match` (9), `fullmatch` (5), `split` (prin tipar, câteva).
**Piesele folosite** (după analizorul lui Python): litere, `.`, clase cu intervale / negare / `\d \s \w \S \D`, `^ $ \b`,
alternări, grupuri cu captură (și cu nume, `(?P<x>…)`), repetări lacome (`MAX_REPEAT`) și leneșe (`MIN_REPEAT`),
privirile înainte și înapoi, pozitive și negative. **Nu apar:** trimiteri înapoi, grupuri atomice, repetări posesive,
`(?(1)…)`, steagurile `X` / `A`.

**Motorul `pachet_kronos::rex`** (scris de noi; `Regex::nou(tipar, steaguri)`; indicii în caractere, ca Python):
- întoarcere (backtracking) cu stivă proprie, ordinea variantelor ca în `_sre`: stânga întâi, lacom = mai mult întâi;
- `\w` = `isalnum() or "_"`, `\d` = `isdecimal()`, `\s` = `isspace()` (tabelele Unicode 15.0 din runda 1);
- `$` = la capăt sau înaintea unui `\n` final; cu `M`, înaintea oricărui `\n`; `^` cu `M`, după `\n`; `.` fără `S` nu ia `\n`;
- `\b`, `\B` sunt false pe textul gol (ca `_sre`);
- `I`: litera mică simplă a caracterului (U+0130 → `i`) se compară cu a tiparului, plus cele 50 de excepții ale lui
  Python (`ı`/`i`, `ſ`/`s`, `σ`/`ς`, …; `proba/tabel_rex.py`); clasele trec la litere mici ca la `_compile_charset`;
- o repetare al cărei corp poate fi gol: o trecere goală e primită, dar după ea repetarea se oprește (ca `MAX_UNTIL` /
  `MIN_UNTIL`); prima variantă (trecerea goală respinsă) dădea alte grupuri pe `(a*)*b`, `(\s*)+$`;
- `finditer`, `sub`, `split`: după o potrivire goală, următoarea care începe în același loc nu are voie să fie goală
  („must_advance”, Python 3.7+);
- șablonul lui `sub`: `\1`–`\99`, `\g<n>`, `\g<nume>`, `\n \t \r \\`; un grup absent dă "";
- refuză (eroare) ce nu e în subset: trimiteri înapoi, `(?>…)`, `*+`, steaguri globale care nu sunt la început,
  privire înapoi de lățime variabilă.
**Proba** (`tests/rex.rs`, date din `proba/valori_rex.py`, Python 3.12.3, doar biblioteca standard): cele 176 de tipare
+ 40 de tipare de stres scrise de noi, pe 835 de texte (articolele Wikipedia din `tests/aur/curatare/wikipedia_ro`,
primul lor paragraf, propozițiile, paragraful cu `\n` la capăt și cu litere mari, plus 47 de texte rare): pentru
fiecare pereche, toate potrivirile `finditer` cu toate grupurile, `match`, `fullmatch`, `sub` (`[\g<0>]` și `<\1>`),
`split` → o sumă SHA-256 pe tipar. **216 / 216 identice.** 127 din cele 176 de tipare reale au potriviri în texte.
Stricările de probă: 8 stricări ale motorului, toate pică după întărirea probei (§ PREDICTIE.md, runda a cincea).
**Neportat încă:** C2 însuși (faptele, șabloanele, `Random(1126)`); urmează pe acest motor.

## 23. Filtrul articolelor Wikipedia (runda a șasea, C2 prima bucată; `unelte/conversatie_wikipedia.py` v3, din cod și măsurat)
Unealta (Kronos `09d1022`, fișierul neschimbat față de `8414767`) e folosită de C2 (`conversatie_chat.candidati`), de
`conversatie_text.py` și de `conversatie_tipuri.py`. Crate-ul: `pachet_kronos::wiki` (`Filtru::nou()` compilează o dată
cele 30 de tipare și listele de cuvinte, copiate neschimbate ca date).
- **`articole`**: fișierul citit ca text (rânduri universale: `\r\n`, `\r` → `\n`), tăiat la `<|endoftext|>`; ultima
  bucată intră doar dacă nu e goală după `strip()`. Citirea pe bucăți de 64 Mi caractere dă același rezultat.
- **`curata_inceputul(articol, paranteza_max=60)`**: primul rând al lui `articol.strip()`, cu `strip()`; refuzat dacă
  e gol, dacă primul caracter nu e `isupper()` (tabel nou, `src/unicode_sus.rs`, scos din Python 3.12 de
  `proba/tabel_sus.py`; include literele „Other_Uppercase”: `Ⅷ`, `Ⓐ`), dacă are unul din `= | { } [ ] < > # * •`,
  paranteze neîmperecheate sau una în alta, sau o paranteză cu mai mult de `paranteza_max` caractere înăuntru. Altfel:
  parantezele (cu spațiile dinainte) scoase, `\s{2,}` → un spațiu, spațiile dinaintea `, . ; :` scoase, `strip()`.
- **`pereche_din(articol, 60, 30)`**: prima propoziție (tăierea `_PROPOZITII`), cu `_PREFIX` „X este / sunt / a fost /
  au fost …”, nu ruptă (`propozitie_rupta`: 7 reguli, în ordine), X nu începe cu „Un, O, În, La, …” (18 cuvinte),
  40–350 de caractere, terminată în `. ! ?`, cel mult 30 de cuvinte, fără „ǎ”, fără `_RUPT`, liste (`are_lista`),
  numerale fără „de” (`numeral_fara_de`, cu `int()` pe cifrele oricărui alfabet) și acord greșit. Apoi felul: „om”
  (6 reguli: paranteza cu anii / „n.”, meseria, „fiul / fiica”, naționalitatea, `PERSOANE_IN_PLUS`, „născut / decedat”,
  „un fost / o fostă”; anulat de un loc sau de `NEPERSOANE_IN_PLUS`), „loc” (cu „din / în / situat”), altfel „ce”;
  `mic` (sate, sportivi), `poate_om` (2–4 cuvinte cu literă mare). Ordinea cheilor din dicționar: `tip, intrebare,
  raspuns, mic, lungime, x, verb, poate_om` (`lungime` = `len(articol)`, în caractere).
- **De știut, din cod (sigur: urmărit de două ori și arătat de probă):** `corp = articol[len(paragraf):]` taie din
  articolul **ne**curățat cu lungimea paragrafului curățat: la articolele care încep cu `\n` (toate, în afară de primul
  din fișier), `corp` începe cu ultimele caractere ale primului paragraf. Crate-ul face la fel (proba o prinde).
- **Două reguli care nu pot schimba nimic** (sigur: drumul urmărit de două ori, iar stricarea lor trece proba):
  (a) „prescurtare și sub 40 de caractere” (`rstrip(".!?")`): răspunsul are aceeași lungime ca prima propoziție, iar
  pragul de 40 îl refuză oricum; (b) `x[0].lower()`: X începe mereu cu `[A-ZĂÂÎȘȚ]` (tiparul `_PREFIX`), unde litera
  mică simplă și cea întreagă coincid. Nu sunt greșeli: doar cod fără efect.
- **`greseala_de_tipar`**, **`oamenii_dupa_prenume`**: ca în unealtă (numărătorile se dau ca `BTreeMap`).
**Proba** (`tests/wiki.rs`, date din `proba/valori_wiki.py`): 4.081 de articole (cele 131 din hub, 1.509 variante cu
alt paragraf primul, 2.362 de propoziții ca articole, 79 scrise de noi) × 3 seturi de parametri + `curata_inceputul`
× 2, plus 2.441 de propoziții prin filtre (cu `greseala_de_tipar` pe 3 praguri) și `oamenii_dupa_prenume` (minim 1–3):
**6.525 / 6.525 de rânduri identice**, SHA-256 `79cfa213…`. 133 de perechi (97 „ce”, 26 „om”, 10 „loc”).
**Neportat încă din C2:** `text_din`, `cheie_subiect`, `bucati`, `necunoscute` (ortografia), faptele, șabloanele, `Random(1126)`.
**A doua bucată din C2** (tot runda a șasea): `normalizat` / `bucati` (`unelte/genereaza_conversatie.py`),
`cheie_subiect` (`conversatie_chat.py`), `text_din` și `_STRAINE` (`unelte/conversatie_text.py`), plus filtrul pe articol
din `conversatie_chat.candidati` (`Filtru::articol_bun`: pereche, text de 150–700 caractere care începe cu primul cuvânt
al răspunsului, fără alte alfabete) — **fără** bucățile interzise / folosite și fără ortografie (cer fișiere care nu sunt în Git).
- `normalizat(t)` = `lower()`, NFKD, fără semnele cu `combining() ≠ 0`, tot ce nu e `[a-z0-9 ]` → spațiu, spațiile
  strânse. Pentru că la capăt rămân doar litere ASCII, crate-ul nu face NFKD întreg: un tabel (`src/unicode_ascii.rs`,
  `proba/tabel_ascii.py`) spune, pentru fiecare caracter de după `lower()`, ce bucată ASCII lasă (1.128 de caractere) sau
  că dispare (191 de intervale de semne combinante); restul: el însuși dacă e în `[a-z0-9 ]`, altfel spațiu.
  Ordinea `lower()` → NFKD contează (măsurat în Python: invers, 492 de caractere dau altceva, de ex. `ᴬ`).
- `bucati(t, n=8)`: mulțimea șirurilor de n cuvinte la rând din `normalizat(t)`.
- `text_din`: primul rând al lui `articol.strip()`, cu `" ".join(split())`, fără parantezele rupte
  (`\s*\((?:[^()]*\bîn\s*,[^()]*|[^()]*\s)\)`), propozițiile până la prima ruptă (`propozitie_rupta`, `_RUPT`, sau fără
  `. ! ?` la capăt), unite cu un spațiu.
**Proba** (`tests/wiki2.rs`, `proba/valori_wiki2.py`): `normalizat` pe **fiecare** punct de cod (o sumă), 24 de șiruri
rare scrise de noi (`tests/aur/wiki/rare.json`) și cele 4.081 de articole (sumele lui `normalizat`, ale bucăților de 8
și 3, `text_din`, `_STRAINE`, filtrul): **toate identice**; 24 de articole trec filtrul. Stricări: fără tabelul ASCII
pică, semnele combinante → spațiu pică, `lower()` după NFKD pică (rândul pe punctele de cod).
**A treia bucată din C2** (runda a șasea): filtrul de ortografie `unelte/ortografie_ro.py` → `pachet_kronos::ortografie`.
- `construieste(surse, minim=3, bucata=64 Mi)`: fiecare sursă citită ca text pe bucăți de `bucata` **caractere**; în
  fiecare bucată, cuvintele `[A-Za-zĂÂÎȘȚăâîșțÁÉÍÓÚÜÖáéíóúüöÇçÑñ]+`, cu `lower()`; rămân cele cu cel puțin `minim`
  apariții. **De știut (sigur, arătat de probă):** un cuvânt tăiat de marginea unei bucăți se numără ca două cuvinte
  (la 64 Mi caractere, câteva pe Wikipedia întreagă). Lista se scrie `sorted`, `cuvânt\tn\n`, cu `write_text` fără
  `newline=` (pe Windows: `\r\n`). `SURSE` = Wikipedia + Wikisource curățate (veriga 2, deja în crate).
- `citeste_lista`: `splitlines()` (și separatorii Unicode), `partition("\t")`, `int(n or 1)`; `Cunoscute`: formele fără
  diacritice (`ăâîșț` → `aaist`) cu cea mai deasă formă cu diacritice de **cel puțin** 20 de ori mai deasă nu se socotesc
  cunoscute (de ex. „si” față de „și”).
- `citeste_exceptii`: rândurile nevide care nu încep cu `#`, `strip().lower()`; fișierul lipsă = mulțime goală.
- `necunoscute(text)`: propozițiile (`(?<=[.!?…:])\s+|\n+`), în fiecare cuvintele; un cuvânt cu literă mare care nu e
  primul din propoziție e nume propriu (sărit); necunoscut = forma mică nu e cunoscută și nu e excepție; în ordine, fără
  repetări (după forma scrisă).
**Proba** (`tests/ortografie.rs`, `proba/valori_ortografie.py`): listele pe (bucata, minim) = (64 Mi, 3), (997, 1),
(50, 2) din articolele hub-ului + `sursa_ortografie.txt` (scris de noi), excepțiile, o listă cu rânduri ciudate și
`necunoscute` pe 6.526 de texte: **6.531 / 6.531 de rânduri identice**. Stricări: citirea fără bucăți, `>` în loc de
`>=` la raport, numele proprii nesărite — toate pică.
**Ce lipsește ca C2 să meargă cap-coadă doar cu crate-ul:** mulțimile de bucăți interzise (citesc examenele și
validările: `INTERZISE_JSON`, `INTERZISE_TEXT`, `bucati_examene`, `texte_folosite`, plus `lucru/romana_raspunsuri_r2`,
care nu e în Git), apoi faptele, șabloanele și `Random(1126)`.

## 24. Faptele C2 și perechile de chat (runda a șaptea; `unelte/conversatie_chat.py` `fapte_din` + pasul `perechi`, din cod și măsurat)
Uneltele (Kronos `09d1022`): `conversatie_chat.py` (`fapte_din`, `_formulari_definitie`, `_intrebare`, `alege_deoparte`,
`perechi_fapte`, `perechi_sociale`, `perechi_dialog`, `scoate_scurgeri`, `verifica_scurgeri`, ramura `perechi` din `main`),
`conversatie_text.py` (`intrebari_din_text`), `conversatie_tipuri.py` (`extrage`, `_unic`, `_in_propozitie_despre_x`,
`_lista_nume`, `cap`), `romana_raspunsuri.py` (`fara_diacritice`, `norm`, `contine`, `substantiv`, `scurtata`,
`valoare_cheie`), `module/model_conversatie.py` (`intrebarea`). Crate-ul: `pachet_kronos::fapte` (`Fapte::nou()`
compilează o dată cele 39 de tipare; datele — tiparele, listele, șabloanele — sunt copiate neschimbate de
`proba/tabel_fapte.py` în `src/fapte_date.rs`).
- **`norm(s)`** = `lower()`, apoi `fara_diacritice` (NFKD, fără caracterele cu `combining() ≠ 0`), apoi mii lipite
  (`(?<=\d)[.\s](?=\d{3}\b)` → nimic), virgula zecimală → `_`, tot ce nu e `[a-z0-9_ ]` → spațiu, spațiile strânse. Spre
  deosebire de `normalizat` (§23), aici contează și ce e între pași (cifrele Unicode, `\s`, `\b`), deci crate-ul face NFKD
  întreg: tabelul `src/unicode_fapte.rs` (`FARA`, 6.775 de caractere) + silabele Hangul după algoritmul public din standard.
  Se poate face caracter cu caracter: NFKD reordonează doar semnele combinante, care oricum dispar.
- **`substantiv`**: `_COPULA` pe propoziția fără `(...)`; sare un adjectiv din `ADJECTIVE_INAINTE` dacă are al doilea
  cuvânt; bun doar cu ≥ 3 caractere, `isalpha()` și `islower()` (tabelele `MIC`, `MT` din Python: `islower` = cel puțin o
  literă mică și nicio literă mare / „titlu”).
- **`scurtata(p, max, la_virgula)`**, **`valoare_cheie`**: ca în unealtă (tăierea la prima virgulă de după al 6-lea cuvânt;
  „În / La / Din” + număr, altfel de la primul cuvânt cu literă mare care nu e primul).
- **`intrebari_din_text`**: ordinea faptelor: definiția, apoi (loc) județ, comună, locuitori, distanța; (loc, ce) regiune,
  capitală, suprafață; (om) născut, murit (doar cu „(n.” în text); (ce) regizat, scris, fondat, dezvoltat, an. Distanța nu
  are răspuns în `RASPUNS`, deci `fapte_din` o sare (crate-ul o calculează la fel, fără efect).
- **`extrage`**: 12 tipuri în ordinea lui `GENERATOR`; „personaj” (pe care `fapte_din` îl sare) e portat în runda a treisprezecea (§36). `_unic` compară
  mulțimea valorilor grupului (cu `None`); `_in_propozitie_despre_x` caută în propozițiile `_PROPOZITII.split`, poziția
  potrivirii e în propoziție; `_lista_nume` potrivește de la poziție (felia e echivalentă: tiparul nu privește înapoi).
  Regula de la capăt: cheia are ≥ 2 caractere, e în text, nu e în X și X nu e în ea.
- **`fapte_din`**: valoarea trebuie să fie în textul normalizat ca **subșir** (`norm(v) in norm(text)`, nu cuvânt întreg);
  la sfârșit ies faptele (în afară de definiție) a căror cheie normalizată e subșir în X normalizat; `categorie` se pune
  ultima în dicționar.
- **Pasul `perechi`**: `Random(1126)` o singură dată, în ordinea: `perechi_fapte` (tipurile `sorted`, fiecare listă
  `shuffle`, apoi câte un `choice` al formulării pe pereche, cel mult 1.000 pe tip), `perechi_sociale` (fiecare întrebare
  de 15 ori cu un `choice` al răspunsului; apoi salut × „ce faci” cu două `choice`), `perechi_dialog` (`len(fapte) // 10`,
  cinci `choice` pe dialog, felul = `k % 3`), `scoate_scurgeri`, `shuffle`, `id` = `chat_NNNNNN`. `shuffle` e cel din
  Python 3.12 (de la capăt spre început, `_randbelow(i + 1)`). `perechi.jsonl`: `json.dumps(ensure_ascii=False)` + `\n`
  pe fiecare; cheile `fel, tip, prompt, intrebare, raspuns, cheie (listă), subiect, id`. `perechi_info.json` cu
  `indent=1`, `pe_fel` / `pe_tip` în ordinea primei apariții (`Counter`), `exemple_random_1160` = `Random(1160).sample`;
  crate-ul lasă afară doar `secunde` (ceasul). `alege_deoparte`: `round()` cu jumătatea spre par.
- **Ce nu se poate face aici:** examenul (`construieste_examen`) nu e portat — ar face întrebări de examen (legea lui
  Kronos); mulțimile de bucăți interzise așteaptă fișierele lui Kronos (nota centrului 22:34, `LANT-DATE.md` §8).
**Proba** (`tests/fapte.rs`, `proba/valori_fapte.py`): 1.554 de candidați în forma lui `candidati.jsonl` (cele 127 de
articole din hub cu pereche × `text_din` și primele 16 paragrafe × felurile om / loc / ce, plus 22 de candidați scriși de
noi × 3, `tests/aur/fapte/sintetice.json`): 873 de șiruri prin ajutoare, `fapte_din` pe fiecare candidat, titlurile
`alege_deoparte` și pasul `perechi` întreg pe trei variante (examen gol; examen de formă fără întrebări de examen; fără
titluri deoparte): **2.430 / 2.430 de rânduri identice**, inclusiv `perechi.jsonl` și `perechi_info.json` identice la octet
(1.530, 1.500 și 2.497 de perechi). Stricări de probă: `norm` fără lipirea miilor, `shuffle` în sensul celălalt, dialogul cu
`k % 2`, NFKD doar cu descompunerile canonice — **toate 4 pică**.

## 25. C3 fără examene: generatoarele și amestecul `formulari4` (runda a opta; `unelte/conversatie_chat.py`, din cod și măsurat)
Unealta (Kronos `c9c3aa4`): `pas_formulari4` (S131, `Random(1131)`, r2 × 3, `id` cu „6”) și `pas_formulari3` (S129,
`Random(1129)`, r2 × 2, „5”), corpul comun `_pas_amestec_s129`. Crate-ul: `pachet_kronos::formulari` (`pas_amestec`);
listele de la nivelul modulului (șabloanele S120 / S124 / S127, răspunsurile, semnele, prefixele, cotele, semințele) sunt
copiate neschimbate de `proba/tabel_formulari.py` în `src/formulari_date.rs`; listele din interiorul lui `sociale_s124`
sunt scrise în `formulari.rs` și dovedite de probă.
- **Examenele intră doar ca mulțimi** (`FiltruExamene`, nota centrului 23:39): formele de calcul de scos (`f_calc`, din
  `sabloane_calcule` + `FORMULARI_NOI`), întrebările sociale (`f_soc`, din perechile „social” + `EXAMEN_SOCIAL`), perechile
  de numere interzise (`interzise` + `interzise_examen`, gata făcute), apoi, pentru scurgeri: bucățile de 8 / 6 cuvinte
  ale întrebărilor de formulări, întrebările lor după `norm`, perechile lor (a, b, operația); `bucati_examen(examen_chat)`
  ∪ bucățile întrebărilor de calcule; întrebările de chat (a) / (b) după `norm`; întrebările de calcule cu litere mici și
  spațiile strânse; perechile de calcule; bucățile de 6 cuvinte din **toate** textele celor trei examene
  (`texte_din_json`). `FiltruExamene::din_examene` le face exact ca unealta, dar se rulează de Kronos, pe fișierele lui.
- **`formulare_fara_numere(q)`** = `norm(q)`, `_` → spațiu, fiecare șir de cifre → ` N `, spațiile strânse, `N` → `n`
  (după `norm` rămân doar `[a-z0-9_ ]`). Șabloanele au doar `{a}`, `{b}` (`{r}`, `{s}` la răspunsuri; `{E}` se înlocuiește
  la construire), deci `format` = înlocuire. `_unice` păstrează prima apariție a cheii: la calcule forma cu a = 3, b = 7,
  la sociale `norm`. S124 = vechile S120 + cadre × expresii (bucla pe expresii afară, pe cadre înăuntru) + cele în cuvinte;
  S127 = S124 + (cadrele S124 + cadrele noi) × expresiile noi + fiecare formulare nouă în cuvinte cu cele 5 prefixe
  (`_cu_prefix`: litera mică după prefix, în afară de `{…}` și de numele „Ana / Ion / Maria / Dan”).
- **Ordinea lui `Random`** (o singură dată): `perechi_calcule_s124` pe operații în ordinea cotelor (800 fiecare): la
  înmulțire lista celor 144 de perechi fără cele interzise, `shuffle`, apoi pe rând; la celelalte `numere_calcul` (plafonul
  20 / 100 / 1.000 după `k % 3`, `k` crește la fiecare încercare, și la cele interzise); pe pereche `choice` al
  șablonului, `random() < 0.7` **doar dacă** primul caracter nu e cifră (atunci `upper()` pe el), `choice` al răspunsului.
  Apoi `perechi_sociale_s124`: pe intenție (ordinea `SOCIAL_INTREBARI`) `shuffle` al întrebărilor și
  `max(câte, 15 × întrebările vechi)` perechi cu câte un `choice` al răspunsului; apoi 170 de lipituri salut + „ce faci”
  (patru `choice`). La sfârșit `shuffle` al tuturor rândurilor.
- **Ce se scoate:** perechile de chat (s116 fără `chat_social` + sociale noi), de calcule și rândurile r2 cu o scurgere
  (reuniunea celor trei reguli; `p["intrebare"]` și `p["raspuns"]` sunt cerute la fiecare pereche). Verificări care opresc
  pasul: „nu scrie in text” la începutul răspunsului (după `norm`), adunare + scădere + împărțire sub 2/3.
- **Fișierele:** `perechi_calcule.jsonl` (cheile `fel, tip, prompt, intrebare, raspuns, cheie, subiect, numere, id`),
  `perechi_sociale.jsonl` (`…, subiect, id`), `antrenare.jsonl` = `"\n".join(rânduri) + "\n"`, rândurile r2 neschimbate
  (octeții decodați, `str.splitlines()` al lui Python, fără cele goale după `strip()`), celelalte `json.dumps(ensure_ascii=False)`.
- **Ce nu face crate-ul:** `antrenare_info.json` (cere sumele examenelor și numărarea simbolurilor; tokenizerul e deja în
  crate, deci se poate adăuga) și verificarea finală pe tot fișierul (ar mai cere bucățile de 8 din toate textele
  examenelor); codul uneltei întoarce 1 dacă găsește scurgeri, după ce a scris fișierele.
**Proba** (`tests/formulari.rs`, `proba/valori_formulari.py`): pașii întregi ai uneltei, rulați pe o rădăcină temporară
cu s116 = pasul `perechi` pe candidații scriși de noi (153 de rânduri), r2 de formă (62 de rânduri, cu `\r\n`, un rând gol
și unul cu spații), tokenizerul W2 public, și în locul examenelor: (1) fișiere goale; (2) un filtru de probă făcut din
ieșirile generatorului (`tests/aur/formulari/filtru_proba.json`), cu `unelte.examen_calcule` / `examen_formulari` /
`EXAMEN_SOCIAL` înlocuite în memorie, ca să nu fie citite; (3) același filtru cu `formulari3`. Rezultat: listele de
șabloane identice (15 liste: S124 47 / 45 / 81 / 44, S127 341 / 334 / 129 / 284, 7 intenții sociale), formele pe 12 texte rare identice și cele trei fișiere
identice la octet pe toate trei variantele (20.620 / 20.538 / 20.484 de rânduri; scoase 8 + 3 + 10 și 8 + 4 + 10). 4
stricări de probă pică (`PREDICTIE.md`).

## 26. `antrenare_info.json` al lui C3 (runda a noua; `_pas_amestec_s129`, rândurile 1416–1457, Kronos `9850665`, din cod și măsurat)
- **Scris:** `json.dumps(info, ensure_ascii=False, indent=1)`, fără rând nou la sfârșit (`_scrie_json`, 269–271). Cheile, în
  ordine: `nota`, `sabloane_pe_operatie`, `sabloane_scoase_fiindca_sunt_in_examene`, `perechi_chat`, `din_care_sociale`,
  `ori_chat` (5), `perechi_calcule`, `pe_operatie` (`Counter` pe `tip`, în ordinea primei apariții), `fractie_adunare_scadere_impartire`,
  `ori_calcule` (4), `perechi_din_text`, `ori_din_text`, `perechi_total`, `simboluri` {`chat_o_data`, `calcule_o_data`,
  `din_text_o_data`, `chat_total` = chat × 5 + calcule × 4, `din_text_total` = r2 × ori}, `fractie_calcule_din_chat`,
  `fractie_chat_din_tot`, `scoase_pentru_scurgeri` {chat, calcule, r2}, `verificare_finala_pe_tot_fisierul`,
  `exemple_random_<1311 | 1291>` (`Random(s).sample(calc, 20)`, perechile întregi), `sha256` {antrenare, perechi_chat_s116,
  r2, examen_chat, examen_calcule, examen_formulari}, `secunde` (ceasul). Fracțiile: `round(a / b, 4)` (rotunjire exactă).
- **Simbolurile** (`numar_simboluri`, 551–555): pentru fiecare pereche, simbolurile lui `intrebarea(q, text)` (cu
  `"Text: " + text.strip() + "\n"` în față dacă are `text`) + ale lui `" " + raspuns.strip() + "\n<|endoftext|>\n"`, cu
  tokenizerul W2. r2 se numără după scoaterea scurgerilor, din rândurile citite.
- **Verificarea finală** (pe `antrenare.jsonl` citit înapoi): `bucati_de_6` / `bucati_de_8` (bucăți comune cu TOATE textele
  celor trei examene, în întrebare / răspuns / text), `examen_chat_si_calcule` (4 numărători din `scurgeri_calcule`, cu
  bucățile de 8 ale examenului de chat și ale întrebărilor de calcule separat), `examen_formulari` (4 din
  `scurgeri_formulari`), `nu_scrie_in_text_in_chat`. Dacă una nu e 0, unealta scrie fișierul și iese cu 1.
- **Crate-ul:** `formulari::antrenare_info` (+ `verificare_finala`, `numar_simboluri`); `FiltruExamene` are acum și
  `b8_chat`, `b8_calc`, `b8_toate`. Sumele examenelor (și ale s116 / r2) intră ca text: le calculează Kronos pe fișierele lui.
**Proba** (`tests/formulari.rs`, `proba/valori_formulari_info.py`): cele 3 variante ale rundei a opta → cele 3
`antrenare_info.json` **identice la octet din prima** (cu `secunde` luat din fișierul uneltei); plus verificarea finală pe
fișierul variantei „gol” față de filtrul de probă (numărători ne-nule: 110 / 63 / 21 / 0 / 16 / 8 / 30 / 58 / 24 / 4 / 0),
identică. Stricări: 3 din 4 pică; `round` naiv nu pică pe aceste 9 fracții (`round_python` e dovedit în `tests/amestec.rs`).

## 27. Bucata nouă de Wikipedia (runda a noua; `pachet_kronos::wiki_nou`, programul `wiki_nou`; regula noastră, WIKI-NOU.md §3)
- **Intrări:** `articole.jsonl` (`{"id", "title", "text"}` pe rând, în ordinea arhivei; textul deja desfăcut din wikitext),
  `w2_id_titlu.tsv` („id⇥titlu”), fișierele curățate W2 (amprentele lor), titlurile deoparte (unul pe rând), textele de
  ferit (text cu `<|endoftext|>` ca `texte_validare` — `split(SEPARATOR)`, `strip("\n")`, fără cele goale — sau JSON).
- **Ferestrele de ferit** = `scurgeri_examen.amprente(coduri(t), 50)`: `h = Σ (c + 1) · 1 000 003^(49−k)` mod 2⁶⁴ peste
  codurile Unicode (UTF-32), calculat glisant; mulțimea e un vector sortat, căutat binar.
- **Ieșiri:** `antrenare.txt`, `validare.txt` (`text\n<|endoftext|>\n`), `manifest.json` (indent 1, cheile în WIKI-NOU.md §3).
**Proba:** `tests/wiki_nou.rs` (`proba/bucata_wiki_nou.py`, `proba/valori_wiki_nou.py`): manifest identic la octet pe
161 de articole (153 din arhiva din 1 dec 2026 + 8 scrise de noi); ferestrele identice cu ale uneltei Kronos.

## 28. A doua noapte: `reordoneaza` / `verifica` (runda a unsprezecea; `unelte/pachet_os_a2.py`, Kronos `df6b791`, din cod și măsurat)
- **Ordinea nouă** = indicii vechi `prag … N−1` în ordinea lor, apoi `0 … prag−1` după `random.Random(samanta).shuffle`
  (Python 3.12: pentru `i` de la `len−1` la 1, `j = _randbelow(i+1)`, schimbă `i` cu `j`); `0 < prag < N`, altfel
  „pragul P trebuie să fie între 1 și N−1”. Fiecare fereastră (început `i64` + grupă `u8`) rămâne aceeași; antetul KFE1 și
  numele grupelor neschimbate. `pachet_kronos::a2::ordine_a2`.
- **Dosarul nou:** `ferestre.bin` (rescris), `index.json` și `FORMAT.md` (copiați octet cu octet), `start_f32.kgr` (startul
  dat, copiat neschimbat, sau cel vechi, dacă nu e dat), `reteta.json` = rețeta veche citită cu `json.loads`, cu `start` =
  obiectul de mai jos (pe locul vechi al cheii), `ordine` = textul „A2: întâi P…N−1, apoi restul (0…P−1) amestecat cu
  random.Random(S).shuffle; ferestrele din <cale>, neschimbate” (numerele cu punct la mii; `<cale>` relativă la depozitul
  Kronos, dacă pachetul e în el), `sha256` scos și pus la loc la sfârșit, peste celelalte fișiere în ordinea numelor;
  scrisă cu `indent=1`, `ensure_ascii=False`; `SHA256SUMS` peste toate (fără el), în ordinea numelor.
- **`start`** (doar cu `--start`): `fisier`, `din` (calea dată), `sha256_sursa`, `copiat_neschimbat`, `tensori`, `toti_f32`,
  `toti_finiti`, `marime` („n_straturi × n_emb” din cheile KGR1), `forma_ca_la`, `egal_cu_startul_din_windows: false`,
  `nota`. Startul e refuzat dacă: pachetul vechi are start și diferă una din cheile `arhitectura, fel, n_straturi, n_capete,
  n_emb, context, vocabular, cap_legat`, numele / forma / ordinea tensorilor, sau lipsește o cheie `kronos.*`; un tensor nu
  e F32 (Q8_0) sau are numere nefinite. **KGR1** (`pachet_kronos::kgr`): `KGR1`, `u32` 1, `u64` chei, `u64` tensori; cheie =
  text (`u64` + UTF-8) + `u32` fel (1 `i64`, 2 `f64`, 3 text); tensor = nume, `u32` dimensiuni, `u64`×d, `u32` fel (0 F32,
  1 Q8_0), `u64` loc; datele de la următorul multiplu de 32.
- **`verifica`**: raportul uneltei, cheie cu cheie (`sume`, `ferestre`, `prag`, `antet_la_fel`, `aceeasi_multime`,
  `coada_intai`, `ordinea_calculata`, `chei_schimbate_reteta`, `start`, `parti_pe_grupe`, `abateri_puncte`, `probleme`,
  `ok`); părțile pe grupe `round(100·c/n, 4)` și abaterile `round(a − b, 4)` cu rotunjirea lui Python (valoarea exactă, la
  jumătate spre par: `a2::round_py`); o abatere peste ±0,5 puncte e o problemă. Observat: pe pachete mici (sute de
  ferestre) abaterile trec mereu de 0,5 puncte, deci `ok` e fals și pe pachetul bun — e regula uneltei, gândită pentru
  milioane de ferestre.
- **Programul:** `cargo run --release --bin a2 -- reordoneaza|verifica …` (argumentele uneltei + `--radacina <clona Kronos>`
  pentru căile relative și `--randuri windows|linux`, implicit `windows` = `\r\n`, ca pachetele de azi).
**Proba:** `tests/a2.rs` (`proba/valori_a2.py`): 8 dosare × toate fișierele identice la octet (praguri 1, N/2, N−1, sămânță
mare și negativă, start nou peste start vechi, startul vechi păstrat, pachet în afara depozitului), 7 refuzuri cu același
mesaj, 13 rapoarte `verifica` identice la octet (pachetul bun cu / fără `--vazute`, 8 stricări), 2.871 de `round(x, 4)`.
Singura deosebire știută: la refuzul „altă formă”, Python scrie diferențele de formă în ordinea unei mulțimi (alta la fiecare
pornire); crate-ul le scrie în ordinea tensorilor.

## 29. Firele de discuții (runda a unsprezecea; `pachet_kronos::discutii`, programul `discutii`; regulile noastre, DISCUTII.md)
- **Intrare:** arhiva `.xml.bz2` (una sau mai multe `--arhiva`), paginile spațiului 4 cu titlul `Wikipedia:Oracol…` /
  `Wikipedia:Cafenea…`. **Ieșiri:** `fire.jsonl` (`id, pagina, titlu, an, intrebare, raspunsuri[{text, adancime,
  de_la_intrebator}]`), `perechi.jsonl` (cheile perechilor C2 / C3: `fel=discutie, tip, prompt, intrebare, raspuns,
  cheie=[], subiect, id` — forma citită de `unelte/s217_conversatie_pas.py`), `manifest.json` (indent 1).
**Proba:** `tests/discutii.rs` (6 cazuri scrise de mână; la cerere cele 5 fluxuri reale), DISCUTII.md §4.

## 30. Antrenarea tokenizerului în variantele reproductibile (runda a unsprezecea, Î14; `pachet_kronos::bpe`)
- `bpe::antreneaza(frecvente, marime, speciale, reguli)` = `antreneaza_din_frecvente(...).imbinari` (Kronos `df6b791`,
  `module/tokenizer_bpe.py` rândurile 278–329), cu bucățile atinse de o lipire parcurse în ordine crescătoare; generic pe
  `f64` (varianta a) și `i64` (varianta b). Regulile `gpt2` / `ws` (1.100 de lipiri fixe ale numerelor, bucățile doar din
  cifre ies) / `cod` (22 de lipiri fixe ale spațiilor și tab-urilor, care nu se mai învață; bucățile doar din spații sau
  doar din tab-uri ies).
**Proba:** `tests/bpe.rs` (`proba/valori_bpe.py`): 560 / 560 de liste de lipiri identice (sumele SHA-256), pe 280 de
tabele refăcute în Rust cu același generator (`Random(1411)`); funcția Kronos neschimbată dă alte lipiri pe 13 din cele
280 de tabele reale (ordinea `set`-ului) și pe 0 din cele 280 întregi.

## 31. Memoria numărată din pachet: `numara_pachet` (runda a douăsprezecea; `unelte/a2_memoria_numarata.py`, S229, Kronos `89cabc4`, din cod și măsurat)
- **Ce se numără (din `numara`, rândurile cu `g0` / `g`; „sigur”, urmărit de două ori și probat):** fereastra văzută care începe
  la `s` cuprinde `s … s + L − 1`, cu `L = context + K` din antetul lui `ferestre.bin` (516 la nopți; implicitul `--lungime 516`
  al uneltei). Unigrama de la p: o dată pentru fiecare fereastră cu `p − L < s ≤ p`. Perechea (contextul `p − k … p − 1`,
  următorul p), k = 1 … 4: o dată pentru fiecare fereastră cu `p − L < s ≤ p − k` (toată perechea înăuntru). Ferestrele „văzute” =
  primele `--vazute` din `ferestre.bin` (ordinea tragerilor = ordinea pașilor: `vazute = pași × adunare × lot`).
- **Marginea S229:** `numara` începe de la `max(a, start + 13)`, deci pozițiile **p < 13 ale întregului șir** nu se numără deloc
  (nici unigrama); testul lui Kronos o scade și el („margine”). La noi: implicit se numără tot; `--margine-s229` o reproduce.
  Pe pachetul de 360 de ferestre: 22 de vederi din 7.200; pe pachetul mare, neglijabil.
- **Nu e aceeași netezire ca la `e25-memoria`:** S229 are la nivelul 0 `(c(w) + 1) / (N + V)`, `numarari` are
  `(uni[y] + α/V) / (N + α)`. Numărările sunt aceleași; prezicerile diferă la contextele necunoscute (de știut când se compară
  câștigul lui Kronos cu SIM-T). Nu schimb nimic: e doar de notat.
- **Ieșirea:** felii `MEMFELv1` (formatul lui `e25-memoria`, `echipa-25/e25-memoria/FORMAT.md` „Feliile”), una pe bucată de
  `--pozitii-felie` poziții ale șirului, + `manifest.json`. **Singura citire nouă:** `a` / `b` din antetul feliei sunt în
  **vederi** (suma unigramelor de dinainte / până la capătul feliei), nu în poziții; așa `numarari::uneste` (felii la rând de
  la 0, suma unigramelor = ultimul `b`) le primește neschimbat. Pozițiile șirului fiecărei felii sunt în manifest. `N` din
  tabelul unit = numărul de vederi (1,45 miliarde la S225), nu de simboluri.
- **Memoria:** pe felie ~42 de octeți pe poziție (numărătorile începuturilor 8, înregistrările unui nivel 16, felia scrisă
  19–26, simbolurile 2) + 8 octeți pe fereastră; nu se citește tot șirul, ci doar bucata feliei (și K simboluri dinainte).
- **Probe** (`tests/numara.rs`): (1a) pe 6 pachete făcute de unealta Kronos (360 / 312 / 180 de ferestre, L = 17 / 20 / 22),
  toate numărările identice cu `numara` neschimbată (cu toate contextele cerute; `proba/valori_numara.py` →
  `tests/aur/numara/valori.json`), pe felii de 1, 13, 400 și 100.000 de poziții; (1b) feliile (1, 7, 64, 500, 2^20 de poziții)
  unite cu `numarari::uneste` = fișierul `MEMNUMv2` al numărării simple fereastră cu fereastră, la octet, cu și fără margine,
  cu și fără tăieri; o felie stricată e refuzată (`verifica_felie`).

## 32. Lista id ⇥ titlu a W2 fără Python: `parquet` + `w2_id_titlu` (runda a douăsprezecea; specificația publică Apache Parquet)
- **De ce:** `wiki_nou` cere `--w2-id-titlu` (regulile 1–2 din WIKI-NOU.md §3), iar pe TUF lipsea (Laboratorul, `laborator-tuf/wiki-nou/desface-20261201.md`);
  până acum îl scoteam cu pyarrow. Acum: `cargo run --release --bin w2_id_titlu -- train-00000-of-00002.parquet train-00001-of-00002.parquet > w2_id_titlu.tsv`.
- **Cititorul** (`pachet_kronos::parquet`, `no_std + alloc`, scris după „File Format”, „Encodings”, `parquet.thrift`, protocolul
  Thrift compact și „format_description.txt” al lui Snappy): coada `PAR1` + lungimea + `FileMetaData`; schema (frunzele de sub
  rădăcină, BYTE_ARRAY, `optional` / `required`); pe fiecare grup de rânduri coloana după `path_in_schema`, de la
  `dictionary_page_offset` (sau `data_page_offset`); paginile: dicționar (PLAIN), date v1 (nivelurile cu lungimea pe 4 octeți
  în fața lor, în partea arhivată) și v2 (nivelurile nearhivate, apoi valorile); valorile PLAIN sau RLE_DICTIONARY /
  PLAIN_DICTIONARY (octetul lățimii, apoi RLE / bit-packed); Snappy sau nimic. Refuză cu mesaj: alte arhivări, coloane
  repetate, alte tipuri, **valori lipsă** (nu scrie „None” ca Python: se oprește).
- **Rândul:** `id\ttitlu\n`, în ordinea fișierelor și a rândurilor; un tab / rând nou într-un câmp oprește programul.
- **Proba** (`tests/parquet.rs`, PREDICTIE.md (2′)): pe cele două fișiere publice (`3caae45c…`, `c8ee8de1…`) **identic la octet
  cu pyarrow din prima**: 442.389 de rânduri, 11.801.874 de octeți, SHA-256 `e8d226b4e32cd75b5eb7c3995b5593cfb08c6f3baaa158f7260ee5f43325e31c`,
  2,5 s; plus 5 fișiere mici scrise de pyarrow 27.0.0 (Snappy + dicționar, fără arhivare + PLAIN, pagini v2, pagini mici și
  5 grupuri, `required`) identice, cel cu o valoare lipsă refuzat, vectori Snappy / RLE / Thrift scriși de mână.

## 33. Tabelul tăiat direct din pachet: `numara_pachet --taiat` (runda a treisprezecea; `pachet_kronos::numara_taiat`; formatul `MEMNUMv2` al lui e25-memoria)
- **Ce iese:** `tabel.memnum2`, exact fișierul `MEMNUMv2` pe care îl dă `numarari::uneste(<felii>, <taieri>)` peste feliile §31
  (aceeași numărare a vederilor, aceeași margine, aceleași tăieri), + `manifest.json` (regula, intervalele, intrările,
  contextele și perechile pe nivel, octeții, sumele, RAM și disc de vârf, secundele). Regula: `-` sau `sL`, `pK`, `t`
  despărțite de virgulă (ca la unealta lui e25-memoria; `s3,t` = a34 + b, `s2,t` = a234 + b).
- **De ce se poate fără felii („sigur”, urmărit de două ori și probat):** cheia întoarsă are în biții de sus simbolul cel mai nou
  al contextului, s[p − 1]; părintele (cheia >> 16) și copiii au același simbol cel mai nou. Pe un interval [a, b) al lui
  s[p − 1] sunt deci toate intrările contextelor lui, din tot pachetul: totalul folosit de „văzut o dată” e cel întreg, iar
  `fii` se leagă în interval. Intervalele la rând = ordinea fișierului. Copilul păstrat are mereu părintele păstrat (totalul
  copilului ≤ totalul părintelui), ca în `uneste`.
- **Pașii:** (1) o trecere peste șir: unigramele (vederile fiecărei poziții, p ≥ margine) și, pe fiecare simbol c, câte intrări
  (p, k) cu s[p − 1] = c și cel puțin o fereastră care cuprinde perechea; (2) intervale de simboluri la rând cu cel mult
  `--ram-mb` × 2^20 / 16 intrări (un simbol mai mare stă singur); (3) pe interval: o trecere care ia intrările lui
  `(cheie << 64 | următorul << 32 | vederi)`, sortare, adunarea celor egale, tăierea pe context (aceeași regulă și ordine ca
  FORMAT.md-ul lui e25-memoria), cele 6 tablouri pe nivel scrise în ordine în fișiere temporare; `start[0] = 0` la început,
  ultimul `fii` la sfârșit; (4) lipirea: antet + `uni` + tablourile cu completarea la 8, SHA-256 din mers, temporarele șterse
  pe rând.
- **Memoria:** 16 octeți × intrările celui mai mare interval + ~60 MB; **discul:** tabelul × ~1,11. Nimic nu ține tabelul în RAM.
- **Steagul `masa`** (bitul 4, adăugat de e25-memoria pe 24 dec la 12:40, „c reparat”; regula `m`): `tot` = totalul tuturor
  urmărilor de dinaintea tăierii „primele” (pe trepte, dacă e cazul). Luat din FORMAT.md-ul lor în aceeași zi; probat la fel
  (`p8,m`, `s3,p4,t,m`, `m`).
- **Probe** (`tests/numara_taiat.rs`): identic la octet cu `numarari::uneste` peste feliile lui `numara` pe cele 6 pachete ale
  uneltei Kronos (×2 margini × 9 tăieri × 4 bugete: un interval … câte un simbol pe interval) și pe șiruri sintetice (V = 12,
  K = 1 … 4); treptele și codul lor = `numarari::v2`; programul pe disc (buget 1 MB) = unirea feliilor. Măsura: `MASURA-NUMARA.md`.

## 34. E bun pachetul de pus pe stick pentru o noapte? `verifica_noapte` (runda a treisprezecea; `pachet_kronos::noapte`)
`cargo run --release --bin verifica_noapte -- <dosar> [--minute 304] [--forma 12x768]` — doar citire; pe ecran câte un rând
`bun` pe verificare și câte un rând `REFUZ` pe problemă, apoi `BUN: …` (cod 0) sau `REFUZAT: n motive` (cod 1).
- **Fișierele:** cele 5 ale nopții (`FORMAT.md`, `ferestre.bin`, `reteta.json`, `start_f32.kgr`, `index.json`, ca la S225 /
  S230) în dosar și în `SHA256SUMS`; `SHA256SUMS` (rândurile ca la `sha256sum`, „  ” sau „ *”, nume simple, fără repetări,
  ca `antrenare pachet` al OS-ului) acoperă **toate** fișierele dosarului, nimic în plus, fiecare sumă = cea socotită; fără
  subdosare. O bucată de șir pusă lângă (ca `bucata_00027.bin`) trebuie să fie și în `SHA256SUMS`, și cu suma din `index.json`.
- **`index.json` ↔ `ferestre.bin`:** indexul nu e parțial, bucățile la rând și însumate = `simboluri_total`; KFE1 se citește;
  fiecare fereastră are început ≥ 0 și început + context + K ≤ `simboluri_total`; grupele < G sau 255.
- **`reteta.json`:** `comanda_windows` (ce citește OS-ul) = comanda refăcută din `argumente` (`reteta::argv_din`, §12), fără
  `\`; `setari_model` = cea din `argumente`; `faze.buget_secunde` = minute × 60, `bucati_secunde` = minute_bucati × 60
  (rețeta 1), `k_bucata`, lungimile ferestrelor (context + K, context + 1); antetul KFE1 = rețeta (adunare, lot, context, K:
  `check_windows` al OS-ului); `ferestre` (`fisier`, `pasi`, `ferestre`, `pe_grupe` numărate în `ferestre.bin` — ferestrele cu
  grupa 255, trase uniform, nu intră în nicio grupă); `sha256` din rețetă = sumele fișierelor; `sir` (la S219 și urmașii lui)
  = `index.json`. `--minute M` și `--forma LxE` (12 × 768, 16 × 768) sunt așteptările nopții: rețeta trebuie să le aibă.
- **Startul:** KGR1, `arhitectura` = `kronos_gpt`, `fel` = `f32`, cheile cerute de OS (`sursa`, `kronos.setari`,
  `kronos.vocabular`, `kronos.ordine`), forma = rețeta (`check_arch`); tensorii exact ai modelului `_GPT` (`emb_token`,
  `emb_pozitie`, 12 pe strat, `ln`), F32, la rând; **mărimea = antetul + 4 × parametrii**, cu parametrii =
  V·E + ctx·E + L·(12E² + 13E) + 2E (probat pe `integrare/kronos/vectori/mic_f32.kgr`: 551.808). La 12 × 768 (V 16.384,
  context 512): 98.032.128 de parametri = 392.128.512 octeți fără antet (K-C1 are 392.361.792, deci un antet de 233.280 = 32 × 7.290);
  la 16 × 768: 126.383.616 de parametri = 505.534.464 octeți fără antet. Numerele nefinite din start se numără din mers: 0.
- **Adus la zi în runda a paisprezecea** (după `echipa-25/e25-revizie-motor/VERIFICA-NOAPTE.md`, rândurile din paranteză):
  `--start <sha>` / `--ferestre <sha>` = perechea hotărâtă (suma întreagă sau primele ≥ 8 cifre; r. 29); `--pasi N` = pașii
  rândului, lista trebuie să aibă cel puțin atâția (r. 19); `--vocabular V`, **implicit 16.384** (al plăcii; `0` = nu se cere; r. 24);
  `comanda_windows` citită **cu regulile OS-ului** (`noapte::comanda_os`, după `KronosArgs::from_command` din Cyber-GPU, citit:
  cuvintele despărțite de spații, opțiunile cunoscute, cele ignorate, `--amestec-2` / `--minut-schimb` refuzate, orice alt cuvânt
  refuzat, `--reteta` obligatoriu, rețeta 1 cu K ≥ 2 și minute pe bucăți > 0, mărimile > 0) și comparată cu `argumente` (r. 14);
  faza pe bucăți a nopții: rețeta 1, K de la 2 la 4 care împarte contextul (r. 17; ca `antrenare_ferestre.rs`). **Atenționări**
  (rândul `ATENȚIE`, nu schimbă codul 0): forma rețetei ≠ 12 × 768 („OS-ul de azi pornește din pachet doar 12 × 768”, r. 23,
  până la L2) și K ≠ 4 („un rând cu `--rata-kronos` cere K = 4”). Rândurile 9, 18, 20, 30–32 rămân ale OS-ului / ale omului.
  Probe noi: 7 stricări (amestec cu spațiu, `--amestec-2`, rețeta 0, vocabularul plăcii pe un start de 64, start / ferestre
  nehotărâte, pași prea puțini) + perechea hotărâtă primită (întreagă și pe 8 cifre) + ATENȚIA la 2 × 32.
- **Ce nu verifică:** conținutul lui `FORMAT.md` (diferă de la o unealtă la alta: S219 are alt text), modelul ca model
  (doar forma și finitudinea), bucățile șirului care nu stau în dosar (sunt pe disc, în dosarul de date).
- **Probe** (`tests/noapte.rs`): un pachet bun (dosarul `a2/jumatate` al uneltei Kronos, cu rețeta mutată pe 2 × 32 ca unealta
  și un start de forma aceea) trece, și cu sumele „ *”; 18 pachete stricate fiecare într-un fel (un octet schimbat, un fișier
  în plus, start nesumat, fără `index.json`, o fereastră care iese din șir, alt lot, comanda schimbată, alte minute, altă formă
  cerută, start de altă formă / tăiat / mai lung / cu NaN, `pe_grupe` greșit, bugetul din `faze`, un subdosar, un rând stricat
  în `SHA256SUMS`, index parțial) sunt refuzate cu rândul așteptat și codul 1. Pe pachetele vechi ale probelor de aur, unealta
  spune ce le lipsește pentru o noapte (startul, indexul, `caz.txt` în plus) și nimic altceva.

## 35. Veriga C4 a conversației: `c4` (runda a treisprezecea; `unelte/s217_conversatie_pas.py curata`, Kronos `7f95261`, din cod și măsurat)
- **Intrările** (căile uneltei, din rădăcina depozitului): `lucru/conversatie_chat6/antrenare.jsonl` (sursa, C3),
  `docs/conversatie/ec1/conv_tinut_deoparte.jsonl` (**exact 1.500** de rânduri), `docs/conversatie/examen_chat.json`,
  `examen_calcule.json`, `examen_formulari.json` (contează `perechi`: toate textele, în adâncime), `lucru/romana_raspunsuri/ascuns.jsonl`
  (R1: `intrebare`; restul textelor doar pentru numărul informativ), `date/conversatie/surse_excluse.txt` (numele fișierelor din
  `date/conversatie/`, câte unul pe rând), `date/ws/bpe_16384.json`. Rândurile: `str.splitlines()` din Python (și U+2028,
  U+2029, `\x85`, `\v`, `\f`, `\x1c`–`\x1e`), cele goale după `strip()` sărite.
- **Scoaterea** („sigur”, urmărit de două ori și probat): cheia = (`prompt`, `raspuns.strip()`); motivul se hotărăște o dată pe
  cheie, la prima ei apariție, în ordinea: rândul JSON identic cu unul din cele 1.500; aceeași cheie; textul
  `prompt + " " + raspuns.strip() + "\n<|endoftext|>\n"` conține `prompt + " " + raspuns.strip()` al uneia din cele 1.500;
  o bucată de 6 cuvinte (`bucati`, `normalizat`: litere mici, NFKD fără semne, doar `[a-z0-9 ]`) din `intrebare` / `raspuns` /
  `text` comună cu bucățile unui examen (primul examen găsit, în ordinea de mai sus, dă numele motivului); comună cu întrebările
  R1; `intrebare` / `raspuns` / `text` fără spațiile de la capete = un text de ≥ 20 de litere (puncte de cod) al unei surse
  excluse; „qwen” în rândul JSON brut, cu litere mici. Un rând identic cu unul din cele 1.500 e „copie identică” oricum.
- **Căutarea pe text** (înainte de simboluri): rânduri păstrate identice cu cele 1.500, chei identice, și
  `prompt + " " + raspuns.strip()` al celor 1.500 căutat în **lipitura tuturor textelor păstrate** (deci și peste granițe); orice
  găsit = oprire, cod 1, nimic scris.
- **Simbolurile:** textele păstrate în ordine (cu repetările), fiecare text unic codificat o dată; int16 (vocabularul ≤ 32.768).
- **Proba:** LANT-DATE.md §10, `tests/c4.rs`.

## 36. Tipul „personaj” al lui `extrage` (runda a treisprezecea; `unelte/conversatie_tipuri.py` 306–313, Kronos `7f95261`, din cod și măsurat)
- Doar pentru `tip_subiect` = „om”, pe textul fără paranteze (`fara`): (1) `_ROL_FILM` („rolul / personajul <Nume> din / în
  [filmul …] „<titlu>”” sau <titlu> cu literă mare până la `,.;(` / „ și ” / „ pentru ” / „ alături ” / „ unde ” / capăt):
  titlul = grupul 2, altfel 3, fără spațiile de la capete și fără cuvintele mici de la sfârșit (`(?: (?:de|din|la|…))+$`);
  primit dacă nu e gol, nu e în x și x nu e în el → `{cheie: nume, raspuns: "nume.", fel: "film", y: titlu}`; (2) altfel
  `_ROL_CUNOSCUT` („cunoscut / cunoscută (mai ales / în special) pentru / prin rolul <Nume>”) → `fel: "cunoscut"`, `c` = primul
  cuvânt. Apoi paza comună a lui `extrage` (cheia ≥ 2 litere, în text, nu în x, x nu în ea). Tiparele sunt date din unealtă
  (`proba/tabel_fapte.py` → `fapte_date.rs`, trei rânduri noi la sfârșit; celelalte 39 neschimbate la octet).
- `Fapte::extrage_json(tip, text, x, tip_subiect, verb)`: rezultatul ca dicționarul uneltei (pentru orice tip).
- **Proba** (`tests/personaj.rs`, `proba/valori_personaj.py`): 180 de cazuri din 65.875 de articole Wikipedia RO (cele 111 fluxuri
  ale măsurii + următorii 100 MB ai arhivei din 1 dec 2026), textul tăiat la 2.000 de litere: toate cele 30 cu rezultat
  (24 „film”, 6 „cunoscut”) și 150 fără, identice cu unealta; cu `tip_subiect` „ce”, toate None.

## 37. Pachetul unei nopți din două dosare: `aduna_pachet` (runda a paisprezecea; `pachet_kronos::aduna`)
`cargo run --release --bin aduna_pachet -- <dosar_vechi> <dosar_nou> <iesire> [--minute 304] [--forma 16x768]` (forma
implicită: 16 × 768, a brațului B). Pentru S232: vechiul = `S230_A2_v1_t304`, noul = cele 3 fișiere ale lui Kronos.
- **Ce intră:** exact fișierele din `SHA256SUMS` al dosarului **nou**, plus el însuși. Un fișier se ia din dosarul nou dacă e
  acolo, altfel din cel vechi. Dosarul nou trebuie să aibă `SHA256SUMS`, `reteta.json`, `start_f32.kgr` (altfel s-ar lua pe
  tăcute rețeta / startul vechi), nu are subdosare și nu are fișiere nelistate. Fișierele vechi care nu intră rămân neatinse.
- **Sumele:** fiecare fișier ales are suma cerută de `SHA256SUMS` cel nou; pentru cele luate din dosarul vechi, și suma din
  `SHA256SUMS` al dosarului vechi (dacă le listează) — altfel „dosarul vechi e stricat”.
- **Ordinea:** (1) planul, (2) toate verificările lui `verifica_noapte` (§34) pe pachetul „închipuit”, citit din cele două
  dosare, (3) abia apoi copia: ieșirea e un dosar nou sau gol, care nu e (și nu stă în) dosarele de intrare; fiecare fișier
  se scrie ca `<nume>.incomplet` cu `create_new`, se recitește, i se compară suma și primește numele adevărat (fără să scrie
  peste ceva); (4) dosarul scris e judecat încă o dată de pe disc și comparat fișier cu fișier cu planul. Cod 0 = BUN, 1 = REFUZAT.
  La un refuz în (1) sau (2) nu se scrie nimic; nimic nu se șterge niciodată.
- **Probe** (`tests/aduna.rs`): vechiul = pachetul bun al lui §34 (2 × 32), „B” = același cu rețeta pe 3 × 32 și start de
  forma aceea, noul = cele 3 fișiere ale lui B. 3 perechi bune → cele 6 fișiere identice la octet cu pachetul întreg al lui B
  (și trec `verifica_noapte`); a doua rulare în aceeași ieșire e refuzată. 16 perechi stricate (noul fără start / rețetă /
  sume, `SHA256SUMS` doar cu fișierele lui Kronos, ferestre vechi altele / stricate, vechiul fără `index.json`, `Thumbs.db` în
  plus, subdosar, start nou stricat, rețeta veche lângă startul nou, forma implicită 16 × 768, ieșire nevidă, ieșire în dosarul
  vechi, același dosar dat de două ori, rând stricat în sume): refuzate cu rândul așteptat, cod 1, intrările și ieșirea neschimbate.

## 38. Cititorul Parquet întregit: DELTA, GZIP, ZSTD (runda a paisprezecea; `pachet_kronos::parquet`, `inflate`, `zstd`)
După `echipa-25/e25-note/PARQUET-PENTRU-PACHETE.md`, în ordinea cerută:
- **Valorile** `DELTA_LENGTH_BYTE_ARRAY` (6) și `DELTA_BYTE_ARRAY` (7), cu `DELTA_BINARY_PACKED` (5) sub ele (`parquet::delta_binar`,
  `delta_lungimi`, `delta_prefix`; sumele „wrapping”, mini-blocurile goale de la capăt fără date, prefixul ≤ valoarea dinainte).
- **GZIP** (2): `inflate::zlib_sau_gzip` — Flate-ul lui e25-note (copiat întocmai, proveniența în `PROVENIENTA.md`) + gzip RFC 1952
  scris de noi (membri lipiți, FEXTRA / FNAME / FCOMMENT / FHCRC, CRC-32 și ISIZE verificate, strict); zlib primit și el.
- **ZSTD** (6): `zstd::desface`, doar desfacerea, după RFC 8878: cadre + cadre de sărit, blocuri Raw / RLE / Compressed,
  literale Raw / RLE / Huffman (1 / 4 fluxuri, greutăți directe sau FSE, Treeless), secvențe (FSE predefinit / RLE / dat /
  reluat), offseturi repetate, XXH64. Fără dicționare (refuz). Strict: tăiat, biți rămași, offset dinaintea începutului = eroare.
- **BROTLI (4), LZ4 (5, 7), LZO (3):** refuzate cu numele lor. **Niciun fișier din lanțul nostru nu le cere** (citit din cozile
  fișierelor publice cu `examples/arhivari_parquet.rs`, doar metadatele, 24 dec):

| fișierul (sursa lanțului, `unelte/descarca_date_ws.py`) | arhivarea | codările |
|---|---|---|
| `wikimedia/wikipedia` `20231101.ro/train-0000{0,1}-of-00002` (W2) | SNAPPY | RLE_DICTIONARY, PLAIN, RLE |
| `wikimedia/wikisource` `20231201.ro/train-00000-of-00001` | SNAPPY | RLE_DICTIONARY, PLAIN, RLE |
| `HuggingFaceFW/fineweb-2` `data/ron_Latn/train/000_0000{0,1,2}` (4,8 GB fiecare, ~3.150 de grupuri) | **ZSTD** (toate coloanele) | PLAIN, RLE, RLE_DICTIONARY |
| `klusai/ds-tf3-ro-3m` `data/train-00000-of-00010` (fabule) | SNAPPY | PLAIN, RLE, RLE_DICTIONARY |
| `bigcode/self-oss-instruct-sc2-exec-filter-50k` `data/train-00000-of-00001` | SNAPPY | PLAIN, RLE, RLE_DICTIONARY |
| `bigcode/the-stack-dedup` `data/python/data-0000{0,1,2}-of-00144` | necitit: setul cere autentificare (401) | — |

  Deci **ZSTD era cel care lipsea de fapt** (FineWeb-2 = cea mai mare sursă de română); DELTA nu apare azi în lanț (rămâne pentru
  `scurgeri --antrenare`, unde poate intra orice fișier). `OpenAssistant/oasst2` vine ca `.jsonl.gz`: tot gzip.
- **Fișierele mari fără să le aducem întregi:** `parquet::Octeti` / `Rar` (bucăți de fișier) + `coloana_text_din(meta, sursa,
  coloana, grupuri)`; `examples/parquet_rar.rs` + `proba/parquet_rar.py` (pyarrow pe aceleași bucăți).
- **Probe:** `tests/parquet.rs` (11 fișiere pyarrow 27.0.0 noi × `id` / `title` / `text` = `asteptat_r14.tsv`; DELTA scris de
  mână + 4 stricate; gzip al sistemului la −1 / −6 / −9, cu nume, 3 membri, tăieturi, CRC; BROTLI / LZ4 refuzate), `tests/zstd.rs`
  (14 cadre zstd 1.6.0: niveluri −5 … 22, fără mărime, cu sumă, RLE, aleator, flux golit pe 40 de blocuri, 2 cadre + 1 de sărit;
  tăieturile = eroare; octeți schimbați = fără panică, iar cu sumă fără alt text). **Pe fișierul adevărat (MĂSURAT):** FineWeb-2
  `000_00000.parquet`, grupurile 0, 1, 1500, 3142: `text` 4.000 de valori / 16.710.956 octeți, SHA-256 (lungime u32 LE + octeți)
  `4141ae97dc57ece6…`, `url` 304.243 octeți `91a2f07380c302b7…` — **la fel ca pyarrow**; 0,40 s pentru `text` (~41 MB/s pe un fir).
  Și pe un fișier **întreg**: FineWeb-2 `ron_Latn/test/000_00000.parquet` (75.137.198 octeți, SHA-256 `60401c344d627f03…`, cel
  numit de e25-integrator; 46 de grupuri, toate coloanele ZSTD), `examples/parquet_tot.rs` față de `proba/parquet_tot.py`: `text`
  45.783 de valori / 159.852.183 octeți `8116ce54fc06dd46…`, `url` `6c02fc4526527f93…`, `id` `cc2f1d5d8b251ea6…`, `dump`
  `71afdd5beb9cdc24…` — **toate patru la fel ca pyarrow**; `text` în 2,14 s (~75 MB/s, tot fișierul în memorie).
  SOCOTIT: un fișier FineWeb-2 întreg (~3.143 de grupuri × ~4,2 MB de text) ≈ 13 GB de text ≈ 5–6 minute pe un fir. Azi
  `coloana_text` ține tot fișierul în memorie; pentru 4,8 GB trebuie citit pe grupuri (`coloana_text_din` cu `Rar`), de legat.
