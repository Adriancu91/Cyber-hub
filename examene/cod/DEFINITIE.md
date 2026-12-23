# Cod — ce înseamnă „mai bun” (pasul 5, agentul `examene`)

Scris 23 dec 2026. Etapa vine ultima în ordinea C-205 (context → raționament → planificare → **cod**).
A scrie cod bun = a scrie un program care **face ce cere enunțul**, iar asta se verifică singur: **testele trec sau
nu**. Modelul de azi (#513, 12 × 768, 512 simboluri, puțin cod în W2) nu va scrie aproape nicio funcție care să
treacă testele; o notă de tip „testele trec” ar sta la zero și n-ar arăta nicio creștere. De aceea examenul are și
o parte care vede **pași mici**: dintre soluția omului și aceeași soluție cu un semn stricat (pe care testele pică),
o recunoaște modelul pe cea bună?

## Ce înseamnă, măsurabil
Totul automat, fără alt AI: biții pe care modelul îi dă fiecărei variante (ca la EC-1, CTX-1, RAT-1, PLAN-1) și,
mai târziu, rularea testelor autorilor pe codul scris de model.

| parte | ce e | cifra | „mai bun” |
|---|---|---|---|
| **CD alegere** (principală) | 557 de probleme (HumanEval 151, MBPP 406): soluția omului + 1–3 variante cu **un singur semn schimbat** (`<`→`<=`, `+`→`-`, `1`→`2`, `and`→`or`, `not` scos, `min`→`max`), pe care **testele autorilor pică** | partea de alegeri bune (`acc_norm`), ghicit ≈ 0,29 | crește: modelul „vede” că semnul schimbat strică programul față de ce cere enunțul |
| CD1 / CD2 alegere | aceeași, pe fiecare sursă (HumanEval: docstring cu exemple; MBPP: cerință scurtă + 3 teste) | `acc_norm`, ghicit 0,28 / 0,30 | crește |
| **CD solutie** | biți pe octet pe soluțiile omului (toate cele 662 de probleme) | `bpb_solutie` | scade (dar scade și doar din stilul codului Python — de aceea nu e principală) |
| **CD scris** (mai târziu) | modelul scrie corpul funcției; se rulează testele autorilor | pass@1 | crește; devine principală când CD alegere trece clar (de ex. ≥ 0,60) sau pass@1 ≥ 0,05 |

De ce așa: „corect” și „greșit” nu le hotărăște nimeni — le spun **testele scrise de autorii problemelor**.
Variantele greșite sunt aproape identice cu soluția bună (un semn), deci nu se pot recunoaște după stil sau după
lungime: modelul trebuie să lege codul de enunț (și, la MBPP, de testele din prompt). Mutanții care trec totuși
testele (pot fi la fel de buni) nu intră deloc.

## Ce NU măsoară
- Nu măsoară, deocamdată, **scrisul** de cod (pass@1) ca notă principală: la mărimea de azi ar fi ~0. Partea e gata
  (`generare_cod.jsonl` + `program/ruleaza_teste.py`) și intră cu praguri noi, scrise înainte, când are sens.
- Nu măsoară cod **în română** (cerințe în română): n-am găsit probleme de programare publice, în română, scrise de
  oameni, cu teste și cu licență curată (`SURSE.md`, „Ce lipsește”). Cerințele sunt în engleză, codul în Python.
- Nu măsoară programe mari (soluțiile au de obicei 3–15 rânduri), alte limbaje decât Python, citirea unui proiect
  întreg, depanarea pe mai multe fișiere sau stilul codului. Nu măsoară viteza programelor.
- Alegerea măsoară și „naturalețea” codului: un `range(len(s) + 1)` arată mai rar decât `range(len(s))` și fără să
  înțelegi enunțul. Modelul poate câștiga ceva din stil; de aceea pragul cere și o creștere față de martor (același
  model dinainte), nu doar peste ghicit, iar `PRAGURI_PROPUSE.md` cere ca ambele surse să crească.
- Nu înlocuiește `examen_bpb`, româna (K1), EC-1, CTX-1, RAT-1, PLAN-1 și nici examenul de cod din șabloane al
  proiectului (`unelte/kronos_cod/examen_cod.py`): le stă alături. Paza rămâne româna generală.

## Unde e restul
`EXAMEN/` (itemii, licențele, sumele, cum se rulează), `program/` (adunare, mutanți, rularea testelor, desfacere,
notare, scurgeri, surse, teste), `SURSE.md` (datele de antrenare pentru cod), `PRAGURI_PROPUSE.md`, `RISCURI.md`,
`MANIFEST_SURSE.json`, `scurgeri_cloud.json`.
