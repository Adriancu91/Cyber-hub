# Predicția trecerii 36 (scrisă 2026-12-26 14:14, înainte de citirea diff-ului `9cc7bec..bffcfc2`)

Nota centrului 13:38 (A1–A4, B) și 13:24. Știu doar `git diff --stat` (gpu_i14.rs +171, antrenare_model513.rs +124) și R35-5 propus de mine (comanda `punct-pastreaza`, primirea punctului fără amprentă doar cu copia).
1. (A1) `antrenare punct-deoparte` doar citește `punct.ck` și scrie în `/disk/antrenare/deoparte/`, cu recitire și sha — sigur (75 %). La disc plin / întrerupere `punct.ck` rămâne neatins (80 %); poate rămâne o copie parțială în `deoparte/` (50 %).
2. (A2) Rândul nopții, după copie, e primit și reia din 88.000 în faza a doua (75 %); primul punct (92.000) are amprenta K5 și cheile pazei (70 %).
3. (A2) O constatare: rândul ar primi o copie a ALTUI punct (de exemplu o copie veche rămasă) sau verificarea copiei e doar după mărime, nu după sumă (35 %).
4. (A3) `ore-max 7` e destul pentru ~2,2 h (90 %). Rândurile de după noapte (notele, modelul pe stick) lipsesc din listă și trebuie adăugate sau rulate în altă listă (60 %).
5. (B) Cu `punct-deoparte` înaintea lui `punct-nou`, copia din `deoparte/` rămâne neatinsă de noaptea de la capăt (70 %).
6. O constatare nouă cu pierdere de date: nu (70 %).

## După citire (14:28)
1. DA (sigur): doar citiri pe `punct.ck`; o copie tăiată lasă `.nou`, nimic șters. 2. DA (sigur; P626b a trecut deja aceleași condiții). 3. NU: verificarea e după sumă, nu doar după mărime. 4. DA / DA (notele și modelul, ca la A2, în liste separate); în plus, bugetul de 18.240 s se termină probabil pe la ~108–110 mii de pași, nu la 116 mii. 5. Greșit pus: cu `punct-nou` simplu lista (B) REIA (R36-1); doar cu `punct-nou 88000` pornește de la 1, iar copia rămâne. 6. NU chiar: R36-2 (după o tăiere în mijlocul unei rescrieri, rularea pornește de la 1), rar, fără atingerea lui 88.000.
