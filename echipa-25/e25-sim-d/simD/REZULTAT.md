# SIM-D — conversația în răcire — REZULTAT (SIMULARE pe procesor, model 4 × 256, lumea fictivă a probei D)

**Pe scurt (2026-12-24 15:30): la prag NU TRECE.** Cu aceleași întrebări văzute, mutarea a 2/3 din ele în răcire (b) dă în medie
**21,5 %** pe oamenii nevăzuți, față de **24,4 %** când întrebările stau la fel în toată rularea (a) — adică puțin **mai rău**, nu mai
bine; diferența (−2,9 puncte) e mult sub zgomotul dintre semințe (10,5 puncte), deci după regula comună: **(b) față de (a) nedovedit**.
Ce se vede limpede: **amândouă amestecurile bat de ~3 ori etapa separată de la capăt (c), 7,8 %**, iar etapa separată strică
textul învățat (memoria biografiilor cade de la ~100 % la ~10 %).

Totul e SIMULARE pe un procesor cu 2 fire, pe un model mic (4 × 256, vocabular 1.776 făcut din textul lumii) și pe o lume
inventată (`genereaza.py`, sămânța 2026, 2.000 de oameni × 6 atribute): nu promite nimic pentru Kronos și nu spune nimic despre placă.
Predicția și adaosul (scrise înaintea cifrelor lor): `PREDICTIE.md`. Tabelul se reface cu `python3 analiza.py` (ieșirea:
`analiza-rezultat.txt`); cifrele: `rezultate/<braț><sămânță>.json` (+ `-pas2400.json`, bucata întâi).

**Pragul (din fișă, neschimbat):** trece dacă (b) − (a) > 3 × zgomotul dintre semințe și (b) > (c); nota pe text cel mult +1 % față
de (a). Zgomotul = cea mai mare abatere standard între semințe la (a) și (b) (hotărât în `PREDICTIE.md`).

## Tabelul (4.800 de pași, lot 16 × 128, aceleași 57.600 de rânduri de biografii și 19.200 de rânduri de întrebări la toate)
| braț | sămânța | memoria (la capăt) | memoria la pasul 3.600 | nota pe nevăzuți | nota pe văzuți | text, biți pe octet |
|---|---|---|---|---|---|---|
| (a) la fel în toată rularea | 1 | 99,0 % | — | **31,0 %** | 100,0 % | 0,0347 |
| (a) | 2 | 97,9 % | — | **29,5 %** | 100,0 % | 0,0402 |
| (a) | 3 | 98,3 % | — | **28,3 %** | 100,0 % | 0,0402 |
| (a) | 4 | 86,1 % | — | **8,7 %** | 98,6 % | 0,0562 |
| (b) 2/3 în răcire | 1 | 98,4 % | — | **21,7 %** | 100,0 % | 0,0364 |
| (b) | 2 | 97,3 % | — | **28,1 %** | 100,0 % | 0,0417 |
| (b) | 3 | 95,5 % | — | **13,8 %** | 100,0 % | 0,0404 |
| (b) | 4 | 97,5 % | — | **22,3 %** | 100,0 % | 0,0434 |
| (c) etapă separată după | 1 | 7,9 % | (nemăsurat) | **6,8 %** | 99,3 % | 1,869 |
| (c) | 2 | 10,7 % | 99,7 % | **8,3 %** | 99,3 % | 1,782 |
| (c) | 3 | 10,5 % | 100,0 % | **7,7 %** | 99,4 % | 2,024 |
| (c) | 4 | 9,2 % | 99,9 % | **8,4 %** | 99,4 % | 1,865 |

Mediile: (a) **24,36 %** (abaterea standard 10,54 p., plaja 22,4 p.), (b) **21,48 %** (5,84 p.), (c) **7,81 %** (0,74 p.).
Ghicitul orb (proba D): ~2,1 %.

## Verdictul, condiție cu condiție
- **Paza trece:** pierderea pe biografii scade lin la toate; memoria ≥ 86 % la (a) și ≥ 95 % la (b); întrebările văzute ≥ 98,6 %;
  la (c), memoria la capătul pregătirii (pasul 3.600, măsurată de la c2, adaosul 1) e 99,7–100 %.
