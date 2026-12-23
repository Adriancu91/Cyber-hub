# M · Activările păstrate pe 8 biți doar pentru drumul înapoi (Mesa)
**Ce e:** la dus se calculează exact, ca azi; dar ce păstrăm pentru întoarcere (intrările înmulțirilor, P, ieșirile GELU) se
scrie pe 8 biți, cu o scară pe cap al atenției sau pe grup de canale. La întoarcere se citește varianta pe 8 biți.
Memoria activărilor scade de ~4 ori; gradientul iese puțin altfel.

**Sursa (deschisă):** Pan, Chen, He, Liu, Cai, Zhuang — „Mesa: A Memory-saving Training Framework for Transformers” (arXiv 2021,
v3 2022; https://arxiv.org/abs/2111.11124, https://arxiv.org/pdf/2111.11124). Licența: neafișată → doar ideea.
**Raportat:** memoria de antrenare ~**−50 %** (DeiT-B 17 691 → 8 616 MB; Swin-Ti 11 812 → 5 371 MB), precizia ImageNet ±0,2 %
(DeiT-B 81,8 → 81,8). Rotunjirea **la întâmplare** e necesară (la cel mai apropiat n-a mai învățat, DeiT-Ti); intervalul pe cap se
ține ca medie alunecătoare (λ 0,9). **Costul raportat: mare** — pe o singură placă viteza scade la jumătate când e comprimat tot
modelul; timpul de antrenare „aproape dublu” la DeiT-B. Modele de vedere (5–86 M), nu de limbă.

**Ce cere de la motor:** programe noi de scris pe 8 biți (cu rotunjire la întâmplare, deci un generator de numere în program) și
de citit la întoarcere în fiecare program „înapoi”; scările pe cap. Avem deja greutăți pe 8 biți la înmulțiri (`-wq`), nu și
activările păstrate.
**Riscuri:** **alți biți** decât azi — exact felul de schimbare care a picat la F7 (LL-3, `stare/cyber-gpu.md`); rotunjirea la
întâmplare face rularea greu de verificat față de oracol; viteza.

**Proba mică pe procesor (propusă):** în oracolul f32, același model mic ca la fișa `M-adam-mini`, 2 000 de pași, 3 semințe, cu
activările păstrate „rotunjite pe 8 biți” la întoarcere. **Prag:** pierderea ≤ referința + max(0,005; 2 × zgomotul).
**În modelul de memorie (`probe/memoria.py`, FĂCUT):** singur → 33 de straturi la 3 × 8 (247 M); refacerea stratului întreg dă mai
mult (39) cu aceiași biți.
**Verdict: MAI TÂRZIU.** Refacerea (fișa `M-recalcul-selectiv`) eliberează mai mult, cu aceiași biți și programe pe care le avem.
Mesa are sens doar dacă vrem peste ~40 de straturi și refacerea completă s-a dovedit prea lentă; și atunci întâi doar pe P (cel
mai mare și cel mai „rotunjibil”).
