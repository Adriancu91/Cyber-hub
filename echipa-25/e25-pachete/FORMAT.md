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
| `reteta.json` | setările rulării + sumele (§5) | nu încă (§7, Î4) |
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

## 5. `reteta.json` (din cod; crate-ul nu-l scrie încă)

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
- **Î4 — `reteta.json` fără Windows.** Azi rețeta se ia dintr-o rulare din Windows (`--din-rulare`). O rulare pregătită
  direct în OS n-are de unde. Cine hotărăște ce conține atunci (centrul / Kronos)? Până atunci crate-ul face doar ferestrele.
- **Î5 — `start_f32.kgr`.** Încorporările se trag cu generatorul plăcii (CUDA): nu se poate repeta pe procesor. Rămâne
  pe Windows sau se copiază din pachetul vechi (cum face `pachet_os_amestec.py`).
- **Î6 — rândurile `\r\n`.** Pachetele noi făcute în OS: `\r\n` (aceleași sume ca până acum) sau `\n`? Crate-ul face
  implicit cum ceri; cititorul crate-ului primește ambele.
- **Î7 — `pachet_os_amestec.py` (S219).** A doua unealtă (șirul unic W2 + conversație, a 8-a grupă `conversatie`, alegerea
  cu `random.Random(samanta).sample` din Python) nu e acoperită aici; ar cere și generatorul lui Python.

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
