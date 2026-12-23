# A · Șirurile fără limită: cel mai lung șir de dinainte care apare în text mult, din tabloul de sufixe
**Ce e:** tot textul (zeci de miliarde de simboluri) stă sortat pe sufixe, pe disc sau în RAM. Pentru fiecare poziție căutăm cel mai
lung șir de dinainte care apare în text și numărăm ce a urmat după el. Rezultatul se amestecă la ieșire cu ce zice Kronos (λ, două
valori: una când urmașul e unic, alta când nu). Nu e nimic de antrenat; e doar numărare de text scris de oameni.

**Sursa (deschisă):** Liu, Min, Zettlemoyer, Choi, Hajishirzi — „Infini-gram: Scaling Unbounded n-gram Language Models to a
Trillion Tokens” (COLM 2024; https://arxiv.org/abs/2401.17377, https://arxiv.org/html/2401.17377v4). **Licența CC BY 4.0.**
**Raportat (din partea citită întreg):** 7 octeți pe simbol; 1,4 mii de mld. de simboluri construite în ~2 zile pe un nod de 128
de nuclee, cu 10 TB de disc; răspuns sub 20 ms la numărat, sub 200 ms pentru estimare; indexul rămâne pe disc. Autorii: poate
**strica scrierea liberă** (greșeli ciudate; amestecul „nu e gata” să înlocuiască modelul) și ajută mai puțin când modelul a citit
deja aceeași referință. **Nesigur (doar din rezumatul paginii):** GPT-2 117 M 22,86 → 13,58 (−17 % din pierdere, de la mine) cu
referință de 360 mld.; acord 47 % pe text uman, peste 75 % când șirul găsit are ≥ 16 simboluri; câștigul crește ~log cu referința.

**Ce am măsurat noi (`probe/memorie_ext.py`, procesorul din cloud; UD_Romanian-RRT, CC BY-SA 4.0; cuvinte, nu simbolurile
lui Kronos):** cu referință de 185 mii de cuvinte, tabelul dă cuvântului adevărat peste 50 % la doar **7,9 %** din cuvintele
nevăzute (5,4 % la 25 %, 6,5 % la 50 % din referință: ~+1,3 puncte la dublare); la 65 % din cuvinte ar spune „imposibil”. Doar
2,5 % din cuvinte au un șir găsit de ≥ 6, dar acolo acordul e 61 %. Concluzia: **nu face nimic cu text puțin**; trăiește doar din
textul mare. În 100 GB încap ~14 mld. de simboluri (SOCOTEALĂ).
**Legătura cu „Memoria numărată” (probabil, necercetat):** tabloul de sufixe dă numărătorile pentru orice lungime, deci ar putea
servi și tabelul COUNT (≤ 6, primii K) dintr-o singură structură de 7 octeți/simbol, în loc de tabele separate de 10–20 GB.
**Ce cere de la motor:** nimic pe placă; amestecul la ieșire, pe procesor, la notare și la răspuns. Codul: tabloul de sufixe în
bucăți (construcție în afara memoriei) + căutarea; scrise de noi (proba de azi e un început în Python curat).
**Costul:** descărcarea textului mare (FineWeb-2 românesc, „da”-ul lui Adrian, același ca la pasul 2 al „Memoriei numărate”) +
2–3 zile de cod. **Riscuri:** scurgeri (examene în referință); strică generarea dacă λ e mare; câștigul real la Kronos necunoscut.

**Proba mică (propusă, după ce textul mare există):** referință 1 mld. de simboluri, fără examene; Kronos 1.9 de noapte
amestecat la ieșire, λ ales pe text de reglaj. **Prag (scris acum):** română −2 % în biți pe octet, iar N2/N4 (cu generare) nu
scad. **Verdict: MAI TÂRZIU** — măsurat azi: la text puțin e aproape nul; are sens doar odată cu descărcarea mare, unde poate
deveni și „magazia” comună cu „Memoria numărată”.
