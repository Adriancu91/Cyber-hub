# C · Stiva copiată întreagă (mărirea „pe verticală” cu factor 2–4, făcută devreme)
**Ce e:** modelul mic, după puțin antrenament, se pune de g ori unul peste altul: straturile 1…12, apoi iar 1…12 (copii
adevărate, **fără** ieșiri la zero). Modelul mare nu mai dă la început aceleași răspunsuri, dar pornește cu straturi deja
învățate peste tot. Lucrarea o compară cu copierea cu zero, cu pornirea la întâmplare și cu mărirea pe lățime: aceasta câștigă.

**Sursa (deschisă):** Du, Luo, Qiu, Huang, Shen, Cheng, Guo, Fu — „Stacking Your Transformers: A Closer Look at Model Growth for
Efficient LLM Pre-Training” (NeurIPS 2024; https://arxiv.org/abs/2405.15319v2, https://ar5iv.labs.arxiv.org/html/2405.15319).
Licența lucrării: neafișată pe pagina citită → doar ideea, cu vorbele noastre.
**Raportat:** 1,1 mld. (din 400 M antrenat 10 mld. simboluri, g = 4): **+49,1 %** viteză față de pornirea de la zero la 100 mld.;
7 mld.: aceeași pierdere cu 194 în loc de 300 mld. simboluri (**54,6 %**); 410 M la 750 mld.: 53,1 % la 400 mld., 31,0 % la 700 mld.
(câștigul scade spre capăt). Costul modelului mic e numărat. **g optim între 2 și 4** (recomandat 4); **devreme**: chiar 1 mld.
simboluri pe modelul mic ajută clar, dar 0 (stivă din model neantrenat) = ca de la zero. Păstrarea exactă a răspunsurilor
„nu e factorul hotărâtor”; 20 % zgomot adăugat ajută puțin, peste 20 % strică. Baza de 1 strat pierde; de 2 straturi câștigă.
Limitele lor: doar 2 configurații de g, rata de învățare neschimbată la mărire, fără explicație teoretică.

**De ce contează la noi:** SIM-2 (e25-sim-a, 23 dec) a făcut exact varianta pe care lucrarea o găsește mai slabă: g = 1,5,
straturi noi cu ieșirea zero, la jumătatea timpului → mai slab decât modelul mic la timp egal, dar mai bun decât cel mare de la
zero (cu 0,043). Și la S89/S95 (12 → 24) modelul crescut a învățat „aproape doar la răcire” (`idei/2026-11-10_kronos-mare-pe-ce-avem.md`).
**Ce cere de la motor:** aproape nimic: `model_mare::grow` cu o regulă nouă „stivă” (copia lui i în 12 + i, fără zerouri; m, v
noi la zero sau copiate — de ales prin probă). Forma 24 × 768 e deja în harta mărimilor.
**Costul:** 12 → 24 (g = 2, ~183 M) încape azi pe placă fără nicio idee din tema M, la limită (`probe/crestere-rezultat.txt`);
12 → 48 (g = 4, ~353 M) doar cu stratul refăcut + Adam-mini (fișele M). Mărirea în sine: secunde.
**Riscuri:** **pică G-1a** (notele se schimbă la mărire, prin construcție) → se combină cu rampa din `C-rampa-masca.md` ca să
treacă. Modelul nostru are deja multe ore (nu e „devreme”) — câștigul raportat scade când baza e lungă. Lucrările sunt de la 400 M
în sus, pe engleză; nimic la 100 M și nimic despre română.

**Proba mică pe procesor (propusă, aceeași mașină și text ca SIM-2: Wikipedia RO, CC BY-SA 4.0):** ținta 8 × 256, timp egal
T = 3.000 de pași de 4 × 256 (bugetele în `probe/crestere-rezultat.txt`). Brațe: **L8** de la zero (1.675 de pași); **Gz** 4 → 8
cu ieșirile zero, „printre” (regula de azi); **Gs** 4 → 8 stivă întreagă; Gz și Gs mărite la **10 %** din T (300 de pași mici,
apoi 1.507 mari); L8 de 2 ori (zgomotul). **Prag:** Gs mai bun decât L8 **și** decât Gz cu cel puțin 2 × zgomotul la T → regula
„stivă” trece la placă (după G-1 și DP). Altfel: rămâne regula de azi. De raportat și: nota imediat după mărire la Gs (cât strică).
**Verdict: ÎNCERCĂM — primul la tema 3.** Cost aproape zero, explică de ce SIM-2 n-a ieșit, și 24 × 768 încape fără nimic nou.
