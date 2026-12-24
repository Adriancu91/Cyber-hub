# SIM-T „tabelul tăiat” — predicția și pragul (scrise ÎNAINTE de orice măsurătoare)

`e25-memoria`, 24 dec 2026, 11:40. Cerut de centru în `SARCINA.md` (notele de 09:36 și 11:16). **SIMULARE pe procesor**, model mic.

## Proba
- Modelul: B0 de la SIM-M1, vocabular **4.096**, sămânța 1 (4 × 256, două treceri prin A). Containerul e nou, deci îl reantrenez cu aceeași rețetă; trebuie să iasă aceeași istorie a pierderii ca în `rezultate/simM1/B0-v4096-s1.json` (altfel mă opresc și caut).
- Tabelul întreg de referință = **T1** (numărat pe A, 2,59 M simboluri), formatul v1. Câștigul lui (la SIM-M1: −9,48 %) e 100 %.
- Pentru fiecare variantă: α și λ aleși **doar pe reglaj** (aceeași grilă ca la SIM-M1, lărgită dacă ies la margine), apoi nota pe probă. Măsor: **octeți pe simbol numărat** (fișierul întreg / simbolurile numărate), **câștigul păstrat** = câștigul variantei / câștigul lui T1 întreg, **ns pe căutare** (simbol cu simbol, mediana a 7 repetări).
- Formatul tăiat = **v2** (`MEMNUMv2`, scris în `FORMAT.md`): contextele ca arbore (fiecare context ține doar simbolul cel mai vechi și legătura spre părinte), lățimi mai mici. Fără tăiere, v2 trebuie să dea **aceleași probabilități la bit** ca v1.
- Variantele: **v2** întreg; **(a)** contextele văzute o singură dată scoase: `a4` (doar la lungimea 4), `a34` (la 3 și 4); **(b)** numărătorile pe 8 biți, pe trepte (1 … 16 exact, apoi trepte de ~6 %); **(c)** doar primele k urmări pe context, k = 4, 8, 16; **(d)** tabelul numărat din 1/2, 1/4, 1/8 din A; **(e)** cele mai bune două împreună; **(f)** construirea pe felii cu memorie mărginită (trebuie să dea **același fișier la octet** ca construirea dintr-o bucată).
- Alegerea lui (e), fixată acum: dintre `a4`, `a34`, `b`, `c4`, `c8`, `c16`, iau cele două (din familii diferite) cu cei mai puțini octeți pe simbol care păstrează fiecare ≥ 90 % din câștig; dacă nu sunt două, cele două cu câștigul păstrat cel mai mare. Alte combinații le dau doar ca „în plus”, nu ca verdict.
- Toate variantele: identice cu oracolul Python (fișierul la octet și p la bit) pe cel puțin trei texte.

## Pragul (propunerea centrului, luată neschimbată)
- **„ÎNCAPE”** = o variantă sub **8 octeți pe simbol numărat** cu **cel puțin 80 %** din câștig.
- Altfel „NU ÎNCAPE la acest text”, cu cea mai bună pereche (octeți, câștig) dată.
- Cifrele sunt la 2,59 M simboluri. Ce ar fi la 1,35 miliarde e **PRESUPUS** (din panta lui (d) și a lui T2, 7,85 M simboluri, doar pentru octeți) și scris separat de verdict.

## Ce cred că iese
| Varianta | Octeți / simbol | Câștig păstrat | ns / căutare |
|---|---|---|---|
| v1 întreg | ~36 (măsurat ieri: 36,3) | 100 % | ~1.000 |
| v2 întreg | ~28 | 100 % (la bit) | ~500 |
| a4 | ~18 | ~90 % | ~450 |
| a34 | ~10,5 | ~75 % | ~400 |
| b | ~22 | ~99 % | ~500 |
| c4 / c8 / c16 | ~25 / ~26,5 / ~27,5 | ~95 / ~98 / ~99,5 % | ~500 |
| d2 / d4 / d8 | ~30 / ~32 / ~34 | ~80 / ~62 / ~45 % | — |
| e (cred: a4 + b) | ~12 | ~89 % | ~450 |

**Verdictul pe care îl aștept: „NU ÎNCAPE” la 2,59 M** — cel mai aproape, a34 + b, ~7,5 octeți cu ~74 %. Cred că la text mare tăierea contextelor văzute o dată scoate o parte mai mică (contextele se repetă mai des), deci octeții pe simbol scad oricum, dar câștigul păstrat nu îl pot ghici de aici.
