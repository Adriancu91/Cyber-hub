# E · Ieșirea în trepte la vocabularul de 16.384 (cap mic pentru simbolurile dese, cozi înguste pentru cele rare)
**Ce e:** în loc să socotim la fiecare simbol scorul tuturor celor 16.384 de simboluri, socotim doar un „cap” cu cele mai dese
~2.048 plus câte un scor „e în coada 1 / coada 2”. Cozile (simbolurile rare) au o lățime mică (d/4, d/16) și, la antrenare,
se calculează doar pentru simbolurile al căror răspuns e chiar în coada aceea. Probabilitatea = capul × coada.

**Sursa (deschisă):** Edouard Grave, Armand Joulin, Moustapha Cissé, David Grangier, Hervé Jégou — „Efficient softmax
approximation for GPUs” (arXiv 2016, v3 2017; https://arxiv.org/abs/1609.04309, https://ar5iv.arxiv.org/html/1609.04309).
Licența: neafișată → doar ideea. Venirea la conferință n-am verificat-o pe paginile citite.
**Raportat:** **2–10 ×** mai repede decât ieșirea plină, la vocabulare de **44.000–800.000** de cuvinte (modele LSTM); pe cel mai
mare text, fără pierdere de notă la aceeași cantitate de date. Nesigur (din partea citită doar pe scurt): Text8 (~44.000) perplexitate
144 → 147 cu timpul 83 → 30 min; spun singuri că la vocabulare mici câștigul e mai puțin interesant; 2–5 cozi ajung.

**La noi (`probe/evitate-rezultat.txt`, SOCOTEALĂ):** ieșirea e doar **12,3 %** din pas la 12 × 768 și **6,6 %** la 24 × 768.
Chiar dacă trepte taie ieșirea cu 86 %, pasul scade cu **10,5 %** (12 × 768) și **5,7 %** (24 × 768). Restul costului e capul
de 2.048, deci cât de multe simboluri acoperă capul aproape nu contează.
**Ce cere de la motor:** ieșire nouă (două înmulțiri mici, alegerea rândurilor pentru cozi, pierderea pe două niveluri);
**capul legat de înglobare se rupe** (sau cozile proiectează înglobarea, de scris); bpb-ul (nota) se socotește din probabilitatea
pe două niveluri; la răspuns, pentru a trage un simbol, tot trebuie calculată ieșirea plină sau ambele niveluri.
**Costul:** programe noi pe drumul cel mai sensibil (pierderea), schimbarea formatului modelului, toate notele de reverificat.
**Riscuri:** nota mai slabă la vocabular mic (cum spune lucrarea); câștigul se micșorează exact când Kronos crește (24 × 768: −5,7 %).

**Proba mică pe procesor (dacă se cere totuși):** doar socoteala pe Kronos, refăcută cu **numărătoarea reală** a simbolurilor din
`ferestre.bin` (cât acoperă cele mai dese 2.048) și cu ms reale ale ieșirii din jurnalul de pas de pe placă. Prag: ieșirea ≥ 20 %
din pasul **măsurat** la forma mărită → se reia fișa; altfel rămâne închisă.
**Verdict: NU (acum).** La 16.384 ieșirea e prea mică din pas: cel mult ~10 % pe hârtie, mai puțin la modelul mărit, cu prețul
capului legat și al notelor. Ieșirea ieftină „de ținut” din sarcină e, după socoteală, cea mai slabă pârghie din tema E.
