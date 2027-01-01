# prieteni-whatsapp — a doua rulare, `--fara-titlu` (M-102 (2), 1 ian 2027)

Rularea: `primire_text` 0.2.1 (11 teste verzi), comanda din rețeta text-adrian §8, „A doua rulare”. Dosar nou pe TUF; prima ieșire și `validare.txt` rămân neatinse (suma lui `validare.txt` e aceeași înainte și după).

Față de predicția bibliotecii:

| | predicția | măsurat |
|---|---|---|
| primite / oprite | 8 / 1 (`NUME`, `CITESTE.txt`) | 8 / 1 (`NUME`) |
| fișiere de învățare | 8 | 8 |
| cuvinte | 2.163 (−8) | **2.163** |
| caractere | 9.770 (−104) | **9.770** |
| paragrafe | 69 | 69 |
| validare | 0 | 0 |
| `PRESCURTARI` | 2 | 2 |
| îndreptări spații / nevăzute / emoji | 12 / 7 / 26 | 12 / 7 / 26 |
| simboluri | scad (cifră nespusă) | 3.709 (−48) |
| `fara_titlu` | true | true |

Se potrivește la tot. `invatare_jsonl` începe cu `1e1e4de6`. De știut: câmpul `versiune` din `numaratori.json` scrie tot `0.1.0`; programul are 0.2.1, dar șirul din ieșire n-a fost mutat.

## Proba cititorului (toate cele 8 conversații)

Un cititor (subagent) pe TUF a citit toate conversațiile cuvânt cu cuvânt, după `biblioteca/CITITOR.md` și fișa raftului §5. În hub intră doar numerele; bucățile semnalate rămân în jurnalul de pe TUF.

- citite: 8 conversații, 2.163 de cuvinte;
- **curate: 2**; **mai rămâne ceva despre o persoană: 6** (codul `OAMENI`); altceva: 0;
- 18 locuri semnalate: **7 locuri** (localități sau locuri care pot arăta pe cineva) și **11 lucruri spuse despre viața unei persoane anume**;
- nume de oameni 0, telefoane 0, e-mailuri 0, adrese 0, sume 0, note școlare 0;
- două din cele 18 sunt la îndoială (un oraș mare, singur; o frază despre viață), numărate după regula „la îndoială: semnalează”;
- pe conversații: `proba-cititor-verdicte.tsv` (numerotarea e 1–8, în ordinea din fișier, fără coduri sau teme).

**Ținta era 0. Raftul nu e „gata”.** După fișa raftului §4, un fișier oprit nu se ridică de bibliotecă sau de laborator: se întoarce la centru. Jurnalul cu bucățile stă pe TUF, lângă date, și îl poate deschide doar centrul (sau Adrian).
