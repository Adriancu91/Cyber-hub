# SIM-G „ce face memoria cu textul scris de model” — rezultatul (24 dec 2026, ~13:55)

`e25-memoria`. **SIMULARE pe procesorul containerului** (2 nuclee), modelul comun 4 × 256, vocabular 4.096, Wikipedia RO (CC BY-SA 4.0). Nimic de aici nu rulează pe placă și nu promite nimic pentru Kronos.
Predicția și pragul: `PREDICTIE.md` (commit `767909efb`, înaintea oricărei generări). Cifrele: `../rezultate/simG/` — `masuri.json` (toate măsurile, cu lungimile pe fiecare răspuns), `verdict.json` (zgomotul, mediile, judecata), `gen-*.json` (fiecare braț: parametrii și SHA-256 al ieșirii), `castig-lambda.json`. Codul: `../cod/simG_gen.py` (generarea), `simG_mas.py` (măsurile), `simG_verdict.py` (pragul), `simG_verif.py` (verificarea măsurii (a)); legătura C pentru tabelul v2: `../numarari/legatura/src/lib.rs` (`nm2_*`).

## Paza
- B0 sămânța 1 și 2, reantrenate azi: **toate cele 12 note, identice la bit** cu `rezultate/simM1/B0-v4096-s1.json` / `-s2.json` (`rezultate/simG/B0-*-reantrenat.json`). Manifestul datelor refăcut = cel din `rezultate/MANIFEST-v4096.json`. Tabelele refăcute au aceiași octeți ca la SIM-T (94.201.040 și 22.117.504); câștigul lui a34 + b pe probă iese iar −9,18 % (`castig-lambda.json`).
- Măsura (a) (cea mai lungă bucată din A) verificată față de un oracol independent (dispersie pe ferestre + confirmare exactă) pe 12 bucăți, 4 cu bucăți lungi lipite din A: 12 din 12 egale.
- Cu memoria oprită nu se cheamă deloc tabelul (brațul „oprit” = modelul singur).

## Tabelul (media celor două semințe ale modelului; 200 de răspunsuri × 96 de simboluri)
| Mod | Memoria | a1: cea mai lungă bucată din A (medie) | a2: răspunsuri cu bucată > 12 | b: răspunsuri cu repetări | c: potrivite din primele 8 | Verdict |
|---|---|---|---|---|---|---|
| argmax | oprită | 7,51 | 10 | 46 | 0,56 | — |
| argmax | T1 întreg (v1) | **18,79 (+150 %)** | **168** | 1,5 | 0,77 | **STRICĂ (a1, a2)** |
| argmax | **T1 tăiat a34 + b** | **18,66 (+148 %)** | **156** | 2 | 0,74 | **STRICĂ (a1, a2)** |
| 0,8 | oprită | 6,24 | 8 | 1 | 0,46 | — |
| 0,8 | T1 întreg (v1) | 8,34 (+33,7 %) | 11 (+38 %) | 0 | 0,52 | **STRICĂ (a1)**, la limită |
| 0,8 | **T1 tăiat a34 + b** | 7,97 (+27,7 %) | 12,5 (+56 %) | 0 | 0,50 | **NU STRICĂ** (a2 peste o treime, dar sub 2 × zgomotul: nedovedit) |
| reper | continuarea adevărată (text scris de oameni) | 8,55 | 18 | 1 | — | — |

- **Zgomotul** (|sămânța 1 − sămânța 2| la memoria oprită; la 0,8 și |trageri 1 − trageri 2|): argmax a1 1,03 · a2 12 · b 30; la 0,8 a1 0,29 · a2 3 · b 1. Pe semințe, argmax: a1 7,0 / 8,0 oprită → 18,0 / 19,5 (v1) și 17,3 / 20,1 (a34 + b); a2 4 / 16 → 158 / 178 și 143 / 169.
- **Verdictul principal (tabelul tăiat `a34 + b`, cel de legat): la argmax memoria STRICĂ — copiază mult din textul numărat; la temperatura 0,8 nu strică după prag** (a1 +28 %, sub o treime; a2 crește, dar în zgomot). Tabelul întreg strică și la 0,8, la limită (+33,7 % față de pragul de 33,3 %).

