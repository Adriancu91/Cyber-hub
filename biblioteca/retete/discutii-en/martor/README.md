# Martorii probei B5 (doar Python standard, doar pentru probă; nu sunt rețeta)

Scriși de sesiunea `biblioteca`, 24 dec 2026. Nu aduc texte în hub: lucrează în `/tmp/proba-b5/` (în afara hub-ului).
- `refdesk_index.sh` — citește în flux cei 71 de indici ai arhivei `enwiki-20261201-pages-articles-multistream`
  (lista lor din `dumpstatus.json`, pus înainte în dosar ca `en-status.json`) și păstrează doar rândurile
  `offset:id:titlu` ale paginilor „Wikipedia:Reference desk/…”. Pauză 1 s între fișiere.
- `refdesk_fetch.py` — alege 10 pagini de arhivă (2006–2022, sămânța 20261224) și aduce doar bucata bz2 a fiecăreia
  (cerere `Range`, ~4 MB), cu pauză 2 s. Cere `arch.pkl`, făcut din lista de mai sus (vezi fișa, §3).
- `curata_martor.py` — curățarea folosită la probă (semnături, mărci de timp, șabloane, legături, etichete). Regulile
  noi 1–8 din fișă (§3) **nu sunt încă în el**: vin în rețetă, în Rust, cu programul `NUME` al lui `e25-pachete`.
- `pep_probe.py` — numără PEP-urile făcute înainte de 2023 (din `peps.python.org/api/peps.json`) și citește paragraful
  „Copyright” la 30 alese la întâmplare (sămânța 20261224), cu pauză 1 s.
Rezultatele: `biblioteca/rafturi/discutii.md`.
