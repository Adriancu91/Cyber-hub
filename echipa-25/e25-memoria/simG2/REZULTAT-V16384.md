# SIM-G2, punctul (2): aceeași probă la vocabularul 16.384 — rezultatul (24 dec 2026, ~19:25)

`e25-memoria`. **SIMULARE pe procesorul containerului**, modelul comun 4 × 256, vocabular 16.384 (BPE învățat pe 3 MB din A), Wikipedia RO (CC BY-SA 4.0). Nimic de aici nu promite ceva pentru Kronos.
Predicția: `PREDICTIE-V16384.md` (commit `bceb7a692`, înaintea rulării; adaosul cu brațul de confirmare: commit `c8c12dee6`, după verdictul de la 4.096 și înaintea oricărei generări la 16.384). **Abaterea** (fereastra `i · 5` în loc de `i · 6`, fiindcă proba are doar 1.009 ferestre): scrisă la 17:42, după ce prima pornire s-a oprit la verificarea ferestrelor și înaintea oricărei generări, dar urcată în hub abia la 18:11, odată cu primele brațe. Cifrele: `../rezultate/simG2/verdict-v16384.json`, `masuri-proba-v16384.json`, `scor-v16384.json`, `gen-proba-v16384-*.json`, `iesiri16/`. Codul: `../cod/simG2_gen.py` (`--vocab 16384 --pas 5`), `simG2_mas.py`, `simG2_verdict16.py`.

## Paza
Manifestul datelor refăcut = `../rezultate/MANIFEST-v16384.json` (în afară de timpul vocabularului). B0 16.384 sămânța 1 și 2 reantrenate: **cele 10 note identice la bit** cu `../rezultate/simM1/`. Tabelul `a34 + b` la 16.384: 21.693.272 octeți (10,56 pe simbol). Scorul lui (λ = 0,4, α = 4): **−9,04 % / −9,20 %** pe probă (s1 / s2), aproape cât tabelul întreg la SIM-M1 (−9,26 / −9,43 %).

## Tabelul (200 de începuturi, media celor două semințe)
| Mod | Brațul | a1 (s1 / s2 → medie) | a2 (> 12) | b (repetări) | c (din 8) | Verdict |
|---|---|---|---|---|---|---|
| argmax | oprită | 5,83 / 6,83 → 6,33 | 4,5 | **120,5** | 0,45 | — |
| argmax | `a34 + b` simplu | 18,01 / 16,76 → **17,38 (+175 %)** | 127 | 21,5 | 0,59 | **STRICĂ (a1, a2)** |
| argmax | `c2` (frâna aleasă după regulă) | 8,56 / 9,32 → 8,94 (+41 %) | 27 | 71 | 0,50 | **STRICĂ (a1, a2)** |
| argmax | `c2 + b:k4m1` (brațul de confirmare) | 7,48 / 8,30 → **7,89 (+25 %)** | 9 (+100 %) | 72 | 0,50 | **STRICĂ (a2)** — nu se confirmă |
| 0,8 | oprită | 5,48 / 5,54 → 5,51 | 2,5 | 0 | 0,30 | — |
| 0,8 | `a34 + b` simplu | 7,83 / 7,87 → 7,85 (+42 %) | 12,5 | 0 | 0,34 | **STRICĂ (a1, a2)** |
| 0,8 | `c2` | 6,52 / 6,86 → 6,69 (+21 %) | 8,5 | 0 | 0,29 | **STRICĂ (a2)** |
| reper | continuarea adevărată | 7,58 | 12 | 0 | — | — |

Zgomotul (ca la SIM-G): argmax a1 1,00 · a2 1 · b 27; la 0,8 a1 0,29 · a2 2 · b 2. **a2 are aici un zgomot foarte mic** (memoria oprită: 5 și 4 răspunsuri), deci câteva răspunsuri în plus trec deja de 2 × zgomotul.

## Verdictul (pragul neschimbat)
- **La 16.384 memoria strică mai tare decât la 4.096:** tabelul simplu strică și la argmax (+175 %) și **și la 0,8** (+42 %; la 4.096 era +28 %, sub prag).
- **Frâna `c2`** taie mult copierea (a1 +41 % la argmax, +21 % la 0,8), dar cade la a2 la ambele moduri.
- **Brațul de confirmare `c2 + b:k4m1` nu se confirmă:** a1 +25 % (sub o treime), dar a2 de la 4,5 la 9 răspunsuri (peste 2 × zgomotul de 1) → „strică (a2)”. Și repetările nu sunt „jos”: 72 față de 120,5 (ținta era cel mult jumătate).
- În cifre absolute, copierea cu frâne rămâne **sub nivelul textului scris de oameni** (a2 9 față de 12, a1 7,9 față de 7,6); pragul compară cu modelul singur, care la 16.384 copiază foarte puțin (și buclează mult: 120 din 200 de răspunsuri).

## Ce am crezut față de ce a ieșit
- Am crezut că tabelul simplu strică la argmax la fel sau mai tare: **așa a ieșit** (+175 %). Am crezut că la 0,8 e la limită (+25–35 %): a ieșit +42 %, strică.
- Pentru `c2 + b:k4m1` am crezut „nu strică la limită, a2 nedovedit”: a ieșit a1 în interval (+25 %), dar a2 strică, fiindcă zgomotul lui a2 e aici 1, nu 12 ca la 4.096.

## Ce nu spune proba
Model mic, slab și foarte buclat la argmax; vocabularul de 16.384 e învățat pe doar 3 MB, deci nu e vocabularul lui Kronos, ci doar aceeași mărime. Fără reglaj la 16.384 (parametrii de la 4.096). Zgomotul lui a2 vine din două semințe cu 4 și 5 răspunsuri: o măsură grosieră. Un singur fel de text.
