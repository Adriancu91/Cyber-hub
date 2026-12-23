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
