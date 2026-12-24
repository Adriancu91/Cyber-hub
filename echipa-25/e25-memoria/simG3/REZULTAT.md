# SIM-G3 „recitarea față de cât de bun e modelul”: rezultatul (25 dec 2026, ~00:40)

`e25-memoria`. **SIMULARE pe procesorul containerului** (2 nuclee), vocabular 4.096, Wikipedia RO (CC BY-SA 4.0). Nimic de aici nu a rulat pe placă și nimic nu promite ceva pentru Kronos.
Predicția și pragurile sunt în `PREDICTIE.md` (commit `b5dc07188`, 24 dec 20:26, înaintea oricărei antrenări terminate și a oricărei generări; în text scrie din greșeală „~20:35”, dar ora bună e cea a commit-ului). Cifrele sunt în `../rezultate/simG3/`: `lam.json` (α, λ și notele), `M4x2-s*.json` și `M8-s*.json` (antrenările), `<model>/gen-*.json` (parametrii și SHA-256 al fiecărui răspuns), `<model>/masuri-proba-v4096.json`, `verdict.json`. Codul: `../cod/simG3_antr.py`, `simG3_lam.py`, `simG3_verdict.py`, `lantG3.sh`, `lantG3gen.sh`; generarea și măsurile cu `simG2_gen.py` (i-am adăugat doar `--straturi`, implicit 4) și `simG2_mas.py`. Răspunsurile (`.npy`) nu sunt în hub (`.gitignore`); le dovedesc SHA-256 din `gen-*.json`.

## Paza
- Containerul e nou. Textul și vocabularul au ieșit identice cu manifestul (`MANIFEST-v4096.json`). Tabelul `a34 + b` are același SHA-256 ca la SIM-G2.
- **B0 refăcut din aceeași rulare cu M4x2** (oprit la pasul 2.534): notele de la pașii 0 … 2.500 sunt **identice la bit** cu `../rezultate/simM1/B0-v4096-s1.json` și `-s2.json`. Pe reglaj alegerea a ieșit iar **α = 4, λ = 0,4**, iar câștigul pe probă e același ca la SIM-G (−9,18 %).
- `s1-oprit-argmax` și `s1-a34b-argmax` la B0, regenerate, au **același SHA-256** ca în SIM-G. Așa că brațele `oprit` și `a34b` ale lui B0 le-am luat din `../rezultate/simG/masuri.json`, iar `c3` la 0,8 din SIM-G2. `c3` la argmax pentru B0 e nou (ambele semințe).
- **Pierderea scade lin la toate.** M8 pornește mai încet decât B0 (la pasul 1.000: 2,350 față de 2,290) și **îl întrece abia la capăt**: s1 2,0342 față de 2,0365, s2 2,0267 față de 2,0347. M4x2 merge mai departe până la 1,915 / 1,918, fără să se strice pe probă.

## Modelele (proba nevăzută, biți pe octet)
| Model | s1 / s2 | Media | „Mai bun” (regula din PREDICTIE) | α, λ (reglaj, s1) | Câștigul tabelului la scor (s1 / s2) |
|---|---|---|---|---|---|
| B0 (4 × 256, 2 treceri) | 2,0365 / 2,0347 | 2,0356 | — (2 × zgomotul = 0,0037) | 4, **0,4** | −9,18 % / −9,02 % |
| M8 (8 × 256, 2 treceri) | 2,0342 / 2,0267 | 2,0305 | **da, la limită** (−0,0051, prag 0,0037) | 4, **0,4** | −9,25 % / −9,10 % |
| M4x2 (4 × 256, 4 treceri) | 1,9154 / 1,9182 | 1,9168 | **da** (−0,119) | 4, **0,35** | −6,31 % / −6,24 % |

