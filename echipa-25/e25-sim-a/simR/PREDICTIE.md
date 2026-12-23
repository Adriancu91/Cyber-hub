# SIM-R · Proba repetării — PREDICȚIA și regulile, scrise înainte de orice cifră (24 dec 2026, ~00:55)

**SIMULARE pe procesor** (2 nuclee). Sarcina: nota centrului din 23 dec 22:34 și 24 dec 00:13, după fișa cercetașului
`echipa-25/e25-cercetas/fise/R-repetare.md`. Codul nou: `cod/simR.py` și `cod/aduceR.py` (scrise de noi).

## 0. Datele și modelul
- Wikipedia în română (CC BY-SA 4.0), același fișier ca la SIM-1/2/2b (aceeași sumă SHA-256), aceeași amestecare pe articole,
  **aceeași probă nevăzută** (133 de articole, 161.610 simboluri) și **același vocabular** (primii 3 MB de antrenare sunt aceleași
  articole). Doar textul de antrenare e mai lung: **24 MB, 6.332 de articole, 7.844.690 de simboluri** (`cod/aduceR.py`),
  ca raportul simboluri / parametri (~2 la o trecere) să fie mai aproape de cel al lui Kronos (~3 pe trecere) decât la 8 MB.
- Textul se taie în ferestre fixe de 129 de simboluri, fără suprapunere: **W = 60.811 ferestre, S = 7,84 mil. simboluri**.
- Model 4 × 256 (același `cod/model.py`), lot 16, AdamW lr 1e-3, încălzire 100 de pași, apoi **cosinus până la 10 %**
  la ultimul pas al fiecărui braț (un singur program, ca în lucrarea din fișă; nu lr constant ca la SIM-2b), tăiere la 1,0.
- **Buget comun: 3.800 de pași × 16 ferestre = 7.843.200 de simboluri văzute** = o trecere prin tot textul.

## 1. Brațele (textul brațului = primele U ferestre; deci textele sunt încuibate: c ⊂ b ⊂ a)
| braț | treceri | text unic | pași | semințe |
|---|---|---|---|---|
| a | 1 | 60.811 ferestre (7,84 mil.) | 3.800 | 1, 2 |
| b | 4 | 15.202 ferestre (1,96 mil.) | 3.800 | 1, 2 |
| c | 16 | 3.800 ferestre (0,49 mil.) | 3.800 | 1, 2 |
| d | 1 | 38.310 ferestre (0,63 S) | 2.394 (0,63 din buget, cosinusul lui) | 1 |
| *în plus* e2, e8 | 2, 8 | 1/2, 1/8 din text | 3.800 | 1 (doar dacă rămâne timp) |

Sămânța schimbă pornirea modelului și ordinea ferestrelor; textul fiecărui braț e același la ambele semințe. La fiecare trecere
ferestrele brațului se amestecă din nou. La b, rotunjirea lasă 8 ferestre din 15.202 nevăzute la a patra trecere; la c sunt exact 16 treceri.
Note la fiecare 250 de pași și la sfârșit: **biți pe octet pe proba nevăzută** (aceleași 640 de ferestre ca la SIM-1/2/2b) și
pe **textul propriu al brațului** (640 de ferestre fixe dintre cele U, aceleași la ambele semințe). **Diferența** = proba − textul
propriu: semnul învățării pe de rost.
Fiecare braț pe bucăți de cel mult ~19 minute, cu starea salvată (reluarea dă exact aceleași cifre: verificat înainte, pe un
braț de probă, la pașii 100 și 150). Ordinea: a-s1, a-s2, c-s1, b-s1, d-s1, c-s2, b-s2, apoi e8, e2.

## 2. Paza liniei de bază (înainte de comparații)
- Nota lui a pe proba scade la fiecare notare (fără urcări mai mari de 0,005 între două note la rând), de la ~3,89 la pasul 0.
- Cele două semințe ale lui a ajung la cel mult 0,02 una de alta (altfel ceva e greșit, caut).
- Comparare de sănătate cu SIM-1 (B0, 8 MB, lr constant): la 3.000 de pași B0 avea ~2,00; a trebuie să fie în același loc sau mai
  bine la pași egali (mai mult text, lr care scade). Dacă e mult mai rău (> 0,05), mă opresc și caut.
- O singură mărime de model în probă, deci regula „cel mare îl ajunge pe cel mic” nu se aplică aici.

## 3. Pragurile (copiate neschimbat din fișa cercetașului) și cum le citesc
> **„repetarea ține”** dacă (b) − (a) ≤ 2 × zgomotul dintre semințe; **„formula se potrivește”** dacă (c) − (a) cade la ±50 % de
> pierderea prezisă din D' (63 % din text echivalent la 17 treceri ⇒ pierderea modelului mic pe 0,63 S, măsurată separat ca al
> patrulea braț).

Citirea (fixată acum): a, b, c = **media celor 2 semințe** a notei finale pe proba nevăzută. **Zgomotul = |a-s1 − a-s2|**
(linia de bază, ca în `SIMULARI-COMUN.md`); raportez și |s1 − s2| la b și c, iar dacă unul e mai mare decât zgomotul lui a, spun.
**Prezis = d − a.** „Formula se potrivește” dacă 0,5 · (d − a) ≤ (c − a) ≤ 1,5 · (d − a).
Observație (nu schimbă pragul): brațul c are 16 treceri, nu 17; cu R* = 15 formula dă 65,5 % la 16 treceri, față de 63 % — o
diferență mică; pragul rămâne pe 0,63 S, cum e scris.

**Fraza cerută de centru** („până la N treceri nu costă; de la M treceri costă atât”): „costă” = media notei finale peste a cu mai
mult de 2 × zgomotul. N = cel mai mare număr de treceri încercat care nu costă; M = cel mai mic care costă, cu cât costă. Treptele
în plus (2 și 8, o sămânță) intră în frază doar marcate „o sămânță”.

## 4. Ce cred că iese (predicția)
- a: în jur de **1,92–1,96** la 3.800 de pași; zgomotul între semințe **0,003–0,008**.
- b − a: **+0,005 … +0,02**. La 8 MB (SIM-2b) modelul a mai câștigat până pe la ~5 treceri, deci 4 treceri costă puțin; dar
  zgomotul mic face pragul strict: înclin spre **„repetarea nu ține” la limită** (b − a puțin peste 2 × zgomotul). Încredere mică.
- c − a: **+0,20 … +0,35**: 0,49 mil. simboluri pentru 4 mil. de parametri se învață pe de rost; diferența proba − text propriu
  la c crește mult după ~4 treceri (cred > 0,3 la final), la a rămâne aproape de zero.
- d − a: **+0,05 … +0,08** (mai puțin text și mai puțini pași), deci banda formulei ~[0,03; 0,12]. Cum cred c − a ≥ 0,2:
  **„formula nu se potrivește”** — la modelul mic repetarea de 16 ori costă mai mult decât spune formula.
- Fraza: cred „până la 2 treceri nu costă; de la 4 costă puțin (~0,01), la 16 mult”.

## 5. Ce nu va spune proba
Nimic despre Kronos mare sau despre placă: e un model de 4 mil. parametri pe 24 MB de Wikipedia, un singur program de lr pe o
singură rulare (nu nopți la rând cu încălzire nouă), vocabular și mărime altele decât ale lui Kronos. Spune doar dacă regula
„până la ~4 treceri aproape gratis” ține pe română, la mic, și cum arată învățarea pe de rost pe trepte.
