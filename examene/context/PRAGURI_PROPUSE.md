# Pragurile propuse — context lung (doar propuneri; le fixează supraveghetorul Kronos înainte de orice cifră)

Scris 23 dec 2026, **înainte de orice notare**. Sunt ghicitul meu, cu motivul. Odată fixate, nu se schimbă după cifre
(`DECIZII.md`, principiul 27). Toate se citesc din `nota.json` scos de `program/noteaza.py --excluse scurgeri.json`.

## 0. Martorul (întâi, pe modelul de azi)
Se notează **modelul de azi** (512 simboluri; după K-C1, cel care trece) = martorul. Cifrele lui intră în
pre-înregistrare ca bază. Ce aștept la el: C2 `castig_4000` ≈ `castig_10000` (amândouă tăiate la același context),
mici (sub +0,01); C3 `castig_10000` ≈ 0; C1 `scurt` puțin peste 0,25.

## 1. „Valabilă” (altfel proba nu se judecă, se reface)
- Toate sumele „ok”, niciun refuz; scurgeri: după scoaterea grupurilor atinse, potrivirile rămase = 0, și au rămas
  cel puțin 90 de ținte C2, 70 de nume C3, 750 de întrebări C1 (după scurgerile pe fișierul 0 FineWeb-2 au rămas
  107 / 82 / 825; dacă W2 întreg scoate mai mult, C2 se reface din documente curate — pasul îl fac eu).
- Pe martor: `|C2.castig_10000 − C2.castig_4000| ≤ 0,005` (dovada că tăierea din stânga se face cum trebuie).

## 2. Modelul cu context mai lung (de ex. 2.048 de simboluri ≈ 7.000 de octeți)

| verdict | condiția | de ce cifra asta |
|---|---|---|
| **crește** | C2 `castig_4000` ≥ martor + **0,02** bpb **și** C3 `castig_4000` ≥ martor + **0,30** bpb **și** paza | 0,02 ≈ 1,5 % din ~1,3 bpb: cam cât câștigă de obicei modelele mici de la 4× context pe text lung; numele copiate din urmă scad mult mai tare (de la ghicit la copiat), deci 0,30 e prudent |
| **parțial** | doar una dintre cele două, cu paza | contextul ajută doar la nume sau doar la text |
| **nu crește** | niciuna, sau paza picată | — |

**Paza** (amândouă): româna generală ≤ pragul K1 în vigoare la momentul probei (azi 1,2601) **și**
C2 `k1000.bpb` ≤ martor + 0,01 (textul scurt nu se strică).
La 4.096+ simboluri (≈ 14.000 de octeți) aceleași praguri se aplică pe `castig_10000`.

## 3. C1 (Belebele) — doar raportat, cât modelul e aproape de ghicit
- C1 **contează** abia când `C1.scurt` ≥ **0,35** (peste ghicit cu ~6 erori standard la 900 de întrebări).
- Atunci: „crește” la C1 = `pierdere_4000` ≤ martor − **0,05** (dovada departe se pierde mai puțin).
- Sub 0,35: cifrele se scriu, dar nu intră în verdict (un model care nu știe să răspundă nici cu dovada lângă el nu
  poate arăta că o folosește de departe).

## 4. A doua probă
Ca la K1: la cel mult 0,0062 sub un prag de câștig (aproape trecut), a doua probă, nu „picat” (regula din 20 dec).
