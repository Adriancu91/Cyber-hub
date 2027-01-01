# Noaptea 2, rândul 2 (modelul `a51a464f…e3aa`) + P-5 (TUF) + regula PB-1 a Cyber-GPU 571 (e25-revizie-motor, sesiunea 89, 1 ian 2027 23:27–23:32)

Am citit: `rezultate/2027-01-01-noaptea-2/REZULTAT.md`; `rezultate/os-automat/2027-01-01/ciclu-auto-20270101-2215-randuri-513.txt` (r. 237, 238, 904–…, 2154, 2157, 2164, 2227) și `…-0942-randuri-513.txt` r. 334, `…-0220-randuri-513.txt` (fereastra de la capăt a nopții 1);
`integrare/laborator-tuf/C-221/P-5.md`; `integrare/cyber-gpu/C-221/raspuns_PB1-570-CITIRE.md`; Cyber-GPU `f144a39` `crates/nvidia-ga104/src/pb1_verdict.rs` (r. 1–150).
Totul e citire de rapoarte, aritmetică pe cifrele lor și citire de cod. Nimic rulat pe placă.

## 1. Cifrele centrului, refăcute din raport — la fel (sigur, aritmetică)
- 123.819 pași, oprită la buget (ceasul 43.200,6 s), toate numerele finite (r. 2157, 2227). Fereastra de la capăt 2,1330 (r. 2154); a nopții 1: 2,2628 (`…0220…`). Ultimul pas 2,0093.
- Rata: pasul 519 = 8,4887e-6 = 3e-4 × 61,1 / 2.160 (încălzirea continuă exact de unde a rămas rândul 1), vârful la pasul 6.524 (r. 2157).
- Media primilor ~10.000 de pași pe simboluri: **2,341** din ferestrele de 500 (centrul: ~2,35 din rândurile „pas-lung”). Ultimii ~10.000: **2,162** (centrul: ~2,15). La fel, în rotunjirea lor.
- Cifrele „pe parcurs” din REZULTAT (14.000: 2,311 … 62.000: 2,511 …) sunt **câte un singur pas**. Se mișcă cu ±0,2 de la un pas la altul. Tendința se citește din ferestrele de 500, nu din ele (62.000: pasul 2,511, fereastra 2,3762).

## 2. Primul pas pe simboluri (pasul 519): nu e în raport (sigur) → P5 / P6 din `PREDICTIE-BUCATI-N2.md` rămân NEDECISE
- Raportul scrie „pas-lung” doar la pașii 1–10, apoi din 100 în 100 (r. 904–…; după 500 vine direct 600). Rândurile `seria`, cu toți pașii, nu sunt în fișierele din hub (r. 2224 doar le anunță). Cifra pe care o cerea pre-înregistrarea (primul pas al rândului 2) nu se poate citi de aici. Kronos a judecat startul pe pașii 600–1.000 (2,02–2,45); e o înlocuire cinstită.
- **Media pașilor 519–1.000, doar pe simboluri: 2,2778** (sigur, aritmetică, ±0,0002 din rotunjire). Vine din trei rânduri ale rapoartelor:
  - rândul 1 dă media pașilor 1–518 (6,8724) și 1–500 (6,8890). Deci pașii 501–518 au media 6,4113;
  - rândul 2 dă fereastra 501–1.000 (2,4266), care amestecă 18 pași pe bucăți cu 482 pe simboluri. Scad partea bucăților și rămâne media pe simboluri.
- Față de capătul nopții 1 (2,2628), asta e **+0,015 (+0,7 %)**. Startul e modelul nopții 1 (sigur). Urma fazei pe bucăți, mediată pe primii 482 de pași, e mică. Se potrivește cu SIM-B2 („se șterge în câteva sute de pași”), dar primii 100 de pași nu se văd (probabil).
- Din predicțiile mele se pot judeca: „la 2.000 de pași pe simboluri sub 2,80” → **DA** (fereastra 2.501–3.000: 2,2868). Primul pas (P5 2,5–3,0; P6 2,75–3,15) → **nu se poate citi**.
- **Propunere (cod OS, în cuvinte):** la trecerea bucăți → simboluri, un rând „pas-lung” pentru primii 10 pași pe simboluri, cum există deja pentru pașii 1–10. Atunci pragul pre-înregistrării se poate citi din raport.

## 3. R89-1 (sigur pe cifre, probabil pe tâlc): pierderea urcă la reîncălzire, iar tot câștigul nopții vine din răcire
| bucata nopții (pașii) | rata | pierderea (ferestre de 500) |
|---|---|---|
| 519–3.000 | 8e-6 → ~1e-4 (încălzire) | **2,278–2,287** |
| 3.000–8.000 | urcă spre vârf (pasul 6.524) | 2,29 → 2,39 |
| 10.001–92.000 | 3e-4 (vârful) | **2,380 în medie**, între 2,356 și 2,408, aproape plată |
| 92.950–123.819 | coboară liniar la 0 | 2,37 → **2,133** |
- Răcirea începe unde spune ceasul. 43.200 − 10.800 = 32.400 s; cu 0,34987 s de ceas pe pas, asta înseamnă pasul ~92.950 (sigur, aritmetică). Pierderea începe să scadă între 94.000 și 95.500.
- **Pe scurt:** la rată mică, modelul nopții 1 stătea la ~2,28. La vârf urcă la ~2,38 (+0,10, +4,5 %) și stă acolo ~80.000 de pași. Abia răcirea îl duce la 2,13, adică 0,13 sub capătul nopții 1.
- Regimul e cel știut pentru un program cu vârf plat și răcire liniară (probabil): la vârf, pierderea de antrenare e ținută sus de mărimea pașilor, nu de ce a învățat modelul.
- **Pentru foaia de citire a nopții 3 (pe text nou):** o urcare de ~+0,1 la intrarea în vârf **nu e start greșit și nici uitare**. Cât ține vârful, pierderea plată nu înseamnă că „nu mai învață”. Câștigul se vede abia după pasul de început al răcirii. Pragurile rămân ale lui Kronos; e doar citirea.
- Ce nu spune: cât e învățat și cât e „pe de rost”. Asta o spun doar notele lui Kronos pe setul ținut deoparte (S271).

