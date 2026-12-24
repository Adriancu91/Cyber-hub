# SIM-S — ciornele din text — predicția (scrisă 2026-12-24 09:30, ÎNAINTEA oricărei măsurători a probei)

Singurele cifre văzute: verificarea codului pe două exemple mici, socotite de mână (`python3 ciorne.py`).

## De ce e o probă de înlocuire
Fișa cere răspunsurile lui Kronos K-C1 la EC-1 (N2 + N3 + N4, lacom) și conversațiile de antrenare V1. În depozitul public al
lui Kronos (`Adriancu91/cyberspace`, citit doar) sunt **doar 20 de răspunsuri-exemplu** (`docs/conversatie/ec1/20_raspunsuri_S218_kc1.md`)
și conversațiile ținute deoparte; răspunsurile întregi și setul de antrenare (`lucru/conversatie_chat6/…`) nu sunt acolo.
Nu le cer și nu le refac. Fac proba pe ce am: **răspunsurile modelelor mele mici, rezerva = textul lor de învățare.**
Totul e MĂSURARE pe procesor, pe simbolurile modelelor mici (nu ale lui Kronos): nu spune cât ar câștiga Kronos.

## Ce măsor (`ciorne.py`, `proba_s.py`; aceiași parametri ca `e25-cercetas/probe/sabloane.py`)
- **dialog:** modelul SIM-D a1 (lumea fictivă, 4 × 256, vocabular 1.776) răspunde lacom la cele 6.000 de întrebări ale oamenilor
  nevăzuți la întrebări (până la „\n”, inclus, cel mult 16 simboluri). Rezerva = tot textul lui de învățare (2.000 de biografii +
  6.000 de întrebări-răspuns). Conversația proprie = întrebarea + ce s-a scris din răspuns. Cel mai apropiat de EC-1 (întrebare → răspuns).
- **wiki:** modelul SIM-A AdamW sămânța 1 (Wikipedia RO, 4 × 256, vocabular 16.384) continuă lacom 200 de începuturi de 32 de
  simboluri din textul ținut deoparte, câte 80 de simboluri. Rezerva = cei 4,1 mil. de simboluri de antrenare.
- Ciorna: cel mai lung șir de la capăt (16 … 2 simboluri), drumul cel mai des, ≤ 10 simboluri; M = simboluri de răspuns pe pas
  de verificare, pe toate răspunsurile la un loc; pentru „rezervă”, „proprie” și „amândouă”.

## Pragul (copiat neschimbat din `e25-cercetas/fise/S-ciorne-din-text.md`)
**M ≥ 1,5 pe toate răspunsurile la un loc (cu rezervă + conversația proprie).**
Cum îl citesc, hotărât acum: se judecă felul „amândouă”, **separat pe dialog și pe wiki**; proba de înlocuire **trece doar dacă
trec amândouă** (mai strict, ca să nu aleg după cifre măsura care iese bine).

## Ce cred că iese
- dialog: M(amândouă) **1,2–1,6** (răspunsuri scurte, cu nume nevăzute în rezervă; ajută doar începuturile des întâlnite,
  de felul „Universitatea din”); proprie ~1,0–1,1.
- wiki: M(amândouă) **1,4–2,2** (un model mic ales lacom se repetă des, iar repetările le prinde conversația proprie); rezervă 1,2–1,5.
- **Verdict prezis: NU TRECE** (încredere ~65 %), cel mai probabil prin dialog.