## Ce iese, pe scurt
1. **La argmax, memoria face modelul să recite textul de învățare.** 78–84 % din răspunsuri conțin o bucată de peste 12 simboluri identică cu A (față de 5 % fără memorie și 9 % la textul scris de oameni); bucata medie e de ~2,5 ori mai lungă. Explicația probabilă: argmax urmează mereu cea mai probabilă urmare, iar la un context văzut, tabelul (λ = 0,4) o face pe cea numărată mai probabilă decât orice altceva, pas după pas.
2. **Repetările aproape dispar** (46 → 1,5–2 răspunsuri la argmax): tabelul rupe buclele modelului slab. Aici memoria ajută.
3. **Potrivirea cu continuarea adevărată crește** (0,56 → 0,74–0,77 din primele 8 la argmax; 0,46 → 0,50–0,52 la 0,8).
4. **La 0,8** copierea crește cu ~28–34 % și rămâne **sub nivelul textului scris de oameni** (a1 8,0–8,3 față de 8,55; a2 11–12,5 față de 18): Wikipedia se repetă singură (formule, liste), iar memoria duce generarea spre acel nivel, nu peste el.
5. **Tabelul tăiat se poartă ca cel întreg**, puțin mai cuminte (scoate tocmai contextele văzute o dată, cele care ar duce la copii lungi).

## În plus (nu verdict): λ mai mic la generare, doar sămânța 1, argmax, tabelul tăiat
| λ | câștig pe probă (biți pe octet) | a1 | a2 | b |
|---|---|---|---|---|
| 0 (oprită) | 0 | 7,00 | 4 | 61 |
| 0,1 | −6,39 % | 9,84 (+41 %) | 18 | 37 |
| 0,2 | −8,13 % | 11,70 (+67 %) | 63 | 13 |
| 0,4 (ales pe reglaj) | −9,18 % | 17,26 (+147 %) | 143 | 3 |
Și λ = 0,1 trece de o treime la argmax. Brațul λ = 0,2 a rulat cu 1 fir în loc de 2 (alt drum al calculului în model; diferențe de ultimul bit posibile). O singură sămânță: de citit ca tendință.

## Ce am crezut față de ce a ieșit
- Am crezut „strică la argmax prin copiere, nu strică la 0,8” — **așa a ieșit**, dar mult mai tare la argmax decât credeam (+150 %, nu +35 %; 156–168 de răspunsuri, nu ~60).
- Am crezut repetările ~neschimbate: **au aproape dispărut**. Am crezut modelul singur mai buclat (~50 %; a ieșit 23 %) și mai copiator (a1 ~8, a2 ~15 %; a ieșit 7,5 și 5 %).

## Ce n-a mers
- Prima rulare a măsurilor a luat doar brațele gata la pornire; restul s-au măsurat la o a doua și a treia rulare (aceleași fișiere, verificate prin SHA-256 din `gen-*.json`).
- Timpii din `gen-*.json` nu sunt măsurători de viteză: brațele au rulat în paralel cu antrenarea.

## Ce nu spune proba
- Model mic și slab (2,04 biți pe octet), text mic (2,59 M simboluri), un singur fel de text, 200 de răspunsuri, două semințe. La Kronos (12 × 768, 1,35 miliarde de simboluri, λ al lui) copierea poate fi alta: modelul mare știe singur mai mult, iar tabelul mare are mai multe urmări pe context.
- „Copiere” = bucată identică de simboluri în A; nu spune dacă bucata e o expresie fixă, un nume sau un paragraf recitat. Nimic despre conversație (N1), despre siguranța textului sau despre placă.
- **Ce s-ar putea face (neîncercat):** la generare, λ mai mic sau dependent de context, ori memoria doar la tragerea cu temperatură; de măsurat pe Kronos înainte de legare, nu de presupus.
