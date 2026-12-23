# Sursele de date pentru planificare (pasul 4)

Scris 23 dec 2026. Licențele citite la sursă în aceeași zi (fișa copiei Wikibooks la Internet Archive,
`dumps.wikimedia.org/legal.html`, `LICENSE` din depozitul PlanBench la revizia fixată). Datele de antrenare nu se pun
în hub: aici stau adresele, sumele și programul care le scoate (`program/aduna_surse.py`). Lista cu sume:
`MANIFEST_SURSE.json`.

## Ce trebuie la planificare
Text în care **o țintă e urmată de pașii care duc la ea, în ordine**: rețete, instrucțiuni, „cum se face”, planuri.
Sursa trebuie scrisă de oameni (legea lui Kronos) și ținută departe de examen (`aduna_surse.py` scoate singur ce
seamănă cu PL1). Pentru lumea cu blocuri **nu propun date de antrenare**: orice text Blocksworld e făcut de un
program (generatorul de stări, șabloanele), nu scris de oameni — și ar strica PL2 (examenul ar măsura doar memorarea
formei). PL2 rămâne examen de **transfer**: dacă modelul a învățat să urmărească ținta din rețete și din text,
se vede acolo.

## Ce lipsește (cel mai important lucru din pagina asta)
**Planuri pas cu pas în română, scrise de oameni, cu licență curată și care să nu fie deja în W2, nu am găsit.**

| ce am căutat | de ce nu intră |
|---|---|
| Wikimanuale RO (`ro.wikibooks.org`, copia din 1 dec 2026, 2,1 MB comprimat, 2.693 de pagini) | **nu are carte de bucate** și nici manuale „cum se face”; cărțile mari sunt despre custodie, LaTeX, limbi străine |
| wikiHow în română (`ro.wikihow.com`) | CC BY-NC-SA — fără folosire comercială |
| „Carte de bucate boierească” (1841) și alte texte vechi de pe Wikisource RO | domeniu public, dar **Wikisource RO e deja în W2** (grupa `carti`) → nu e sursă nouă și nu poate fi examen |
| FineWeb-2 ron_Latn, paginile cu rețete („Ingrediente” + „Mod de preparare” + ≥ 3 pași numerotați) | măsurat mai jos; licența ODC-By (textele rămân ale site-urilor), ca grupa `web` din W2 |
| proScript (AI2), DeScript / InScript (Saarland) | licența nescrisă pe pagina setului / pagina de date nu s-a putut citi → îndoială = nu intră |
| CoScript, TravelPlanner și seturile de „planuri” făcute cu GPT | **generate de modele** |

## Sursele (în ordinea în care le propun)

| # | sursa | licența | mărimea | starea | ce trebuie |
|---|---|---|---|---|---|
| 1 | **Wikibooks Cookbook, copia din 1 mai 2022** — rețetele „curate” (ingrediente + 3–12 pași numerotați), fără cele 500 din PL1, engleză | CC BY-SA 3.0 + GFDL (azi Wikimedia: CC BY-SA 4.0 + GFDL) | **1.193 de rețete, 1,02 MB** de text | **gata** (program + sume) | `aduna.py` (descarcă copia, 183 MB, suma verificată) apoi `aduna_surse.py`; **123** de rețete scoase pentru bucăți comune cu PL1 → 0 potriviri cu PL1 (verificat) |
| 2 | **FineWeb-2 ron_Latn, fișierele 1–19**, doar paginile cu rețete (regula de mai sus) | ODC-By 1.0; textele rămân ale site-urilor | vezi măsurătoarea | măsurat pe fișierul 0; **de hotărât de supraveghetor** | același filtru pe fișierele 1–19 (acord C-127 pentru descărcare); nu am scris încă programul de scos — îl scriu dacă supraveghetorul îl cere |
| 3 | **W2 deja pe disc** | — | — | gata | grupa `web` (fișierul 0) are deja rețetele românești măsurate mai jos; Kronos le poate da greutate mai mare |

**Rețete românești în FineWeb-2 (măsurat aici, pe `train/000_00000.parquet`, suma `fc26165c…` verificată):**
din **3.143.000** de documente, **118.776** au „ingrediente” și „preparare”, iar **7.317** (0,23 %) au și cel puțin 3
rânduri numerotate — **86,9 MB** de text. Calitatea e slabă: din primele 5 (în ordinea fișierului) doar **1** era o
rețetă (sarmale de post; acolo rândurile numerotate erau chiar ingredientele, nu pașii); restul — un articol despre
arome, unul despre alimentație, tunsori, un proiect școlar. Regula ar trebui strânsă (pașii numerotați **după**
„Mod de preparare”) înainte de orice folosire. Toate acestea sunt **deja în W2** (fișierul 0 = grupa `web`); pe
fișierele 1–19 ar ieși de ~19 ori mai mult, cu același zgomot. Programul care a numărat: `program/masoara_retete_ro.py`
(doar numără; un program care scoate textele îl scriu dacă supraveghetorul vrea sursa 2).

Concluzia: sursa 1 e mică (1 MB) și în engleză; pentru un model de ~100–127 de milioane de parametri e un semn, nu o
hrană. Planificarea pentru Kronos va veni, la început, din **ce e deja în W2** (rețete și instrucțiuni din web și
Wikipedia RO) + sursa 1; o sursă românească mare și curată nu există azi.

## Pașii, la Kronos (workstation, procesor)
1. `python program/aduna.py --dosar descarcari/ --iesire EXAMEN_refacut/` (reface examenul și scrie
   `descarcari/retete_toate.jsonl`; `EXAMEN_refacut/` trebuie să aibă aceleași sume ca `EXAMEN/`).
2. `python program/aduna_surse.py --dosar descarcari/ --examen EXAMEN/ --iesire surse/` → `cookbook_train.txt`
   cu suma din `MANIFEST_SURSE.json`.
3. `python program/scurgeri.py --examen EXAMEN/ --antrenare surse/cookbook_train.txt` → trebuie **0** itemi de scos.
4. Amestecul (cât text de planificare în W2) îl hotărăște supraveghetorul Kronos, cu pre-înregistrare.
