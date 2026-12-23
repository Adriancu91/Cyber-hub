# A · Antrenat cu memorie: Kronos învață la antrenare să folosească pozițiile care au avut același urmaș
**Ce e:** la ieșire, probabilitatea unui simbol primește, pe lângă scorul obișnuit, o sumă peste celelalte poziții din lot după care
a urmat chiar acel simbol, ponderată cu cât de asemănătoare sunt gândurile. Kronos învață astfel, din antrenare, să-și folosească
memoria: întâi pozițiile din aceeași fereastră, apoi alte ferestre din același document, apoi o magazie mare (ca la vecini).

**Sursa (deschisă):** Zhong, Lei, Chen — „Training Language Models with Memory Augmentation” (TRIME, arXiv 2022;
https://arxiv.org/abs/2205.12674v3, PDF https://arxiv.org/pdf/2205.12674). Licența: neafișată → doar ideea. Locul publicării
nu apare pe paginile citite. Am citit întreg ~55 % din PDF; ce e din anexe e marcat nesigur.
**Raportat (247 M, WikiText-103, test):** de bază 18,70; **doar memoria din aceeași fereastră: 17,76 (−1,8 % din pierdere), la
aceeași viteză (3.600 simboluri/s)**; + ferestrele din același document 17,64; + magazia mare 15,41 (−6,6 %), mai bun decât
vecinii simpli pe același model (16,37). Asemănarea: produs scalar împărțit la √d, pe intrarea ultimului FFN. Primele 5 % din pași
fără memorie („altfel instabil”). Pentru magazie: loturi din ferestre asemănătoare, alese cu căutarea simplă (BM25), și memoria
locală scoasă în 90 % din cazuri. Model mai mic (150 M, fereastră 150): 25,87 → 25,60 local, 22,66 cu documentul. Nu există în
lucrare o probă „modelul antrenat așa, rulat fără nicio memorie” la 247 M (cel cu magazie, doar cu memoria locală: 17,99 față de
18,04 la reglaj — aproape egal).

**La noi:** e varianta „la antrenare” a fișei vecinilor: aceeași magazie, dar Kronos e pregătit pentru ea (−6,6 % față de −5 %).
Memoria locală e o operație nouă pe placă, ca o atenție mascată „același simbol-țintă” peste fereastra de 512, înainte și înapoi
— ceva de scris de noi în motor, chiar în pierderea de la ieșire (inima pasului). Alegerea loturilor după BM25 se poate face pe
procesor, cu căutarea simplă din rezerva de date (`studiu/2026-12-23_data-pool/`).
**Ce cere de la motor:** pierdere nouă la ieșire (scorurile pozițiilor din lot, masca după țintă, normalizarea comună cu cei 16.384);
gradientul spre ele; programul cu 5 % fără memorie. **Costul:** ~1 săptămână de motor + proba „pas de aur” (fără memorie = la bit
cu azi); loturile BM25 pe procesor. **Riscuri:** atinge pierderea, deci orice greșeală strică toate antrenările; câștigul local e
mic (−1,8 %, cât zgomotul nostru dintre două antrenări, probabil); „merge și fără” nedovedit în lucrare.

**Proba mică pe procesor (propusă, după ce vecinii trec):** 4 × 256, timp egal; B0 de 2 ori (zgomotul) față de TRIME local; apoi
amândouă cu magazia (a) / (b) din fișa vecinilor. **Prag (scris acum):** TRIME + magazie (b) e mai bun decât B0 + magazie (b) cu
≥ 2 % și peste 2 × zgomotul, iar TRIME rulat fără nicio memorie nu e mai slab decât B0 peste zgomot.
**Verdict: MAI TÂRZIU** — merită doar dacă vecinii (fișa întâi) arată că magazia ajută la noi; abia atunci are rost să schimbăm
pierderea din motor ca Kronos să învețe s-o folosească.
