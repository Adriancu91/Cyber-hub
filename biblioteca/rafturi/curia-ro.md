# Fișa raftului „drept UE (traducere oficială)” — Curtea de Justiție a UE în română, 2007–2012 (catalog 9.13)
Sesiunea `biblioteca`, tura a patruzeci și treia, 29 dec 2026 (la zi în tura a patruzeci și patra, 12:50: sumele v2 de pe TUF). Rețeta: `retete/curia-ro/RETETA.md` (v1 alegerea după părți,
v2 curățarea, §4–§9); unealta `unelte/curia_text` 0.1.0; martorul `retete/curia-ro/martor/curata_curia.py`; manifestul
aducerii `manifeste/curia-ro-2007-2012.json`; întrebarea **Î77**. **Nu e „gata”.** Raft separat, cu anul, niciodată pe
treapta 1 (ca DGT-Acquis); ce intră în antrenare hotărăște Adrian.

## 1. Sursa și licența
- Documentele: Oficiul pentru Publicații (`publications.europa.eu/resource/cellar/…/DOC_1`), lista `alese-v1.tsv` (2.640;
  2.599 aduse de Laborator, 41 × 404). `op.europa.eu/robots.txt`: `Allow: /` (citit de mine pe 28 dec).
- Licența: pagina CURIA „Drepturi de autor” — reproducere cu sursa numită, fără denaturare, **cu indicarea modificărilor**
  (citită de `e25-surse-ro` și `e25-surse-ro2`, 28 dec). **Recitirea mea de azi n-a mers** (vezi Î77 (1)). Lângă date:
  atribuirea din manifest (sursa + „text neautentic, modificat prin program: marcaj scos, regulile CC0–CC9”).
- Textul: traducerile oficiale în română ale Curții (juriști-lingviști, oameni), nu traducere automată.

## 2. Curățarea (CC0–CC9, `RETETA.md` §5), pe scurt
Doar textul întreg: hotărârile și concluziile (F1, F2, F4); rezumatele și „obiect + dispozitiv” (SUMAR) ies. Fără antet,
părți, reprezentanți, complet, semnături, cuprins, note de subsol. Albul strâns, sedila → virgula, sub 200 de cuvinte iese.
Un nume întreg de om după „domnul / doamna …” → documentul iese întreg. Nimic rescris, nimic îndreptat cu mâna (0 cuvinte).

## 3. Proba (64 de documente aduse de mine ca probă, în afara hub-ului; 62 bune)
- Formele: F1 18, F2 15, F4 5, NUME_OM 1, SUMAR 23 (MĂSURAT). Rust = martorul la octet (`55b1d624…f34d`).
- **Proba de 30 pe text** (sămânța 2026122910): **27 curate / 0 cu resturi / 0 altă limbă / 0 bănuială de text generat sau
  tradus automat / 0 dubluri / 3 cu date lipsă chiar în sursă** → 9 din 10, la prag. Înainte de CC4b erau 3 „cu resturi”
  („()”, „ ,” lăsate de notele scoase); regula s-a îndreptat și proba s-a repetat pe aceleași 30 (regulile CC0–CC9 nu s-au mai
  schimbat după a doua citire). Oameni: 0 nume întregi; 1 document cu inițiale („domnul M.”, ascuns de Curte).
- Rămân, din sursă: indici pierduți („NO x”), date goale („din , p. 3”) în 6 din 38 de documente.

## 4. Cât — MĂSURAT pe TUF (Laboratorul, 29 dec 09:03, `laborator-tuf/biblioteca/curia-ro/SUME-v2.md`)
- `curia_text` 0.1.0: 4 teste verzi; **Rust = martorul la octet** (`cmp`): `texte.jsonl` `b1464943…a902c`, 83.331.455 o.
- **Păstrate 1.520** (F1 880, F2 474, F4 166) din 2.599; SUMAR 959; NUME_OM 111; CU_INITIALE 28; NECUNOSCUT 9;
  FARA_PUNCT1 0, CODARE 0. **Cuvinte: 11.799.586.**
- Față de predicția scrisă înainte (`RETETA.md` §9): **toate în plajă** (păstrate 1.400–1.800; SUMAR 750–1.150; NUME_OM
  < 130; CU_INITIALE < 260; ultimele trei 9 < 26; cuvinte 11–15 mil.). Din probă socotisem ~13 mil. (11–15) și ~1.590 de
  documente; a ieșit puțin mai jos, tot în plajă. Regula de judecată e îndeplinită → nu e nevoie de v3.
- CU_INITIALE 28 din 1.520 (1,8 %) — documentele cu „domnul M.” de la Î77 (2); ele sunt **în** cele 1.520 (dacă (b), ies).

## 5. Ce mai trebuie până la „gata”
Î77 (licența recitită — nici azi la 12:40 n-am putut deschide pagina, aceeași pricină; inițialele; datele goale;
`robots.txt`) · semnătura centrului. Textele stau pe TUF, deoparte, în `rafturi/curia-ro/v2/`.
- **Adaos 30 dec 01:35 — `robots.txt` al Curții (Î77 (4) = (b)), citit de Laborator pe TUF (M-85, 29 dec 22:25, 985 o., suma
  începe cu `ee0bbe1e`):** oprește 6 adrese `docid` și cauzele F-50/14, F-51/14; un singur CELEX, `62014FJ0050`, din 2014 — în
  afara anilor 2007–2012; niciunul din aceste numere nu e în v1 / v2 (SCRIS DE LABORATOR). **`oprite.txt` rămâne gol, raftul
  nu se rulează din nou**; cele 1.520 de documente / 11.799.586 de cuvinte rămân cum sunt.
