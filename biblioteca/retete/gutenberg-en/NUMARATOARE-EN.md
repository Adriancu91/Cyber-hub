# Project Gutenberg în engleză: câte cărți trec regula celor 70 de ani (catalog 11.2; 25 dec 2026, 06:45–06:55)

Scris de sesiunea `biblioteca`. Doar numărători din catalog; nicio carte adusă. **Pentru Adrian, pe scurt:** din cele
62.013 cărți în engleză ale bibliotecii Gutenberg, **36.096** au toți autorii (și traducătorii, editorii, prefațatorii)
morți până în 1955 și au fost puse pe site până la sfârșitul lui 2022 — atât poate intra, după regulile noastre.

- **Catalogul:** `https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv` — 21.303.820 o., SHA-256
  `585d9527f0e569be358c8941a811431c62794e22773bbb8088c1c464073c2841`, schimbat ultima dată 20 dec 2026 (MĂSURAT). Pagina
  `gutenberg.org/ebooks/offline_catalogs.html` (citită azi) cere chiar asta: catalogul ca intrare pentru programe, „instead
  of crawling or roboting the website”. `robots.txt` (citit azi): oprește doar `/ebooks/search`.
- **Regula numărată** (martorul `numara_en.py`, aceeași ca `alege_pg.py`, plus forma „-1913” cu doar anul morții):
  limba exact `en`, felul `Text`; fiecare om din „Authors”, afară de desenatori, are anul morții ≤ 1955; cartea e
  pusă pe site până la 31 dec 2022 (tăietura de la Î36).

| ce | cărți (MĂSURAT) |
|---|---|
| în engleză, felul `Text` | 62.013 |
| **trec regula** (toți oamenii morți ≤ 1955) | 40.435 |
| — dintre ele puse pe site până la 31 dec 2022 | **36.096** (2.313 cu traducător scris) |
| — puse din 2023 încoace (afară, Î36) | 4.339 |
| un om mort după 1955 | 8.653 |
| un om fără ani în catalog | 7.511 |
| un om cu anul nașterii, fără anul morții (poate în viață) | 1.862 |
| doar „activ în …” (anul morții nescris) | 79 |
| „Anonymous / Various / Unknown” | 3.357 |
| fără niciun nume | 116 |

**Ce nu se vede din catalog** (de verificat carte cu carte, la rețetă): traducerile la care traducătorul **nu e trecut**
în catalog (regula: traducere fără traducător scris → afară); cărțile cu „posted with permission” în antet (au drepturi);
mărimea în cuvinte (catalogul nu o dă: nemăsurat). Cele 3.357 „Various / Anonymous” (reviste vechi, culegeri) cer o regulă
separată (Î19: „publicate fără nume acum peste 70 de ani”), cu anul tipăririi, pe care catalogul nu-l are.
