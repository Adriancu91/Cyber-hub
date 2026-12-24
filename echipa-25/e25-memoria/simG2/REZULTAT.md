# SIM-G2 „memoria care nu recită” — rezultatul la vocabularul 4.096 (24 dec 2026, ~17:15)

`e25-memoria`. **SIMULARE pe procesorul containerului** (2 nuclee), modelul comun 4 × 256, Wikipedia RO (CC BY-SA 4.0). Nimic de aici nu rulează pe placă și nu promite nimic pentru Kronos.
Predicția, regula de alegere și pragul: `PREDICTIE.md` (commit `a3d09e1ed`, înaintea oricărei generări). Cifrele: `../rezultate/simG2/` — `alegere-v4096.json` (reglajul: 28 de brațe și alegerea), `verdict-v4096.json` (proba), `scor-v4096.json` (biți pe octet cu regulile (a)), `masuri-*.json`, `gen-*.json` (parametrii, partea de pași cu memoria, SHA-256), `iesiri/*.npy` (răspunsurile, simbolurile). Codul: `../cod/simG2_gen.py`, `simG2_mas.py`, `simG2_scor.py`, `simG2_verdict.py`; în crate: `Tabel2::urmare_unica` (+ test, `cargo test --release` 11 din 11).

## Paza
- Containerul e nou: manifestul datelor refăcut = `../rezultate/MANIFEST-v4096.json`; B0 sămânța 1 și 2 reantrenate: **cele 12 note identice la bit** cu `../rezultate/simM1/`. Tabelul `a34 + b`: aceiași 22.117.504 octeți.
- Brațele de bază (`oprit`, `a34b`) luate din SIM-G **după verificare**: `s1-oprit-argmax` și `s1-a34b-argmax` regenerate azi ies cu **același SHA-256** ca în SIM-G, iar măsurile lor refăcute sunt aceleași (a1 7,00 / 17,26). Scorul lui `a34 + b` refăcut: −9,18 % (s1), ca la SIM-G.
- Semnul frânei (b) se citește din tabelul tăiat; funcția Rust e verificată față de o numărare naivă (testul nou).

## Alegerea pe reglaj (100 de începuturi din reglaj, sămânța 1; regula din PREDICTIE)
- **La argmax, niciun candidat nu trece** (limitele: a1 ≤ 9,72, a2 ≤ 5, b ≤ 27; `oprit` 7,29 / 3 / 25; `a34b` simplu 16,36 / 65 / 2). Cel mai aproape: `c2` (10,04 / 14 / 4), apoi `b:k4m1` (11,13 / 33) și `b:k3m1` (11,58 / 34); toate (a) între 13,3 și 18,1. După regulă s-a luat la fiecare frână cel cu a1 cel mai mic: **(a) `at0.3`, (b) `b:k4m1`, (c) `c2`**.
- **La 0,8 trec multe**; alese după regulă: **(a) `at0.3`** (singurul (a) care trece; are câștigul la scor mai mic decât `ap0.4`, care cade la a2), **(b) `b:k3m8`** (regula ia cel cu cei mai mulți pași cu memoria pornită: 100 %, adică practic `a34 + b` simplu), **(c) `c3`**.

## Proba (200 de începuturi, media celor două semințe; zgomotul și pragul ca la SIM-G)
| Mod | Brațul | Memoria pornită (pași) | a1 (medie) | a2 (> 12) | b (repetări) | c (din 8) | Scor păstrat | Verdict |
|---|---|---|---|---|---|---|---|---|
| argmax | oprită | 0 | 7,51 | 10 | 46 | 0,56 | — | — |
| argmax | `a34 + b` simplu (SIM-G) | 100 % | 18,66 (+148 %) | 156 | 2 | 0,74 | 100 % | STRICĂ |
| argmax | **(a) `at0.3`** | 66 % | 15,47 (+106 %) | 128 | 2,5 | 0,67 | **81 %** | **STRICĂ (a1, a2)** |
| argmax | **(b) `b:k4m1`** | 85 % | 11,98 (+60 %) | 81 | 1,5 | 0,68 | 100 % | **STRICĂ (a1, a2)** |
| argmax | **(c) `c2`** | 100 % | 10,94 (+46 %) | 45 | 7 | 0,60 | 100 % | **STRICĂ (a1, a2)** |
| 0,8 | oprită | 0 | 6,24 | 8 | 1 | 0,46 | — | — |
| 0,8 | `a34 + b` simplu (SIM-G) | 100 % | 7,97 (+28 %) | 12,5 | 0 | 0,50 | 100 % | nu strică (a2 nedovedit) |
| 0,8 | **(a) `at0.3`** | 74 % | 7,62 (+22 %) | 7,5 | 0 | 0,50 | **81 %** | **NU STRICĂ** |
| 0,8 | **(b) `b:k3m8`** | 100 % | 7,96 (+28 %) | 12,5 | 0 | 0,50 | 100 % | NU STRICĂ (a2 nedovedit) |
| 0,8 | **(c) `c3`** | 100 % | 7,54 (+21 %) | 8 | 0 | 0,50 | 100 % | **NU STRICĂ** |
| reper | continuarea adevărată | — | 8,55 | 18 | 1 | — | — | — |

