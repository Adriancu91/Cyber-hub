# JURNAL-CORECTURI — formatul jurnalului de corecturi (R7 pasul 5, folosit deja de pasul 1)

Același format pentru **corecturile prin program** (`curata`) și pentru **îndreptările de mână** ale bibliotecii (cel mult
1 % din cuvinte, regula lui Adrian din 24 dec). Scopul: oricine vede ce s-a schimbat și poate întoarce totul.
Jurnalele întregi stau lângă date (pe TUF), nu în hub; în hub intră doar rezumatul în cifre.

## 1. Fișierele scrise de `curata INTRARE PREFIX [--cod …]`
| fișier | ce e |
|---|---|
| `PREFIX.txt` | textul curățat (UTF-8) |
| `PREFIX.jurnal.jsonl` | o corectură pe rând (§2), în ordinea în care s-au făcut |
| `PREFIX.ambigue.jsonl` | un loc lăsat neschimbat pe rând: `pas, regula, poz, rand, col, text, motiv` |
| `PREFIX.rezumat.json` | cifrele: semne la intrare / ieșire, corecturi pe regulă, ambigue pe motiv, câte U+FFFD (text pierdut) |

Codurile de ieșire: 0 bine; 2 apel greșit, fișier care nu se citește, fișier care nu e UTF-8 valid fără `--cod`.
`curata --intoarce TEXT JURNAL IESIRE` scrie textul de dinainte de corecturi.

## 2. Un rând de jurnal
Un obiect JSON pe un rând (UTF-8, fără scăpări `\u` în afară de semnele de control; cheile în ordinea asta):
```
{"pas":9,"regula":"diacritice.sedila","poz":17,"rand":2,"col":5,"era":"ş","este":"ș"}
```
| cheie | ce e |
|---|---|
| `pas` | numărul pasului (1–9 la §1, 10–17 la §2 din `REGULI-CURATARE.md`; **100 și mai mult = de mână**) |
| `regula` | numele regulii (`cod.*`, `diacritice.*`, `forma.*`; de mână: `mana`) |
| `poz` | locul, în **semne Unicode de la 0**, în textul **de la intrarea pasului** |
| `rand`, `col` | același loc pentru oameni: rândul (de la 1, se desparte doar la `\n`) și coloana (de la 1, în semne) |
| `era`, `este` | cum era și cum e (șiruri; `este` poate fi gol: ceva scos) |
| `nota` | (doar de mână, se poate lipsi) de ce, cu vorbele tale: „literă lipsă”, „cuvânt repetat” |

**Regula pozițiilor:** într-un pas, rândurile merg în ordinea locurilor, fără suprapuneri, iar fiecare `poz` e în textul
de dinaintea pasului (nu se mută cu schimbările de dinainte din același pas). Un pas nou începe de la textul ieșit din pasul
de dinainte.

**Întoarcerea** (`jurnal::intoarce`, probată pe toți vectorii): pașii de la ultimul la primul; într-un pas, locul din
textul curățat = `poz` + cât au schimbat lungimea rândurile de dinainte din același pas; acolo trebuie să fie `este`
(altfel se oprește: jurnalul nu se potrivește cu textul), și se pune înapoi `era`.

## 3. Îndreptările de mână (pentru `biblioteca`)
- Un pas de mână = o trecere prin text, cu `"pas":100` (următoarea trecere de mână 101 …), `"regula":"mana"`, `poz` în
  textul ieșit din `curata` (sau din trecerea de mână de dinainte), câte un rând pe îndreptare și `nota` cu motivul.
- Se pune în **același** `PREFIX.jurnal.jsonl`, la sfârșit; `curata --intoarce` le întoarce cu tot cu ale programului.
- Numărătoarea pentru hub (regula bibliotecii: „câte texte atinse, câte cuvinte, ce procent”) se scoate din rândurile cu
  `pas ≥ 100`: cuvintele atinse = cuvintele (§0 din reguli) care se suprapun cu `era`; procentul = față de cuvintele
  textului. **Peste 1 % → textul se scoate sau se întreabă centrul** (regula bibliotecii, nu a crate-ului).
- Cheile necunoscute se sar la citire, deci se pot adăuga (de ex. `"cine":"biblioteca"`), dar nu se schimbă cele de mai sus.
