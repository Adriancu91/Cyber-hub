# A · Vecinii din RAM: la răspuns, Kronos se uită la ce a urmat după situații asemănătoare din textul citit
**Ce e:** după antrenare, trecem o dată textul prin Kronos și păstrăm în RAM, pentru fiecare simbol, „cum arăta gândul modelului”
chiar înainte (un vector) și simbolul care a urmat. La răspuns, căutăm cei mai apropiați k vecini ai gândului de acum și amestecăm
ce a urmat după ei cu ce zice Kronos (o pondere λ). Fără nicio greutate nouă; textul nou se adaugă în magazie, fără reantrenare.

**Sursa (deschisă):** Khandelwal, Levy, Jurafsky, Zettlemoyer, Lewis — „Generalization through Memorization: Nearest Neighbor
Language Models” (arXiv 2019; https://arxiv.org/abs/1911.00172v1, PDF https://arxiv.org/pdf/1911.00172). Licența: neafișată →
doar ideea, cu vorbele noastre. Locul publicării nu apare pe paginile citite.
**Raportat (generator de 247 M, 16 × 1024, WikiText-103, 103 M simboluri):** test 18,65 → **16,12** (−5,0 % din pierdere, de
la mine). Cheia cea mai bună = intrarea în ultimul strat FFN, după normă (Tabelul 5); k = 1.024, λ = 0,25. **Model antrenat pe
100 M + magazie de 3 mld.: 13,73, mai bun decât același model antrenat pe toate cele 3 mld. (15,17)** (Tabelul 3) — adică
cunoașterea în RAM a bătut cunoașterea în greutăți, cu un model antrenat pe de 30 de ori mai puțin text. Domeniu nou doar prin magazie: 34,84 →
20,47 (λ = 0,65). Câștigul crește cu magazia, nesaturat la 3 mld. Costul: magazia de 103 M = ~2 ore pe un procesor; cheile
comprimate la 64 de octeți; răspunsul ~12 × mai lent (3.600 → 300 simboluri/s, cifra din lucrarea TRIME, Tabelul 2).

**La noi:** se potrivește cu regula lui Adrian (ajutor, Kronos merge și fără: λ = 0). Completează „Memoria numărată”: aceea dă
șiruri exacte scurte la **intrare**; vecinii dau situații **asemănătoare ca sens**, la **ieșire**. Nu dublează A-1 (pasaje în
fereastră). În 100 GB de RAM (`probe/memorie_ext-rezultat.txt`, SOCOTEALĂ): 0,07 mld. simboluri cu cheia pe 16 biți, 0,13 pe 8
biți, **1,5 mld. cu cheia comprimată la 64 de octeți**.
**Ce cere de la motor:** la antrenare nimic. La notare/răspuns: scoaterea vectorului din stratul ales (există deja în trecerea
înainte) spre RAM; căutarea pe procesor, scrisă de noi (împărțire pe grupuri + coduri scurte); amestecul cu λ e o adunare.
**Costul:** 2–4 zile de cod pe procesor (căutarea comprimată e partea grea); magazia se umple cât o notare a textului.
**Riscuri:** lucrarea măsoară doar perplexitatea, nu conversația; răspunsul e mult mai lent; **scurgeri** (nimic din examene în
magazie, aceeași verificare ca la date); λ ales pe un text de reglaj separat, nu pe examen; la model mic câștigul e nedovedit.

**Proba mică pe procesor (propusă; mașina și textul lui e25-sim-a, Wikipedia RO CC BY-SA 4.0):** model 4 × 256 antrenat pe A;
magazia: (a) doar A, (b) A + B, B = articole nevăzute de model, ≥ 3 × A; cheie căutată exact (fără comprimare, e mic). λ și k aleși pe
un text de reglaj; nota pe probă nevăzută, cu toate trei: fără magazie, (a), (b). **Prag (scris acum):** (b) ≥ **3 %** mai bun în
biți pe octet decât fără magazie, peste 2 × zgomotul; λ = 0 dă exact nota fără magazie (paza). Raportat fără prag: (a), și cât
din câștig vine din B. Pică → „la model mic nu ajută”, se reia doar după Kronos mărit.
**Verdict: ÎNCERCĂM — primul la tema A.** Singura idee de aici cu o dovadă directă că RAM-ul poate ține loc de antrenare
(100 M + magazie > 3 mld. antrenat); nu atinge motorul de antrenare și se probează întâi pe procesor.
