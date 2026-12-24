# SIM-G2, punctul (2): aceeași probă la vocabularul 16.384 — predicția și regula (scrise ÎNAINTEA rulării la 16.384)

`e25-memoria`, 24 dec 2026, ~14:40, înaintea oricărei generări la 16.384 și înaintea verdictului de la 4.096 (reglajul de la 4.096 încă rula). **SIMULARE pe procesor.**

## Ce se rulează
- Datele de 16.384 din SIM-M1 (același text, același BPE, `rezultate/MANIFEST-v16384.json`; paza: manifestul refăcut identic). Modelele B0 16.384 sămânța 1 și 2 (două treceri prin A), reantrenate; paza: notele identice la bit cu `rezultate/simM1/B0-v16384-s*.json`.
- Tabelul tăiat `a34 + b` (`s3,t`) numărat pe A la 16.384; α = 4, λ₀ = 0,4 (cele alese pe reglaj la SIM-M1 pentru 16.384; nu le reglez aici).
- **Brațele (cererea centrului: doar trei):** memoria oprită / `a34 + b` simplu / **cea mai bună frână de la 4.096**, cu **aceiași parametri** (fără reglaj nou la 16.384; dacă la Kronos s-ar lega, parametrii se aleg pe reglajul lui). „Cea mai bună” = regula scrisă acum: dintre frânele care la 4.096 ating ținta la argmax (NU STRICĂ + repetările cel mult jumătate din oprit), cea cu cel mai mic a1 la argmax; dacă niciuna nu atinge ținta, cea cu cel mai mic a1 la argmax (și o spun).
- Argmax și 0,8; două semințe ale modelului; la 0,8 și `oprit` cu tragerile 2 (pentru zgomot). Aceleași 200 de începuturi (fereastra `i · 6`; la 16.384 ferestrele de 129 de simboluri acoperă mai mult text).
- Măsurile, zgomotul și pragul: exact ca SIM-G / SIM-G2 la 4.096.

## Ce cred că iese
- **`a34 + b` simplu la argmax strică și la 16.384**, la fel de tare sau mai tare: simbolurile mai lungi fac contextul de 4 mai „unic” (mai multe contexte cu o singură urmare), deci recitarea pornește mai ușor. Cred a1 +120–180 %, a2 de la ~10 la ~120–170.
- **Frâna** păstrează la 16.384 cam aceeași scădere a copierii ca la 4.096 (dacă la 4.096 a ajuns la țintă, cred că ajunge și aici, poate „nedovedit” la a2).
- La 0,8: `a34 + b` simplu cu aceeași creștere ca la 4.096 (~+25–35 % la a1), deci la limită; frâna sub prag.

## Ce nu va spune
Același model mic; vocabularul de 16.384 e învățat pe doar 3 MB de text, deci nu e vocabularul lui Kronos, ci doar aceeași mărime. Fără reglaj la 16.384, o frână care nu trece aici poate trece cu alți parametri.

## Adaosul de la 17:20 (scris după verdictul de la 4.096 și ÎNAINTEA oricărei generări la 16.384)
- După regula de mai sus, **„cea mai bună frână” = `c2`** (la 4.096 nicio frână n-a atins ținta; `c2` are a1 cel mai mic la argmax, 10,94).
- **Braț de confirmare în plus:** `c2 + b:k4m1` (contextul de 2 la tabel și frâna de recitare k = 4, m = 1, cu semnul din tabelul de 4), doar la argmax, ambele semințe. La 4.096 a ieșit bine doar ca idee de după verdict (`REZULTAT.md`, „În plus”); aici se judecă **după același prag**, ca probă scrisă dinainte. Cred: a1 +25–40 %, a2 „nedovedit”, repetări jos → „nu strică” la limită; dacă a1 trece de o treime, spun „nu se confirmă”.

## Abaterea de la 17:42 (înaintea oricărei generări la 16.384)
Proba la 16.384 are doar 1.009 ferestre de 129 de simboluri (130.251 de simboluri), deci fereastra `i · 6` nu încape pentru 200 de începuturi. Iau **`i · 5`** (i = 0 … 199; ultima fereastră 995). Restul neschimbat.