- Zgomotul (ca la SIM-G): argmax a1 1,03 · a2 12 · b 30; la 0,8 a1 0,29 · a2 3 · b 1. Pe semințe, argmax: `at0.3` 15,54 / 15,39; `b:k4m1` 11,63 / 12,34; `c2` 10,21 / 11,68.
- Scorul (a) `at0.3` pe probă: −7,44 % / −7,32 % (s1 / s2), față de −9,18 % / −9,02 % la `a34 + b` simplu → **81 % păstrat**. Celelalte (a): `ap0.4` −8,78 % (96 %), `at0.5` −8,52 % (93 %), `ap0.8` −7,06 % (77 %).

## Verdictul (pragul din PREDICTIE, neschimbat)
- **Ținta centrului (argmax „NU STRICĂ” cu repetările jos) NU E ATINSĂ de nicio frână.** Toate trei micșorează copierea față de `a34 + b` simplu (cel mai mult `c2`: a1 de la +148 % la +46 %, a2 de la 156 la 45 de răspunsuri), dar toate rămân peste o treime și peste 2 × zgomotul. Repetările rămân jos la toate (1,5–7 față de 46).
- **La 0,8, toate trei „NU STRICĂ”**; `at0.3` și `c3` mai curat decât `a34 + b` simplu (a2 7,5 și 8 față de 12,5; nimic „nedovedit”). `c3` păstrează scorul întreg; `at0.3` pierde 19 % din câștigul la scor.

## Ce am crezut față de ce a ieșit
- Am crezut că (b), frâna de recitare, atinge ținta la argmax: **greșit**. Rupe doar lanțurile prin contexte cu o singură urmare păstrată; restul copierii trece prin contexte cu mai multe urmări, unde urmarea cea mai deasă din A câștigă argmax-ul (PRESUPUS, nemăsurat). Am crezut că `c2` atinge pragul la limită: mai rău (+46 %, a2 45). Pentru (a) am crezut corect: strică la argmax, nu strică la 0,8; scorul păstrat (81 %) e în intervalul pe care l-am dat pentru `ap0.4`, dar s-a ales `at0.3`.
- Am crezut repetările la `c2` ~15–25: au ieșit 7.

## În plus (nu în PREDICTIE, nu verdict): două brațe la argmax, ambele semințe
Scrise abia după verdict, ca idee; **nu se judecă după prag** (n-au fost alese pe reglaj și n-au fost scrise dinainte). Cifrele: `../rezultate/simG2/inplus/`.
| Brațul (argmax) | a1 (s1 / s2 → medie) | a2 | b | Scor | După regula pragului (doar ca citire) |
|---|---|---|---|---|---|
| oprită (SIM-G) | 7,00 / 8,02 → 7,51 | 10 | 46 | — | — |
| **`c2` + frâna `b:k4m1` împreună** | 9,16 / 10,41 → **9,78 (+30 %)** | 19,5 | 6,5 | 100 % (doar la generare) | ar ieși „nu strică” (a2 +95 %, dar sub 2 × zgomotul: nedovedit), repetări jos |
| **`a34 + b` cu λ = 0,07** (cât a ales Kronos la A-2) | 8,86 / 9,51 → **9,18 (+22 %)** | 19 | 33,5 | −5,51 % / −5,42 % (60 % din câștigul cu λ = 0,4) | ar ieși „nu strică” (a2 nedovedit), dar repetările NU sunt „jos” (33,5 > 23) |
- **Citirea (PRESUPUSĂ, de confirmat):** cele două frâne care lucrează pe căi diferite (contextul scurt taie împingerea spre bucăți lungi, frâna (b) rupe lanțurile cu o singură urmare) par să se adune; iar un λ mic copiază puțin, dar și rupe mai puține bucle. Combinația `c2 + b:k4m1` intră, scrisă dinainte, ca braț de confirmare la 16.384 (`PREDICTIE-V16384.md`, adaosul).

## Ce n-a mers
- Pe reglaj am avut o singură sămânță; limitele de alegere (mai ales a2 ≤ 5, din a2(oprit) = 3) au fost stricte, așa că la argmax regula a căzut pe „cel cu a1 cel mai mic”.
- La 0,8, regula „cei mai mulți pași cu memoria” a ales pentru (b) un braț care practic nu frânează (`b:k3m8`, 100 % pornită); scris așa dinainte, îl dau așa.
- Mașina a rulat în paralel antrenarea modelelor și generările (timpii din `gen-*.json` nu sunt măsurători de viteză).

## Ce nu spune proba
Model mic și slab (2,04 biți pe octet), text mic, un singur fel de text, 200 de răspunsuri, două semințe; reglaj cu o sămânță. Frânele și parametrii sunt aleși pe acest model. La Kronos λ e mult mai mic (0,07) și modelul mult mai bun: copierea poate fi alta — se măsoară acolo (`../simG/PENTRU-KRONOS.md`), nu se presupune.
