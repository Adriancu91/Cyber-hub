# S · Forma impusă: la fiecare simbol, Kronos alege doar dintre simbolurile care păstrează forma cerută
**Ce e:** forma unui răspuns (un număr, o dată, o listă, „Da/Nu”, mai târziu un șablon întreg cu goluri) se scrie ca un automat
finit. O dată, dinainte, facem un tabel: pentru fiecare stare a automatului, ce simboluri din vocabular au voie. La răspuns, înainte
de argmax, ștergem simbolurile interzise — Kronos completează golurile, dar nu poate ieși din formă.

**Sursa (deschisă):** Willard, Louf — „Efficient Guided Generation for Large Language Models” (arXiv 2023, v4 aug. 2023;
https://arxiv.org/abs/2307.09702v4, text pe https://ar5iv.labs.arxiv.org/html/2307.09702; licența neafișată → doar ideea, cu
vorbele noastre). Citit întocmai ~40 %; restul din rezumatul paginii, marcat „nesigur”.
**Raportat:** costul pe pas O(1) în medie (întocmai), față de O(vocabular) dacă verifici formele din nou la fiecare pas; tabelul se
face o singură dată; extins la gramatici (JSON, Python) cu stivă. Vocabular de 50.257 (GPT-2); tabelul pentru o gramatică de
Python ~50 MB (nesigur). **Lucrarea nu măsoară calitatea răspunsurilor** — doar garantează forma; cronometrarea e o singură
rulare pe mărime (nesigur). Exemple pe GPT-2 medium (355 M) doar ca ilustrare.

**La noi (`probe/sabloane-rezultat.txt`, SOCOTEALĂ):** forma „număr” (-?cifre(,cifre)?) = 5 stări; pe un vocabular-înlocuitor de
16.384 rămân ~280–300 de simboluri permise pe stare; tabelul = **10 KiB**, construit în 0,01 s; masca pe pas = **0,008 %** din
calculul unui simbol Kronos. Practic gratis. Legătura cu examenele: N3 numără deja `fara_niciun_numar` (`REGULI-NOTARE.md` §10).
**Ce cere de la motor:** o înmulțire cu o mască înainte de argmax (o linie în bucla de răspuns); automatul și tabelul, pe procesor,
scrise de noi. „Alege Kronos singur șablonul” = un pas în plus: primul rând al răspunsului e o etichetă de formă, învățată din
text omenesc pe care îl etichetăm noi cu reguli (de exemplu, răspunsurile care sunt numere) — nu cu alt AI.
**Costul:** 1 zi pentru „număr” / „dată” / „Da-Nu”; gramaticile cu stivă, 3–5 zile, doar dacă primele ajută.
**Riscuri:** ghilotina pe forme poate strica răspunsuri pe care modelul le-ar fi scris bine altfel (un număr scris în litere);
simbolurile care trec granița formei (spațiu + cifră lipite) trebuie tratate; **nota cu formă impusă e altă notă** — se raportează
alături de EC-1, nu în locul ei, cu forma aleasă înainte de a vedea răspunsurile.

**Proba mică pe procesor (propusă; modelul K-C1 notat pe procesor, fără placă):** N3 și partea `calcul` din N4, o dată cum e azi,
o dată cu forma „număr” după primul cuvânt al răspunsului (aceeași argmax, aceleași 80 de simboluri). **Prag (scris acum):**
`fara_niciun_numar` = 0 **și** corecte cu ≥ **+4** din cele 320 la un loc; răspunsurile mai scurte în medie (simboluri) raportate
fără prag. Pică (nu crește nota) → forma rămâne doar pentru unelte (JSON, comenzi), nu pentru examene.
**Verdict: ÎNCERCĂM — al doilea la S.** Cel mai ieftin lucru din toată tema și prima piesă a „șabloanelor alese de Kronos”; dar
câștigul la notă e nedovedit (N3 e deja 169 / 200), de aceea după ciorne.
