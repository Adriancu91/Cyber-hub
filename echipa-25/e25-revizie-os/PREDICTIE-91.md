# Predicția 91 (trecerea 94) — scrisă 2027-01-02 ~11:13 (înaintea rulării probei), după citirea lui P6-766 (`7a1f0ec8`)

Proba: `reparatii-5/T94/` (Node, în afara nucleului; doar regulile limbajului, nimic din `cyber_js`). Întrebarea: fiecare din
cele trei forme schimbate în preludiul `cyber_pagina` dă **aceeași descriere de proprietate** ca forma veche?
- F1. `oDefine(o, k, { ...oGetDesc({ get [k]() {…} }, k), enumerable: true, configurable: true })` → `oDefine(o, k, oGetDesc(…))`
  (doar getter, getter + setter, și forma cu `enumerable: true` singur: `trustedTypes`, `WorkerLocation`).
- F2. `oDefine(o, k, { value, enumerable: true })` → `put(o, k, v, undefined, true, undefined)` (constantele din `idl`),
  și `{ value, configurable: true }`, `{ value, writable: true, configurable: true }`.
- F3. aceleași două forme peste o proprietate care există deja (accesor vechi, valoare veche, neconfigurabilă).

Ce cred că iese: toate cazurile identice (descrierile și, la F3, aceeași aruncare sau lipsă de aruncare); 0 deosebiri.
Dacă iese o deosebire, e greșeala mea de citire sau una reală a lui P6-766 — o scriu ca atare.
