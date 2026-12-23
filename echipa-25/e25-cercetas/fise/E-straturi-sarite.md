# E · Straturi sărite la întâmplare, tot mai des pe măsură ce învață (mai rar jos, mai des sus)
**Ce e:** la fiecare pas, unele straturi nu se calculează deloc: simbolul trece pe lângă ele, pe drumul direct (ce intră iese).
La început nu se sare nimic; apoi, repede, tot mai mult, până la o limită; straturile de sus se sar mai des decât cele de jos.
Când un strat lucrează, ieșirea lui se înmulțește cu 1/p, ca media să rămână aceeași. La răspuns se folosesc toate straturile.

**Sursa (deschisă):** Minjia Zhang, Yuxiong He — „Accelerating Training of Transformer-Based Language Models with Progressive
Layer Dropping” (arXiv 2020; https://arxiv.org/abs/2010.13369, https://ar5iv.labs.arxiv.org/html/2010.13369). Licența: neafișată
pe pagina citită → doar ideea, cu vorbele noastre. Venirea la NeurIPS 2020 n-am verificat-o pe paginile citite.
**Raportat (BERT, codor, nu generator):** **−24 %** timp pe exemplu; aceeași notă la sarcinile de după de **2,5 ori** mai repede;
la același număr de exemple, nota GLUE +1,1. Cere norma **înainte** de strat (cu norma după, sărirea strică și antrenarea
diverge). Programul: limita θ̄ = 0,5 (0,5–0,9), atinsă cu γ = 100 / T; la strat i din L, păstrat cu 1 − (i/L)(1 − θ̄(t)).
Nesigur (din partea paginii citită doar pe scurt): fără program în timp, pe 16 biți a apărut NaN; θ̄ = 0,3 diverge; cifrele
GLUE din tabel. **Nimic la generatoare (GPT) și nimic sub ~110 M.**

**La noi (`probe/evitate-rezultat.txt`, SOCOTEALĂ):** la 12 × 768 se calculează în medie 73 % din strat-simboluri → pasul
**−23,5 %** teoretic (−24,1 % la 24 × 768). Kronos are deja norma înainte de bloc (forma din `SIMULARI-COMUN.md`).
**Ce cere de la motor:** aproape nimic nou: un strat sărit = programele lui nu se lansează (înainte și înapoi); o înmulțire cu 1/p
pe ieșirea blocului (se poate lipi de adunarea care există); o tragere la sorți pe pas, din sămânță (reluarea rămâne la bit).
Greutățile stratului sărit nu primesc gradient în acel pas: Adam trebuie să sară și el (sau să primească zero — de ales).
**Costul:** o zi de motor; o probă de placă de câteva minute (viteza pe pas, cu 0 / 25 % sărit) înaintea oricărei antrenări.
**Riscuri:** e o regularizare: la model mic și text puțin poate ajuta sau poate frâna (nedovedit); câștigul pe ceas e mai mic
decât pe hârtie (pași cu durată variabilă; poate strica rezerva de memorie, care e pusă la pasul plin). Atinge lanțul implicit
de pe placă → un singur lucru nou pe Release. Pentru conversație (K-C1) nu știm nimic.

**Proba mică pe procesor (propusă, mașina și textul lui e25-sim-a: Wikipedia RO, CC BY-SA 4.0):** model **8 × 256** (4 straturi
sunt prea puține de sărit), **timp egal** pe ceas T (bugetul ales ca B0 să se aplatizeze: sub 1 % în ultimele 20 %). Brațe:
**B0** de 2 ori (zgomotul); **PLD** θ̄ = 0,5, γ = 100 / pașii lui B0. Măsura: biți pe octet pe proba nevăzută, cu toate straturile.
**Prag (scris acum):** PLD ajunge la nota finală a lui B0 în **≤ 85 % din T** **și** la T nu e mai slab decât B0 peste 2 × zgomotul.
Altfel: „nu trece la model mic”, rămâne pentru după Kronos mărit (unde sunt mai multe straturi de sărit).
**Verdict: ÎNCERCĂM — primul la tema E.** E cea mai ieftină idee de până acum care taie o pătrime din calcul fără program nou,
nu cere hartă (deci nu are costul care a pierdut SIM-1) și se probează pe procesor într-o seară.