- (b) − (a) = **−2,88 p.**; 3 × zgomotul = 31,6 p. → **nu**. |(b) − (a)| < 2 × zgomotul → **nedovedit**.
- (b) > (c): 21,48 > 7,81 → **da**.
- Textul: (b) 0,0405 față de (a) 0,0428 biți pe octet = **−5,5 %** → condiția trece (dar vine mai ales de la a4, care a ținut minte
  mai prost; fără ea, (b) ar ieși **+5,5 %**, adică peste +1 % — informativ, nu judecă).
- **VERDICT: NU TRECE** (prima condiție cade; (b) față de (a) nedovedit, cu media chiar puțin sub).

## Ce mai arată cifrele (informativ, nu schimbă verdictul)
- **Zgomotul e mare și vine dintr-o sămânță:** a4 a ținut minte mai slab (86 %) și a extras doar 8,7 %. Fără a4: (a) 29,6 % ± 1,4,
  (b) tot 21,5 % — atunci (b) ar ieși mai rău cu ~8 puncte. Pe perechi de semințe, (b) − (a): −9,3 / −1,5 / −14,4 / +13,7.
  Nicio citire nu dă un câștig pentru răcire.
- **Pe atribute** (nevăzuți): (b) pierde mai ales la orașul nașterii (5–9 % față de 14–22 % la a1–a3) și la specializare;
  la universitate și firmă e cam ca (a).
- **Etapa separată de la capăt (c)** învață întrebările văzute (99 %), dar extrage prost la nevăzuți (~8 %, ca brațul (a) al probei D)
  și **uită textul**: completarea biografiilor cade de la ~100 % la ~10 %, iar pierderea pe text urcă de la ~0,027 la ~1,9 biți pe
  octet. Amestecul (oricând în rulare) ține și textul, și extragerea.

## Față de predicție
- (c) 4–12 % → 7,8 % **da**; (a) 15–45 % → 24,4 % **da**; (b) 10–45 %, „puțin sub (a)” → 21,5 % **da**; (b) − (a) între −12 și +5
  → −2,9 **da**; verdictul NU TRECE **da**.
- Zgomotul 2–8 p. → 10,5 p. **greșit** (a4); memoria ≥ 95 % la (a) → 86 % la a4 **greșit**; textul (b) mai rău cu 1–5 % → mai bun
  cu 5,5 % **greșit** (din cauza lui a4; fără ea, +5,5 %); n-am prevăzut deloc uitarea textului la (c).

## Abateri și ce n-a mers
- **Adaosul 1** (după c1, înaintea celorlalte cifre): memoria și textul lui (c) măsurate și la pasul 3.600; paza lui (c) judecată pe
  c2–c4. c1 n-are măsurătoarea. Nimic din antrenare nu s-a schimbat.
- **Limita de 20 de minute pe bucată** a fost depășită ușor la 6 bucăți (cel mult 22,3 min, cu nota de la capăt inclusă), pentru că
  mașina a mers mai încet la unele ore (2,4–3,4 pași pe secundă). Cifrele nu depind de asta (bugetul e în pași).
- Alegeri hotărâte de mine înaintea cifrelor (fișa nu le fixa): o biografie pe om (bugetul), 25 % rânduri de întrebări, fiecare rând
  cântărește la fel în pierdere, răcirea liniară până la 0,1 × rata, etapa separată ca în proba D (optimizator nou, 3e-4).
- Toată proba: 08:03–15:25 (12 rulări pe rând, ~30–37 min fiecare).

## Ce nu spune proba
- Nimic despre Kronos sau placă: model de ~3,6 mil. de parametri (lucrarea: 1,2 și 2,4 mld.), lume inventată cu 6 atribute fixe,
  examen de extragere (nu conversație adevărată, nu română legată). Lucrarea și-a măsurat câștigul pe examene, nu pe extragere.
- Întrebările sunt aici 25 % din rânduri (la K-C1, 10 %); cu mai puține, răcirea ar putea conta altfel.
- 4 semințe, dar zgomotul e dominat de una: marginea de jos a zgomotului real e nesigură.
- Nu spune că o etapă separată scurtă după răcire, peste un amestec, strică (n-am încercat combinația „amestec + reglare la final”,
  pe care lucrarea o păstrează).

## Cum se reface
Din `echipa-25/e25-sim-d/simD/`, cu Python 3 și PyTorch pentru procesor: `python3 genereaza.py --iesire /home/claude/simD-date`
(lumea, ~5 MB, nu stă în hub), apoi `bash lant.sh` (12 rulări, ~30 min fiecare, în bucăți de 2.400 de pași, starea între bucăți
local) și `python3 analiza.py`. Nu rula altceva alături (2 fire).
