# R · Cât valorează textul repetat (nopți la rând pe același text)

**Ce e:** când textul e puțin, îl citim de mai multe ori. O lucrare mare a măsurat cât valorează fiecare trecere în plus: primele
~4 treceri sunt aproape la fel de bune ca textul nou, apoi valoarea scade, iar după ~16 aproape nu mai aduce nimic. Ne dă o regulă:
câte nopți pe același text merită, și când e mai bine să aducem text nou decât să creștem modelul.

**Sursa (deschisă):** Muennighoff, Rush, Barak, Le Scao, Piktus, Tazi, Pyysalo, Wolf, Raffel — *Scaling Data-Constrained Language
Models* (arXiv 2305.16264, 2023; v5 citit), https://arxiv.org/html/2305.16264v5 — §3.1 (Ec. 5–6), §5, §6, §7 citite.

**Câștigul raportat și la ce mărime:** peste 400 de rulări, modele de la 10 M la 9 mld. (GPT-2, text C4). Până la 4 treceri,
diferența de pierdere e „neglijabilă” (la 8,7 mld.: doar +0,5 % față de text nou); câștiguri reale până la ~16 treceri; la 44 de
treceri modelele se strică. Formula: textul echivalent D' = U + U·R*·(1 − e^(−R/R*)), cu R = treceri − 1 și R* ≈ 15 (§6); la
parametri, surplusul se „uzează” mai repede decât textul (R*_N < R*_D, §5). Recomandarea lor (§5): cu text puțin, calculul în plus
merge mai ales în **treceri**, nu în **parametri**. Codul amestecat aduce ~2× text echivalent chiar la limbă naturală (până la
50 % cod fără pagubă, §7) — la noi nu se aplică direct (Adrian a scos `cod_instruct` din V1).

**La noi (socoteala `probe/retete.py`, cifre în `PREDICTIE.md` P-R1):** o noapte K-C1 de 304 min = 1,44 mld. de simboluri =
**1,07 treceri** prin ~1,34 mld. (cifra din 24 nov; amestecul V1 poate fi altul). Dacă modelul continuă noapte de noapte pe același
text, după 8 nopți textul echivalent e 81 % din cel nominal, iar a 9-a noapte aduce cât **0,6 nopți** pe text nou; după 16 nopți,
0,34. Plafonul formulei: ~21 mld. echivalent, oricât am repeta. La conversație (K-C1 trece de ~16 ori prin aceleași ~33.000 de
conversații, `PROBE-1.md`) suntem chiar la marginea „după 16 nu mai aduce”.

**Ce cere de la motor:** nimic. Doar alegerea ferestrelor (`ferestre.bin`) și socoteala treceri-pe-text la fiecare pachet.
**Costul:** zero la socoteală; proba de mai jos ~2 × 3 rulări mici pe procesor.
**Riscuri:** formula e potrivită pe C4 în engleză, cu un singur program cosinus, nu pe nopți la rând cu încălzire nouă; vocabularul,
limba și mărimea noastră sunt altele; nu știu câte nopți are în spate modelul de azi pe exact amestecul V1 (de cerut lui Kronos).

**Proba mică pe procesor (pentru e25-sim-a sau Kronos, model 4 × 256):** același număr de simboluri văzute S, trei brațe:
(a) S simboluri de text unic, o trecere; (b) S/4 text unic, 4 treceri; (c) S/16, 16 treceri; 2 semințe, nota pe text ținut deoparte
(nevăzut de niciun braț). **Pragul (scris acum):** „repetarea ține” dacă (b) − (a) ≤ 2 × zgomotul dintre semințe; „formula se
potrivește” dacă (c) − (a) cade la ±50 % de pierderea prezisă din D' (63 % din text echivalent la 17 treceri ⇒ pierderea modelului
mic pe 0,63 S, măsurată separat ca al patrulea braț). Ce NU spune: valoarea pentru Kronos mare; doar dacă regula ține pe română.

**Verdict: ÎNCERCĂM — primul la R.** Nu costă placa și nici cod în motor; răspunde la o întrebare care vine sigur: modelul mărit
(16 × 768) la 608 min trece de 2 ori prin text pe noapte, iar formula spune că, fără text nou, parametrii în plus se uzează repede.
Regula practică dacă proba ține: peste ~4 treceri cumulate pe același amestec, „mai mult text” bate „mai multe nopți” și „mai mare”.
