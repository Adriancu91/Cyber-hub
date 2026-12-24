# SIM-T, adaos: „c reparat” — rezultatul (24 dec 2026, ~13:20)

`e25-memoria`. **SIMULARE pe procesorul containerului.** Predicția: `PREDICTIE-CM.md` (commit `34cd66de5`, înaintea cifrelor). Cifrele: `../rezultate/simT/eval-cm.json` (copia lui `eval.json` cu variantele noi adăugate). Codul: steagul `masa` în `../numarari/src/v2.rs`, oracolul `../oracol/numarari_ref2.py`, `../cod/simT_eval.py`; formatul: `../FORMAT.md` (bitul 4).

## Paza
- B0 sămânța 1 reantrenat în containerul nou: toate cele 12 note identice la bit cu `rezultate/simM1/B0-v4096-s1.json`; B0 pe probă și pe reglaj = cele din `eval.json` la bit.
- Rust = oracolul la bit pe 3 texte × 5 tăieri (`-`, `p4`, `p4,m`, `p8,m`, `s3,p8,t,m`): fișierul la octet, feliile unite = construirea dintr-o bucată, p la bit (3 α × 20.000), distribuția întreagă (`rezultate/simT/identic3.json`, `toate_identice: true`). `cargo test --release`: 10 din 10 (testul nou: `masa_fara_primele_nu_schimba_nimic`).
- Cu λ = 0, nota = B0 la toate variantele noi.

## Tabelul (păstrat = față de v1 întreg, −9,56 %; α, λ aleși pe reglaj)
| Varianta | Octeți / simbol | Câștig | Păstrat (înainte, fără masă) | Tabelul singur, biți/octet | ns / căutare | Credeam |
|---|---|---|---|---|---|---|
| cm4 | 27,57 | −7,43 % | **77,7 %** (74,8 %) | 2,53 (4,52) | 703 | 93 % |
| cm8 | 28,38 | −8,17 % | **85,5 %** (83,0 %) | 2,43 (4,25) | 938 | 97 % |
| cm16 | 29,03 | −8,72 % | **91,2 %** (88,7 %) | 2,44 (3,68) | 897 | 99 % |
| a34 + b + cm4 | **7,07** | −6,83 % | **71,4 %** | 2,59 | 455 | 89 % |
| a34 + b + cm8 | **7,48** | −7,70 % | **80,5 %** (77,8 %) | 2,51 (4,25) | 520 | 92 % |
| a34 + b + cm16 | **7,80** | −8,28 % | **86,7 %** | 2,44 | 714 | — |
| (reper SIM-T) a234 + b | 7,29 | −8,92 % | 93,3 % | 2,42 | 669 | — |

## Ce iese
- **Reparația ține ce promitea la tabelul singur** (de la 4,25 la 2,43 biți pe octet la c8: nu mai e „prea sigur”), **dar câștigul amestecat crește puțin**: +2,5–3 puncte. Predicția mea (93–99 %) a fost greșită: urmările tăiate (cele rare) contează pentru amestec, iar coborârea nu le înlocuiește.
- După pragul neschimbat („încape” = sub 8 octeți cu ≥ 80 %): **a34 + b + cm8 încape, la limită (7,48 o., 80,5 %)**, iar **a34 + b + cm16 încape (7,80 o., 86,7 %)**.
- **Dar varianta din SIM-T a234 + b (7,29 o., 93,3 %) rămâne mai bună decât orice combinație cu cm**: mai puțini octeți și mai mult câștig. Concluzia practică: tăierea „primele k”, chiar reparată, e mai proastă decât scoaterea contextelor văzute o dată de la lungimea 2. Pentru Kronos rămân de propus `s2,t` (sau `s3,t` dacă e loc).
- Ns: variantele cu cm sunt ușor mai rapide sau la fel (zgomot ±30 %).

## Ce nu spune
Un model mic (2,04 biți pe octet), text mic, vocabular 4.096, o sămânță; nimic despre Kronos sau placă. La sfârșitul rulării, verificarea „v2 = v1” din `simT_eval.py` a căzut fiindcă fișierul v1 nu fusese refăcut în containerul nou (nu ține de variantele noi; ea a trecut la SIM-T, `eval.json`).