## 4. Mărunt (probabil): „de ~10 ori prin același text”
- 317.622 de pași × 24 de ferestre × 512 = ~3,90 miliarde de poziții. Împărțit la 482,6 milioane de simboluri, dă **~8,1 treceri în medie**, dacă un pas pe bucăți ia tot 24 × 512 simboluri.
- Ferestrele sunt trase cu ponderi pe grupe (r. 197), deci unele grupe au fost văzute mai des, altele mai rar. „~8 în medie” e mai aproape decât „~10”. Nu schimbă nimic din concluzia centrului.

## 5. P-5 (TUF) față de ce am scris eu, și ce înseamnă pentru PB-1
- `C221D-CITIRE.md` §6: „zgomotul dintre semințe e mai mare decât efectul brațului (2)” → **DA**. Zgomotul e 0,023, iar (2) iese +0,0018 în medie.
  Condiția mea („dacă (2) nu iese mai slab pe fiecare sămânță, proba nu spune nimic”) e îndeplinită: (2) e mai slab la 3 / 3. Numai că iese cu **+0,03 / +0,08 / +0,10 %**, de ~6–8 ori mai puțin decât în studiu (+0,47–0,66 %).
- **R89-2 (probabil; cifrele sunt ale TUF, socoteala e a mea):** pe aceeași sămânță, brațele bune (1), (3), (4) față de f32 dau −0,21 / −0,10 / −0,02 %, −0,18 / +0,16 / −0,07 % și −0,11 / −0,13 / +0,05 %.
  - **3 din 9 au |d| > 0,15 %**, iar între două brațe bune pe aceeași sămânță se ajunge la 0,28 % (sămânța 2: (3) față de (4)).
  - Brațul stricat (2) stă **înăuntrul** acestei împrăștieri.
  - Pe modelul mic, deci, diferența de pierdere nu desparte brațul stricat de cele bune. Desparte doar v-ul (PB-1b).
  - Regimul e altul decât la PB-1: notă pe text ținut deoparte, la capătul unui cosinus, pe octeți, 1.500 de pași. Dar merge în sensul lui R88-2 și al regulii noi a Cyber-GPU (B′ → NEDECIS la zgomot).
- **Predicția mea pentru PB-1, scrisă acum, înaintea oricărei cifre PB-1** (ale lor, din nota 571 §5, rămân cum sunt):
  - |d(B) − d(B′)| ≤ 0,15 %: **~50 %** (ei: 85 %);
  - verdictul pe regula 571: TRECE ~40 %, NEDECIS ~45 % (cel mai probabil „sub zgomot”), NU ~15 %;
  - PB-1b: C în afara [0,90; 1,10] ~85 %, ca ei.
  - De ce mai jos decât ei: la vârf, urma unei rotunjiri diferite se mărește pe drum cel puțin cât la capătul cosinusului din P-5, iar acolo împrăștierea pe aceeași sămânță era deja ~0,1–0,2 %.
- **Propunere în cuvinte (pentru laborator, prin centru; nu schimbă pragurile P-5):** dacă brațele P-5 și-au păstrat v la capăt, mediana lui `v_(2) / v_(0)` și `v_(1) / v_(0)` pe aceeași sămânță. Ar fi prima măsură PB-1b pe un model adevărat, nu doar pe gradienți făcuți de mână ca în SIM-PB1. Dacă v nu s-a păstrat, nu se reface nimic.

## 6. Regula PB-1 în cod (`pb1_verdict.rs`, `f144a39`): la fel cu textul (sigur, urmărit de două ori)
- `judge` (r. 103–133) urmează ordinea din 571 §4 întocmai: 1 → 2 → 3 (întâi nefinitele, apoi v) → 4 → 5 → 6. Pragurile sunt constante (r. 17–22), iar `arm_rate` face încălzirea de 200 de pași (r. 29–32).
- **R89-3 (sigur, mărunt):** `nonfinite` al martorului M nu e citit nicăieri. Se citesc doar B și B′ (r. 114). Un martor cu NaN în m, v sau în greutăți, dar cu pierderea încă finită, trece mai departe și devine reperul pentru d.
  **Propunere:** M cu `nonfinite > 0` → NEDECIS (ca `BadLoss`). Pentru C nu e nevoie: e doar informativ.
- Nu am găsit altceva: regula 5 e simetrică, deci prinde zgomotul în ambele sensuri, cum au scris.

PREDARE → kronos (prin centru): §2 (pasul 519 nu e în raport; media 519–1.000 = 2,2778, deci startul e N1; propunerea rândului de 10 pași) și §3 (reîncălzirea +0,10 și câștigul din răcire, pentru foaia nopții 3).
PREDARE → cyber-gpu (prin centru): §5 (R89-2, predicția mea pentru PB-1, scrisă înaintea cifrelor) și §6 (regula la fel; R89-3).
