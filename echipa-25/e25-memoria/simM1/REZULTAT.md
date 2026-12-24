# SIM-M1 — proba vocabularului: rezultatul (24 dec 2026, ~10:55)

`e25-memoria`. **SIMULARE pe procesorul containerului** (2 nuclee), model mic 4 × 256, Wikipedia RO (CC BY-SA 4.0). Nimic de aici nu rulează pe placă și nu promite nimic pentru Kronos.
Predicția și pragul: `PREDICTIE.md` (commit `443ee1c1d`, înaintea oricărei antrenări). Cifrele brute: `../rezultate/simM1/` (`B0-v*-s*.json` = antrenările, `eval-v4096.json`, `eval-v16384.json` = amestecul). Codul: `../cod/simM1_antr.py`, `../cod/simM1_eval.py`, `../cod/lantM1.sh`.

## Verdictul (pragul din SARCINA, neschimbat)
**La 16.384, câștigul lui T1 = −9,35 %** (media semințelor: −9,26 % și −9,43 %); zgomotul B0 = 0,10 %, deci câștigul e de ~90 de ori zgomotul. Pragul cerea ≥ 2 % și peste 2 × zgomotul → **„RĂMÂNE la vocabular mare”.**
La 4.096, în aceleași condiții, T1 dă −9,48 %: **vocabularul de 4 ori mai mare n-a micșorat câștigul** (−9,48 % → −9,35 %, diferență cât zgomotul).

## Paza liniei de bază
- Pierderea pe probă scade lin la toate patru (cea mai mare urcare între două note: niciuna; toate pașii de 250 coboară). Nu e plafonată: între pașii 2.250 și 2.500 a mai scăzut ~1,5 % la 4.096 — e „două treceri”, cum cere proba, nu un model terminat.
- B0 la 4.096, sămânța 1, are 2,037 la pasul 2.534; B0 din e25-sim-a (aceeași rețetă) avea 2,040 la pasul 2.550. **Se potrivește.**
- Antrenarea tăiată în bucăți de 1.000 de pași, reluată din starea completă: la pasul 250 și 1.000, rularea reluată a dat **aceleași cifre la bit** ca prima rulare (2,494518206936… și 2,202848367554…).
- Cu λ = 0 nota e **exact** B0 (verificat în program, la toate cele 8 combinații vocabular × sămânță × tabel).
- O singură mărime de model, deci încrucișarea „mare față de mic” nu se aplică.

## Tabelul (biți pe octet pe toată proba, 133 de articole nevăzute; α, λ aleși doar pe reglaj)
| | B0 s1 / s2 | Zgomot | T1 s1 / s2 | **Câștig T1** | T2 s1 / s2 | Câștig T2 | α / λ ales (T1; T2) |
|---|---|---|---|---|---|---|---|
| **4.096** | 2,0365 / 2,0347 | 0,09 % | 1,8419 / 1,8435 | **−9,48 %** | 1,7463 / 1,7471 | −14,19 % | 4 / 0,4; 8 / 0,55 |
| **16.384** | 2,0480 / 2,0459 | 0,10 % | 1,8583 / 1,8530 | **−9,35 %** | 1,7549 / 1,7510 | −14,36 % | 4 / 0,4; 8 / 0,55 și 0,5 |

- Ambele semințe au ales aceleași α și λ (în afară de λ-ul lui T2 la 16.384: 0,55 / 0,5).
- La T2, α a căzut întâi la marginea grilei (8); programul a lărgit grila pe reglaj (până la 64) înainte de probă, iar 8 a rămas cel mai bun. La T1 nicio lărgire.
- **Tabelul singur** (fără model): T1 2,41 / 2,40; T2 2,11 / 2,12 — mai slab decât modelul la ambele vocabulare.
- Textul: A = 8 MB (2,59 M simboluri la 4.096; 2,06 M la 16.384); plus = 16 MB necitit de model (T2 = A + plus).

## Unde ajută T1 (media semințelor)
| Ținta | 4.096: din poziții / câștig / parte din câștig | 16.384: din poziții / câștig / parte din câștig |
|---|---|---|
| Continuare de cuvânt (fără spațiu în față) | 51 % / −18,2 % / **80 %** | 41 % / −20,3 % / **74 %** |
| Început de cuvânt | 33 % / −3,2 % / 13 % | 41 % / −3,7 % / 17 % |
| Nume (literă mare) | 11 % / −3,6 % / 5 % | 14 % / −4,6 % / 9 % |
| Cifre | 4 % / −2,0 % / 1 % | 5 % / −1,9 % / 1 % |

| Context de 12 simboluri | 4.096: poziții / T1 / T2 | 16.384: poziții / T1 / T2 |
|---|---|---|
| văzut în A | 2,3 % / −59 % / −64 % | 1,6 % / −65 % / −69 % |
| nevăzut | 97,7 % / **−8,8 %** / −13,5 % | 98,4 % / **−8,8 %** / −13,9 % |

## Ce am crezut față de ce a ieșit
| | Credeam | A ieșit |
|---|---|---|
| B0 4.096 / 16.384 | ~1,95 / ~1,85 | 2,036 / 2,047 (ambele mai slabe; 16.384 nu e mai bun pe octet) |
| zgomot | 0,3 / 0,4 % | 0,09 / 0,10 % |
| T1 4.096 | −8 % | −9,5 % |
| **T1 16.384** | **−4 %** („scade la jumătate”) | **−9,35 % (nu scade)** — am greșit |
| T2 4.096 / 16.384 | −15 / −10 % | −14,2 / −14,4 % |
| partea „continuare” din câștigul T1 | 65 / 45 % | 80 / 74 % |

De ce n-a scăzut (PRESUPUS, nemăsurat): vocabularul de 16.384 e învățat pe doar 3 MB de text, deci tot taie multe cuvinte — 41 % din ținte sunt încă bucăți de cuvânt (51 % la 4.096). Iar contextul de 4 simboluri acoperă la 16.384 mai mult text (simbolurile sunt mai lungi), ceea ce compensează.

## Ce n-a mers
- **Prima bucată de antrenare s-a pierdut:** un `git pull --rebase` în hub a recreat dosarul `cod/` din care rula procesul, iar procesul n-a mai putut scrie. Am mutat rularea într-o copie a codului din afara hub-ului și am reluat de la zero (rezultatele de mai sus sunt toate din rularea a doua).
- **O bucată a durat peste 20 de minute:** prima bucată din B0 4.096 s2 a ținut 25 de minute, pentru că am rulat în paralel căutarea vecinilor de la pasul 4. Celelalte bucăți: 9–14 minute.
- Vocabularul de 16.384 e mare față de textul din care e învățat (3 MB); n-am făcut o variantă cu vocabularul învățat pe mai mult text.

## Ce nu spune proba
- Modelul e **slab** (2,04 biți pe octet; Kronos are ~1,24): un model mai bun lasă mai puțin de câștigat. Raportul ideii (`idei/2026-12-23-adrian-memoria-numarata/RAPORT-PASUL-2.md`) a văzut T1 scăzând de la −9,3 % la −4,8 % când modelul a urcat de la 1,63 la 1,44 biți pe octet. Proba de aici răspunde doar la „vocabularul mare topește câștigul?” — **nu îl topește, la acest model**; nu spune cât rămâne la un model bun.
- Fereastra e de 128, nu de 512; un singur text (Wikipedia RO); A de doar 8 MB.
- Nimic despre placă, despre viteza lui Kronos sau despre conversație.
