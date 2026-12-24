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
- `refdesk_alege2.py` — proba a doua (sămânța 20261225) și, cu sămânța 20261226 și paginile probei a doua scoase, a
  treia: 10 pagini zilnice noi, bucățile lor bz2. Cere `refdesk_index.txt` (de la `refdesk_index.sh`).
- `curata_proba2.py` — curățarea-martor cu regulile 1–8 (regula 5 după Î24) — proba a doua.
- `curata_proba3.py` — aceeași, cu îndreptările F1–F9 scrise după proba a doua — verificarea și proba a treia.
  Rulare: `python3 -I curata_proba3.py <pagini.json> <proba.json>`. Rezultatele: `rafturi/discutii.md` §3b–§3c.
- `refdesk_aduce_titluri.py` (25 dec) — aduce paginile date pe nume (cele 10 ale probei a treia), bucata bz2 a fiecăreia.
- `curata_proba4.py` (25 dec) — `curata_proba3.py` + îndreptările F10–F15 (după Î30). Rulare:
  `python3 -I curata_proba4.py <pagini.json> <proba.json> [sămânța]`. Rezultatele: `rafturi/discutii.md` §3d.
- `toate_martor.py` (25 dec) — trece **toate** firele prin `curata_proba3` + `curata_proba4` și le scrie pe rând, cu
  motivele, pentru comparația cu programul Rust (`unelte/curata_refdesk/tests/compara.sh`).
- `refdesk_alege_paritate.py` (25 dec) — alege N pagini la întâmplare (o sămânță, cu excluderi) pentru comparație și le
  aduce bucata bz2; pagini necitite, nu sunt o probă. Folosit cu sămânța 20261230, N = 60.
