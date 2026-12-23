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
