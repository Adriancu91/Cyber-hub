# Proba Î88 (rețeta wikipedia-ro-domenii v0.2 §8) — rularea și citirea de control a Laboratorului

Laboratorul TUF, 2 ian 2027 (M-110). În hub doar cifre și id-uri; textul (`proba.jsonl`) și verdictele rămân pe TUF.

## Rularea (§8b) — MĂSURAT
- `numara_domenii` 0.3.0: 12 teste verzi, „proba trece”. Rularea: 10,2 s (nu ~6 min), 247 MB, cod 0, 10:19:44–10:19:55.
- Sumele §2: `articole_plin_v7.jsonl` 9e32259c…03f3 · `w2_id_titlu.tsv` e8d226b4…e31c · `wikipedia_ro.tsv` fdc52ada…cc5d ·
  `domenii_c219.tsv` b601d878…ae11 · `calitate_wikipedia_ro.txt` dca0aca0…33df — toate = tabelul §2.
- `rafturi.tsv` (al rulării M-99) 0f22b49682426a65ce5f01597a0db274dd6cdd1732dd88447d43988b29594e5a.
- `proba.jsonl` (rămâne pe TUF) eb8e6bec91bbbbf083cf1d3ebe2e720ddd046bdd7de86236b81fe42b32b9db88, 120 de rânduri.
- `proba_ids.tsv` 19ec00405f3821b1db9fa89a73aa5ddba04972276e85c928defa18799f9283ed · `numaratori.json` b2ed94f1…d8a0.

## Verificările §8c — toate trec
P1 sumele · P2 12/12 + „proba trece” · P3 `diff` față de M-99 = doar `"versiune": "0.2.0"` → `"0.3.0"` · P4 capul: 30 din 27453 /
45377 / 14977 / 170699 · P5 120 de rânduri, `:ciot` max 98 de cuvinte, 0 id-uri de două ori în același grup (15 id-uri sunt în
două grupuri, TOTAL cu altul → 105 articole de citit) · P6 SHA-256 al fiecărui `text` = `sha256` (0 greșite), `proba.jsonl` = `proba_ids.tsv`.

## Citirea de control (§8d.2) — 3 cititori ai Laboratorului, câte 35 de articole, după `CITITOR.md` (regulile pentru articole)
105 articole, 48.879 de cuvinte, citite întregi; îndreptări 64 (0,13 % din cuvinte; niciun text peste 1 %).

| grup | nescoase | SCOT | SEMN | PĂSTREZ | cu `[…]` în text |
|---|---|---|---|---|---|
| D04 cioturi | **30 / 30** | 0 | GAURA 4 | 26 | 4 |
| D08 biografii | **28 / 30** | MASINA 1, MARCAJ 1 | GAURA 12, GRESIT 2, DELICAT 2, VECHI 1, ALTUL 2 | 9 | 14 |
| D09 credință | **29 / 30** | GOL 1 | GAURA 12, GRESIT 3, DELICAT 3 | 11 | 10 |
| TOTAL D01–D09 | **28 / 30** | MASINA 1, MARCAJ 1 | GAURA 10, GRESIT 2, DELICAT 1, ALTUL 1 | 14 | 8 |

- `MARCAJ` (SCOT): 1943676, 196321. `GAURA`: 30 de articole; la 27 gaura e semnul `[…]` al programului, la 3 (22028, 224455,
  2459309) a pus codul cititorul.
- `ALTUL` (3, SEMN): o literă străină în locul lui „ă” în tot textul; date despre familia unor persoane private; text laudativ fără surse.
- **Oameni în viață fără `SEMN-in-viata` (regula §8e D08):** cititorii au găsit **6 în D08** (născuți după 1926, fără an al morții
  în text): 149547, 1374026, 459620, 3330406, 338496, 1220281 (149547 și 1374026 sunt și în TOTAL). Toate au `calitate` 0.
  Citirea e a Laboratorului (un singur cititor pe articol); citirea bibliotecii hotărăște.

## Ce nu se potrivește cu rețeta
- **28 din 105 articole au `[…]`** (semnul de gol pus la desfacerea `--plin`). După `CITITOR.md` (25 dec 02:36) programul le pune
  singur SEMN · GAURA și cititorii primesc doar textele fără `[…]`; `numara_domenii` 0.3.0 nu le ține deoparte la alegerea probei.
  Nu schimbă „scos / nescos” (GAURA e SEMN), dar 27 de citiri au mers pe texte care se întorc oricum la citit.