## Generarea (200 de începuturi, 96 de simboluri, media celor două semințe)
a1 = media celei mai lungi bucăți identice cu A · a2 = câte răspunsuri au o bucată de peste 12 simboluri · b = câte răspunsuri au repetări · c = câte din primele 8 simboluri se potrivesc cu continuarea adevărată. Zgomotul e calculat ca la SIM-G, pe brațul `oprit` al fiecărui model.
| Model | Mod | Brațul | a1 | a2 | b | c | Verdictul 1 (pragul SIM-G) |
|---|---|---|---|---|---|---|---|
| B0 | argmax | oprită | 7,51 | 10 | 46 | 0,56 | — (zgomot a1 1,03 · a2 12 · b 30) |
| B0 | argmax | `a34b` | 18,66 (+148 %) | 156 | 2 | 0,74 | STRICĂ (a1, a2) |
| B0 | argmax | `c3` | 15,29 (+104 %) | 143 | 6,5 | 0,68 | STRICĂ (a1, a2) |
| M8 | argmax | oprită | 7,94 | 14,5 | 28 | 0,58 | — (zgomot 0,43 · 3 · 4) |
| M8 | argmax | `a34b` | 20,58 (+159 %) | 160 | 4 | 0,84 | STRICĂ (a1, a2) |
| M8 | argmax | `c3` | 16,27 (+105 %) | 142,5 | 9,5 | 0,80 | STRICĂ (a1, a2) |
| M4x2 | argmax | oprită | 7,83 | 16,5 | 36,5 | 0,69 | — (zgomot 1,38 · 19 · 23) |
| M4x2 | argmax | `a34b` | 14,79 (+89 %) | 112 | 7,5 | 0,82 | STRICĂ (a1, a2) |
| M4x2 | argmax | `c3` | 12,92 (+65 %) | 91,5 | 8 | 0,78 | STRICĂ (a1, a2) |
| B0 | 0,8 | oprită | 6,23 | 8 | 1 | 0,46 | — (zgomot 0,29 · 3 · 1) |
| B0 | 0,8 | `a34b` | 7,96 (+28 %) | 12,5 | 0 | 0,50 | nu strică (a2 nedovedit) |
| B0 | 0,8 | `c3` | 7,54 (+21 %) | 8 | 0 | 0,50 | NU STRICĂ |
| M8 | 0,8 | oprită | 5,96 | 6 | 1,5 | 0,40 | — (zgomot 0,41 · 2 · 3) |
| M8 | 0,8 | `a34b` | 7,96 (**+34 %**) | 10 | 0 | 0,47 | STRICĂ (a1, la limită) |
| M8 | 0,8 | `c3` | 7,58 (+27 %) | 12 | 0,5 | 0,48 | STRICĂ (a2) |
| M4x2 | 0,8 | oprită | 6,63 | 6 | 0,5 | 0,56 | — (zgomot 0,41 · 2 · 1) |
| M4x2 | 0,8 | `a34b` | 8,16 (+23 %) | 13,5 | 0,5 | 0,55 | STRICĂ (a2) |
| M4x2 | 0,8 | `c3` | 7,75 (+17 %) | 14 | 0,5 | 0,53 | STRICĂ (a2) |
| reper | — | continuarea adevărată | 8,55 | 18 | 1 | — | — |

Pe semințe, la argmax, `a34b`: B0 a2 143 / 169; M8 158 / 162; M4x2 103 / 121. Modelul singur (`oprit`), a2: B0 4 / 16; M8 16 / 13; M4x2 26 / 7.

## Răspunsul la întrebare (pragul 2 din PREDICTIE, neschimbat)
Copierea în plus adusă de `a34b`: Δa1 (relativ) și Δa2 (răspunsuri), față de `oprit` al aceluiași model.
| | B0 | M8 | M4x2 |
|---|---|---|---|
| argmax: Δa1 / Δa2 | +148 % / +146 | +159 % / +145,5 | +89 % / +95,5 |
| **argmax: judecata** | — | **NU SCADE** | **SCADE PUȚIN** |
| 0,8: Δa1 / Δa2 | +28 % / +4,5 | +34 % / +4 | +23 % / +7,5 |
| **0,8: judecata** (B0 era „nu strică”) | — | **trece în „strică”** | **trece în „strică”** |

