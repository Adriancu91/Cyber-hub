# Pragurile propuse — cod (doar propuneri; le fixează supraveghetorul Kronos înainte de orice cifră)

Scris 23 dec 2026, **înainte de orice notare**. Sunt ghicitul meu, cu motivul. Odată fixate, nu se schimbă după cifre
(`DECIZII.md`, principiul 27). Toate se citesc din `nota.json` scos de `program/noteaza.py --excluse scurgeri.json`
(și, la scris, din `nota_scris.json` scos de `program/ruleaza_teste.py`).
„Δ” = cât e mai bun modelul nou decât martorul (la acc și pass@1: nou − martor; la bpb: martor − nou).

## 0. Martorul (întâi, pe modelul de azi)
Se notează **modelul de azi** (cel după K-C1 care trece; dacă e cazul și cel după context, raționament și
planificare) = martorul. Cifrele lui intră în pre-înregistrare ca bază. Ghicitul meu pentru martor:
CD alegere `acc_norm` 0,30–0,42 (ghicit 0,294; un model mic câștigă ceva doar din „cum arată de obicei” codul: un
`+ 2` e mai rar decât un `+ 1`); CD1 0,28–0,42 (ghicit 0,282); CD2 0,30–0,42 (ghicit 0,298); `bpb_solutie`
1,0–1,9 (cod Python, cu un tokenizer făcut mai ales pentru română); **CD scris pass@1 0,00–0,01**.

## 1. „Valabilă” (altfel proba nu se judecă, se reface)
- Toate sumele „ok”; `construieste.py` a rulat **pe aceeași mașină** testele autorilor fără refuz (toate cele 662 de
  soluții ale omului trec, toți cei 1.456 de mutanți pică). Dacă refuză doar din cauza versiunii de Python
  (`RISCURI.md` §4), supraveghetorul scrie care problemă și o trece la `--excluse`, înainte de orice cifră.
- Scurgeri: după scoaterea problemelor atinse, potrivirile proprii rămase = 0, și au rămas cel puțin **480** de
  probleme la CD alegere, dintre care cel puțin **120** din HumanEval (CD1).
- Antrenarea care se judecă nu a folosit nimic din `MANIFEST.json` → `nu_intra_in_antrenare` (HumanEval, MBPP 11–510,
  și copiile lor: HumanEval+, MBPP+, HumanEval-X, MultiPL-E).

## 2. Modelul antrenat pentru cod

| verdict | condiția | de ce cifra asta |
|---|---|---|
| **crește** | CD alegere: Δ ≥ **0,06** **și** `acc_norm` ≥ ghicit + **0,05** **și** Δ > 0 la **ambele** surse (CD1 și CD2) — **plus paza** | o eroare standard la ~550 de alegeri cu p ≈ 0,3 e ~0,02 → 0,06 ≈ 3 erori standard; a doua condiție cere să fie **peste ghicit**, nu doar mai puțin rău decât martorul; a treia cere ca creșterea să nu vină dintr-o singură sursă (stilul ei) |
| **parțial** | CD alegere Δ ≥ 0,06 dar una dintre surse nu crește, **sau** doar `bpb_solutie` Δ ≥ **0,05** (cu paza) | codul „arată” mai bine, dar legătura cu enunțul nu se vede clar |
| **nu crește** | niciuna, sau paza picată | — |

**Paza** (toate): româna generală ≤ pragul K1 în vigoare la momentul probei (azi 1,2601); EC-1 N1 ≤ martor + 0,02
(conversația nu se strică); dacă sunt deja notate pe martor: RAT-1 R2 `bpb_calcule` ≤ martor + 0,05 și PLAN-1 PL2
drum `acc_norm` ≥ martor − 0,03 (raționamentul și planificarea nu se strică).

## 3. Scrisul de cod (pass@1) — când devine principal
- La martor și cât timp pass@1 < **0,05** la CD (662 de probleme) și CD alegere < **0,60**: pass@1 doar se scrie.
- Când una dintre ele e atinsă: supraveghetorul scrie **praguri noi pentru pass@1, înainte de proba următoare**.
  Ghicitul meu: „crește” = pass@1 Δ ≥ **0,03** (la 662 de probleme și p ≈ 0,05, ~3 erori standard) și ≥ 10 probleme
  rezolvate în plus; generarea fără eșantionare (mereu simbolul cel mai probabil), oprită la opririle din manifest,
  cel mult **384** de simboluri scrise.

## 4. Doar raportate
- Pe feluri de mutant (comparație, aritmetică, logică, număr, nume): se pot scrie din `nota.json` + itemi; nu intră în
  verdict (grupuri mici).
- `acc_brut` (biți în total) lângă `acc_norm`: scoaterea lui `not` face varianta mai scurtă, deci `acc_brut` e puțin
  strâmb; principala rămâne `acc_norm`.
- Intervalele de 95 % (Wilson) din `nota.json` se scriu lângă fiecare cifră.

## 5. A doua probă
Ca la K1: la cel mult 0,0062 sub un prag de bpb (aproape trecut), a doua probă, nu „picat” (regula din 20 dec).
La pragurile de acc și pass@1 nu se aplică (acolo pragul e deja în erori standard).
