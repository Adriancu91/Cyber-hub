# T95 — RO95-1: limita jobului CI față de limita scenariului (P6-767), pe procesor

- `RO95-1.diff`: față de `a9c351a5` (P6-767), doar `.github/workflows/ci.yml`: `timeout-minutes` 250 → 290 și comentariul.
  `git apply --check` trece pe `a9c351a5`; YAML-ul reparat se citește (`yaml.safe_load`).
- `proba.py`: în afara nucleului; citește `ci.yml`, `tests/scenarios.txt` și împărțirea pe părți (`tools/shard.py`, 40 de părți,
  treapta `oficiala`) și ia părțile cu **un singur** scenariu cu limita ≥ 3 h. Pentru fiecare: 240 min + timpul de dinainte
  de ceasul scenariului (17 min din planul P6-767 — partea întreagă 137 min la ~120 min de scenariu —, × 1,3 și × 2,3 ca la P6-446),
  față de limita jobului. Rulare: `python3 -I proba.py <clona OS> <ci.yml>`.
- Ieșirea: `rezultat_t95.txt` — azi **6 / 6** „jobul taie întâi” (`teste-1` = `-513-adunare-8`, `teste-2` = `-513-mareste`),
  reparat **0 / 6** (predicția 92, nimerită).
- **Ce NU schimbă:** scenariile, limitele lor, tabelul `durate-ci.txt`, împărțirea pe părți; nimic pentru placă, stick sau disc.
  Costul: o parte blocată ține mașina până la 290 min în loc de 250 (sub plafonul GitHub de 360).
- **Ce nu știu:** cele 17 min sunt din planul P6-767, nu dintr-un jurnal CI deschis de mine → „probabil”. Alternativa fără
  minute CI în plus: limita celor două scenarii 14 400 → 13 800 s (230 min; tot ~1,9 × cele ~120 min obișnuite), dar asta schimbă scenariile.
- Proba în CI (nu în QEMU): o rulare în care `-513-adunare-8` sau `-513-mareste` trece de ~230 min de scenariu trebuie să se
  încheie cu mesajul scenariului (`timeout 14400`) și cu `rezultate-test-teste-1` urcat, nu cu „cancelled”.