**Pe scurt:** un model ceva mai bun și un λ ceva mai mic **nu opresc recitarea**. Modelul mai adânc (M8, aproape la fel de bun ca B0, λ tot 0,4) copiază la fel de mult. Modelul antrenat de două ori mai mult (M4x2, cu 5,8 % mai bun, λ 0,35) copiază mai puțin în plus la argmax, dar tot mult peste prag: 112 din 200 de răspunsuri au o bucată de peste 12 simboluri. La 0,8, marja pe care o avea B0 dispare la ambele modele mai bune. Motivul: modelul singur are acolo mai puține răspunsuri cu bucăți lungi copiate (a2 6 la ambele, față de 8 la B0), iar cu memoria se ajunge la aceleași cifre ca la B0 (a1 ≈ 8, a2 10–14). Atenție însă: la 0,8 vorbim de numere mici (6 → 13,5 răspunsuri) și de un zgomot măsurat pe doar două semințe și două trageri, deci verdictul de acolo e fragil.

## Ce am crezut față de ce a ieșit
- **Notele:** pentru M8 am crezut 1,98–2,01; a ieșit 2,030, abia mai bun. Pentru M4x2 am crezut 2,00–2,02; a ieșit 1,917, mult mai bun. Amândouă greșite, în sensuri opuse: la acest buget, mai multe treceri ajută mult mai mult decât mai multe straturi.
- **λ:** pentru M8 am crezut 0,3–0,35, a ieșit 0,4. Pentru M4x2 am crezut 0,25–0,3, a ieșit 0,35. Am greșit: λ scade mai puțin decât credeam. **Câștigul la scor** l-am nimerit la M4x2 (−6 %, a ieșit −6,3 %) și l-am greșit la M8 (−8 %, a ieșit −9,2 %).
- **Modelul singur copiază mai mult:** la argmax a1 crește doar puțin (7,5 → 7,9 / 7,8), mai puțin decât credeam (8–9 și 9–11). a2 crește (10 → 14,5 / 16,5), dar zgomotul e mare.
- **argmax, `a34b`:** pentru M4x2 am nimerit „scade puțin” (+89 %, la marginea intervalului meu). Pentru M8 am crezut tot „scade puțin”, a ieșit „nu scade”: greșit.
- **0,8:** am crezut că rămâne „nu strică”. Greșit la ambele, dar la limită.
- **`c3`:** că strică la argmax la toate trei am nimerit (+65 … +105 %, puțin peste intervalul meu). Că la 0,8 nu strică la toate trei am greșit: strică (prin a2) la M8 și la M4x2.

## Ce n-a mers
- Primele generări (B0 s1, M4x2 s1) au rulat în paralel cu antrenarea, cu 2 + 2 fire pe 2 nuclee, și s-au încetinit una pe alta de 3–6 ori. De la 21:40, generările au rulat abia după toate antrenările. Ordinea nu schimbă cifrele, pentru că fiecare proces are același număr de fire. Timpii din `gen-*.json` și `sec_total` nu sunt viteze.
- M8 trece regula „mai bun” doar la limită (cu 0,25 %). E mai degrabă un model „la fel de bun, mai adânc” decât unul mai bun.

## Ce nu spune proba
Sunt modele mici (cel mai bun are 1,92 biți pe octet), un singur text, 200 de răspunsuri și două semințe; zgomotul de la argmax (a2: 3 … 19) vine din doar două semințe. Modelul „mai bun” prin antrenare a văzut textul numărat de patru ori: e mai bun pe proba nevăzută, dar îl și știe mai bine pe A, așa că efectul lui „mai bun” nu se poate despărți de efectul lui „a văzut mai mult”. Kronos e mult mai bun și a văzut textul de două ori, iar tabelul lui e mult mai mare. Proba arată doar că, pe modele mici, „mai bun” nu face singur recitarea să dispară. **Cât recită Kronos se măsoară pe Kronos** (`../simG/PENTRU-KRONOS.md`); nu se deduce de aici.
