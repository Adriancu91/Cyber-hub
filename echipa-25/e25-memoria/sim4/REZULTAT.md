# Pasul 4 — numărări + vecini împreună: rezultatul (24 dec 2026, ~11:05)

`e25-memoria`. **SIMULARE pe procesorul containerului** (2 nuclee), model mic 4 × 256, vocabular 4.096, Wikipedia RO (CC BY-SA 4.0). Pragul și predicția: `PREDICTIE.md` (commit `29a767467`, înaintea rulării). Cifrele: `../rezultate/sim4/note.json`. Codul: vecinii cu `e25-sim-b/cod/sim6.py` rulat neschimbat (`../cod/lant4.sh`), amestecul în `../cod/sim4_note.py`.

## Verdictul (pragul meu, scris dinainte)
**„SE SUPRAPUN.”** Împreună, numărările și vecinii dau −11,4 %, față de −10,1 % numărările singure: vecinii mai adaugă doar **16 %** din propriul câștig (pragul pentru „se adună în parte” cerea cel puțin 25 %). În plus, adaosul (0,026 biți pe octet) e chiar la granița de 2 × zgomotul (0,026).

| Brațul (magazia / tabelul = doar A) | s1 | s2 | Câștig mediu (biți pe octet) | Câștig mediu |
|---|---|---|---|---|
| B0 (fără nimic) | 2,0537 | 2,0666 | — | — |
| **N** = doar numărările (T1) | 1,8469 | 1,8562 | 0,209 | **−10,1 %** |
| **K** = doar vecinii (SIM-6) | 1,8921 | 1,8962 | 0,166 | **−8,1 %** |
| **N + K** | 1,8216 | 1,8292 | 0,235 | **−11,4 %** |

- Zgomotul (cele două semințe, aceleași 20.480 de poziții): 0,013 biți pe octet (0,63 %; pe toată proba era 0,09 %).
- Aleși pe reglaj: N: α = 4, λ = 0,45 (ambele semințe). K: k = 64, τ = ¼ și ½ × mediana, λ = 0,4 și 0,45. N + K: λ_N = 0,35, λ_K = 0,2 (ambele semințe) — fiecare cântărește mai puțin când sunt împreună.
- Paza: cu λ_N = λ_K = 0 nota e exact B0 (ambele semințe). Țintele lui `sim6.py` sunt aceleași cu ale mele (verificat în program).

## Ce am crezut față de ce a ieșit
| | Credeam | A ieșit |
|---|---|---|
| G_N | ~−8 % | −10,1 % |
| G_K | ~−6 % | −8,1 % |
| G_NK | G_max + 0,35·G_min → „se adună în parte” | G_max + 0,16·G_min → **„se suprapun”** |
| λ_N mai mic împreună | da | da (0,45 → 0,35) |

## Ce n-a mers / limite
- **k a ieșit la marginea grilei (64)**, ca la SIM-6 și SIM-6b, iar τ = ¼ (marginea de jos) la sămânța 1. `sim6.py` păstrează doar 64 de vecini, deci k nu se putea lărgi fără altă căutare. Vecinii singuri pot fi puțin mai buni decât aici; asta ar putea muta puțin verdictul, dar nu de la 16 % la 75 %.
- Doar un sfert din probă (160 de ferestre), din cauza timpului de căutare (~2,5 minute pe 10.240 de întrebări, pe 2,59 M chei).
- Doar vocabularul de 4.096 și doar magazia A (fără text în plus). Cu text în plus (cum e T2 sau magazia „A + B” din SIM-6b) proba n-a fost făcută.

## Ce înseamnă (pentru centru)
La acest model mic, cele două memorii prind **mai ales același lucru** (textul A, pe care modelul l-a citit de două ori). Dintre ele, tabelul de numărări e și mai bun (−10,1 % față de −8,1 %) și mult mai ieftin: ~1 µs pe căutare și ~92 MB, față de ~2,5 minute pentru 10.240 de căutări exacte și 1,33 GB de chei pentru vecini (măsurat aici, pe 2 nuclee). **Nu spune nimic despre Kronos** sau despre un model mai bun.
