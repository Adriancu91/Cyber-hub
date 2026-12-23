# PREDICTIE — scrisă înainte de fiecare probă

## Proba 1 (23 dec, zona 1): modelul de cost al scrierii pe stick (`model_stick.py`), SIMULARE pe procesor
Ce face: numără comenzile USB (scrieri de date, scrieri mici de FAT / FSInfo / intrare, citiri) pe care le face codul
de pe `main` (citit de mine) pentru copia de 392 MB, în patru variante de cod; timpii pe comandă vin din două măsurători
de pe placă (din `rezultate/os-automat/`), nu din memorie.

Ce cred că iese (înainte de rulare):
- La `cand-801d` (bucăți de 64 KiB, lanțul parcurs de fiecare dată): peste 300 000 de citiri de FAT, dar **timpul cel mai
  mare tot în scrierile de date de 4 KiB** (cred ~60 % din timp), nu în parcurgerea lanțului (cred ~20 %).
- După P6-592 copia de 392 MB scade de la ~25 min la ~15 min (de ~1,5–2 ori), **nu** la câteva minute.
- Scrierile de 64 KiB pe comandă ar fi pasul cu cel mai mare câștig, dar câștigul lor nu se poate afla fără placă.
