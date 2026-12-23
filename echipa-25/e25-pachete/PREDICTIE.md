# PREDICTIE — e25-pachete (scrisă înainte de probe, 23 dec 2026 17:2x)

## Proba de aur (pasul 3)
Ce rulez: `unelte/pachet_os.py` din `Adriancu91/cyberspace` (neschimbat), pe procesor, PyTorch 2.14.1+cpu (versiunea din
`requirements.txt` al lui Kronos, fără CUDA), cu `--fara-start --fara-sume-date`, pe o rulare și o hartă mici făcute de mine
(dosare de probă: `rezultat.json` + `harta`). Apoi crate-ul `pachet_kronos` cu aceiași parametri.

Ce cred că iese:
- `ferestre.bin`: **identic la octet**, atât la tragerea uniformă (fără `--amestec`, `torch.randint`) cât și cu amestec
  (`torch.multinomial` cu înlocuire + `torch.rand` float64). Cel mai mare risc: `multinomial` (felul exact în care PyTorch
  face suma cumulată și căutarea); al doilea: `randint` la intervale ≥ 2^32 (două trageri de 32 de biți).
- `FORMAT.md`: identic (e un text fix în unealtă).
- `SHA256SUMS`: rândurile pentru `ferestre.bin` și `FORMAT.md` identice; `reteta.json` NU îl fac identic în această
  sesiune (depinde de felul în care Python scrie JSON și de multe setări ale rulării) — dacă iese, e un bonus.
- Lot = 1 cu amestec: cred că PyTorch folosește alt drum (`multinomial` cu o singură tragere) și crate-ul îl refuză.

Prag (nu se schimbă): proba trece doar dacă SHA-256 al `ferestre.bin` din crate = cel din unealta Python, pe toate
cazurile de probă. Orice diferență = proba a căzut (se scrie ca atare).

## Rezultatul (scris după probă, 17:1x)
- `ferestre.bin`: identic la octet în toate cele 7 cazuri (5 păstrate întregi, 2 lungi doar ca SHA-256). Ca în predicție.
- `FORMAT.md`: identic; în plus s-a văzut că pachetele reale au rânduri `\r\n` (Windows) — nu prezisesem asta.
- `SHA256SUMS`: identic (din aceleași 3 fișiere, cu `reteta.json` al unealtei). `reteta.json` nu e făcut de crate (ca în predicție).
- Pragul `randint` e 2^28, nu 2^32 cum credeam la început (măsurat înainte de proba de aur, pe valorile din generator).
- Lot 1 cu amestec: alt drum în PyTorch (108 / 200 de semințe diferă), refuzat. Ca în predicție.

## Pasul 4 (tokenizerul) — notă de cinste
Predicția pentru tokenizer **n-am scris-o înainte** de probă (greșeala mea față de REGULI §3). Proba a ieșit: 1.539 / 1.539
texte identice cu `module/tokenizer_bpe.py`, clasele Unicode identice cu Python 3.12. Pragul „identic” n-a fost schimbat.

---
# PREDICTIE — pașii 6–8 (a doua sesiune, scrisă înainte de cod și de probe, 23 dec 2026 18:2x)

Ce rulez: din `Adriancu91/cyberspace` (neschimbate) `unelte/date_bucati.py scrie`, `unelte/pachet_os.py` și
`unelte/pachet_os_amestec.py sir` + `pachet`, pe procesor, Python 3.12.3 + PyTorch 2.14.1+cpu, pe intrări mici făcute de
mine (un text mic al proiectului → tokenizer → șir). Apoi crate-ul cu aceleași intrări.

**Pragul (nu se schimbă):** un fișier trece doar dacă SHA-256 al lui din crate = cel din unealta Python, pe toate cazurile.

- **Pasul 6 (`bucata_NNNNN.bin` + `index.json`):** bucățile identice (sunt doar octeții little-endian). `index.json`
  identic **numai dacă primesc de la unealtă câmpurile care țin de mașină și de ceas** (`scris_la`, `secunde`,
  `ram_varf_mb`, `sursa.octeti` = mărimea fișierului `.pt`): acestea nu se pot reface din simboluri, oricine le-ar scrie.
  Risc: felul în care Python scrie numerele reale (`repr`) și textele (`ensure_ascii=False`).
- **Pasul 7 (amestecul S219):** generatorul lui Python (`random.Random(samanta)`: MT19937 cu `init_by_array`,
  `getrandbits`, `_randbelow`, cele două drumuri din `sample`) cred că se poate reface **exact** în Rust: `ferestre.bin`
  identic. Cel mai mare risc: alegerea drumului din `sample` (se socotește cu logaritm în virgulă mobilă); apoi
  `index.json` (copiat), `reteta.json` (rescris din cea veche: ordinea cheilor, `%g` din `f"{procent:g}"`).
- **Pasul 8 (`reteta.json`):** identic în toate cazurile, cu `--fara-start` (fără placă nu există `start_f32.kgr`) și
  cu / fără `--fara-sume-date`. Risc: ordinea cheilor din `argumente` (ordinea parserului), `comanda_windows` (`str` pe
  numere reale), `Path.as_posix`, `math.ceil(1.3 × pași)`.
- **Linia de sosire (text mic → pachet întreg):** cred că iese identic la toate fișierele, în afară de câmpurile de ceas
  și de mașină de mai sus, care se dau crate-ului ca intrare.

## Rezultatul pașilor 6–8 (scris după probă, 18:4x)
- **Pasul 6:** bucățile identice; `index.json` identic cu cele 5 câmpuri de ceas / mașină luate din Python. Ca în predicție.
- **Pasul 7:** generatorul lui Python refăcut exact (cele 160 de rânduri de probă, apoi cele 3 pachete): `ferestre.bin`,
  `index.json`, `reteta.json`, `SHA256SUMS` identice. Ca în predicție. **O greșeală de-a mea, prinsă de probă:** primul meu
  `repr` (cel mai scurt șir dat de Rust) alegea uneori altă ultimă cifră decât Python când există două șiruri la fel de
  scurte (ex. `…484.3` față de `…484.2`; Python îl ia pe cel mai apropiat). Reparat înainte de proba pachetelor; pragul
  n-a fost schimbat.
- **Pasul 8:** `reteta.json` identic în toate cele 3 cazuri `pachet_os` (și în cele 3 S219, care o rescriu). Ca în predicție.
- **Linia de sosire:** text → pachet întreg doar cu crate-ul: 63 / 63 de fișiere identice la octet.
