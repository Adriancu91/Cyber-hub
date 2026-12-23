# R · Lanțul de nopți: continuăm din punctul dinaintea răcirii (+ răcirea 1-√)

**Ce e:** azi fiecare noapte pornește din modelul „răcit” al nopții trecute (rata coborâtă la 0), îl „reîncălzește” și-l răcește
iar. Ideea: păstrăm și punctul de **dinaintea** răcirii; noaptea următoare continuă de acolo, la rata de vârf, fără încălzire, iar
răcirea se face doar pe o **ramură scurtă**, ca să avem nota. În plus, răcirea în formă 1-√ în loc de linie dreaptă.

**Sursa (deschisă):** Hägele, Bakouch, Kosson, Ben Allal, Von Werra, Jaggi — *Scaling Laws and Compute-Optimal Training Beyond Fixed
Training Durations* (arXiv 2405.18392, 2024, v3; CC BY-SA 4.0), https://arxiv.org/html/2405.18392v3 — §1–5 citite (anexele doar din
rezumat, nefolosite).

**Câștigul raportat și la ce mărime:** rata constantă + răcire scurtă egalează cosinusul; răcirea 1-√, (1 − √((n − (N − N_r))/N_r)),
e „constant mai bună” decât cea liniară (§3.2, Fig. 4; model de 210 M, SlimPajama 6B). La 1 mld. / 100 mld. de simboluri, nota pe
sarcini: 1-√ 20 % 46,23 față de liniar 20 % 46,20 — **foarte mic** (Fig. 8a). Răcirea mai lungă de ~20 % nu mai aduce (§3.2); la
rulări lungi ajung 5–10 % (Fig. 6). §3.1: se poate continua „cu rată mare” din punctele de dinaintea răcirii, fără vârfurile de
pierdere pe care le aduce reîncălzirea. §5: răcirile pe ramuri au înjumătățit calculul pentru legile de creștere.

**La noi (socoteala `probe/retete.py`, P-R1):** noaptea de azi: 5 % încălzire, 70 % la vârf, 25 % răcire liniară. În lanț, cu ramura de
10 %: **90 %** din noapte la vârf (+20 de puncte) și nicio încălzire după prima noapte. 1-√ singură scade aria ratei cu 4,9 %.
Ce avem deja (nu repet): L1 (răcire 20 % față de 25 %) a ieșit „la fel” (S167) — deci *lungimea* nu mai e de câștigat; aici e altceva:
*de unde* pornește noaptea următoare și *forma* răcirii.

**Ce cere de la motor:** (1) forma 1-√ în `ClockLr::at` și în `rata_dupa_ceas` (o linie fiecare); (2) un punct salvat la începutul
răcirii (există deja `antrenare punct-513`) și o pornire fără încălzire, cu m, v păstrate din punctul acela (azi la mărire se pornește
cu optimizatorul gol — aici e altă situație: același model, nu mărit). (3) Faza „pe bucăți” (primele 40 %) se face **o singură dată**
pe lanț, nu în fiecare noapte — schimbare de rețetă, nu de motor.
**Costul:** cod mic; placa: 2 × 152 min la probă, sau două lanțuri de câte 2 nopți scurte.
**Riscuri:** câștigul formei 1-√ e sub zgomotul nostru (0,003–0,0035); punctul de dinaintea răcirii are nota mai slabă (nu se dă
nimănui); faza pe bucăți o singură dată poate schimba câștigul L3/bucăți; m, v trebuie salvate cu punctul (memorie pe stick).

**Proba mică pe procesor (model 4 × 256):** două „nopți” de T pași fiecare, 2 semințe: (A) ca azi (WSD întreg, apoi a doua noapte
din modelul răcit, cu încălzire); (B) lanț (a doua noapte din punctul de dinaintea răcirii, fără încălzire, ramură 10 %); (C) = B cu
1-√. Nota pe text ținut deoparte, la capătul nopții a doua. **Pragul:** B ≤ A − 2 × zgomotul; C contează doar dacă C ≤ B − 2 × zgomotul.

**Verdict: ÎNCERCĂM — al doilea la R** (lanțul; forma 1-√ doar împreună cu el, singură e în zgomot). Se potrivește cu felul în care
lucrăm (nopți la rând, același model) și nu cere nicio operație nouă pe placă.
