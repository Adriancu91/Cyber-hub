# SIM-2b · Regimul saturat — PREDICȚIA și regulile, scrise înainte de orice cifră nouă (23 dec 2026, ~19:55)

**SIMULARE pe procesor** (2 nuclee), aceleași date ca SIM-1/SIM-2 (Wikipedia în română, 8 MB, `date/MANIFEST.json`, refăcute azi identic: aceeași sumă SHA-256 și aceleași numere de simboluri). Modelul mic: 4 × 256, fereastră 128, lot 16, AdamW lr 1e-3 constant după 100 de pași de încălzire, tăiere a gradientului la 1,0 (exact ca în SIM-1/SIM-2). Codul nou: `cod/sim2b.py` (scris de noi).

## 0. Paza liniei de bază (înainte de comparații)
- **Reproducere:** rularea de aplatizare F pornește cu sămânța 1, deci primii 3.000 de pași trebuie să dea aceleași note ca B0-s1 din SIM-1 (`rezultate/sim1/B0-s1.json`). Prag: diferență ≤ 0,002 la fiecare notă comună. Altfel mă opresc și caut.
- **Scădere lină:** nota lui F scade fără salturi în sus mai mari de 0,02 între două note la rând, până la aplatizare.
- **Două mărimi:** din SIM-2 am deja 6 × 256 (L) și 4 × 256 (B0-s1) pe aceleași loturi (aceeași sămânță ⇒ aceleași ferestre). Le compar la aceiași pași și scriu limpede ce iese, inclusiv dacă cel mare e mai slab. Citesc din nou codul pentru greșeli de pornire (poziții, cap legat, straturi reziduale).

## 1. Aplatizarea (F)
- Note la fiecare 250 de pași. „Aplatizat” la pasul P (P ≥ 5.000, multiplu de 250) dacă **media ultimelor 3 note** (P−500, P−250, P) e mai mică decât media celor 3 note din jurul lui 0,8·P (rotunjit la 250) cu **mai puțin de 0,005**. Media pe 3 note e ca un singur zgomot de notă să nu declanșeze regula.
- Pe bucăți de câte cel mult 4.000 de pași (~17 min), cu starea salvată la capătul fiecărei bucăți. Plafon: 30.000 de pași; dacă nu se aplatizează până acolo, scriu asta și opresc proba.
- Starea de la P* (punctul aplatizat) e punctul de plecare comun al tuturor brațelor.

## 2. Brațele, de la P*
- **T = 3.000 de pași ai modelului 4 × 256** (aceeași T ca în SIM-2, aleasă acum, dinainte; 2T = 6.000). Timp egal prin raportul vitezelor r = t(4 straturi)/t(6 straturi), măsurat azi pe această mașină cu `cod/viteza.py`: brațele mărite fac round(r·3.000) și round(r·6.000) pași.
- **S-s1:** lăsat mic, aceeași ordine a ferestrelor ca G (aceeași stare a alegerii). **S-s2:** lăsat mic, alegerea ferestrelor repornită cu sămânța 2 → zgomotul = |S-s1 − S-s2|.
- **G-a:** mărit la P* la 6 × 256 după regula „Spread”: după al 2-lea și al 4-lea bloc se pune câte o copie a blocului de dedesubt, cu ieșirile (proj, out) la zero ⇒ modelul dă exact aceleași note. Optimizatorul: stările vechi păstrate; pentru parametrii noi m și v la zero, contorul de pași = P* (nu 0). Fără încălzire nouă.
- **G-b:** același model mărit, dar optimizator gol pentru toți parametrii (contor 0) și încălzire nouă de 100 de pași.
- Verificare de corectitudine: nota imediat după mărire diferă de cea dinainte cu ≤ 0,002 (ca SIM-2 (a)); altfel greșeală, oprire.

## 3. Pragurile (de la centru, 19:15; nu se schimbă)
- **„Mărirea ajută”** dacă G (G-a sau G-b, fiecare judecat separat) bate media lui S cu **≥ 0,01 la 2T** și diferența e și ≥ 2 × zgomotul; altfel „nu ajută” (sau „nedovedit”, dacă e sub 2 × zgomotul).
- **„Felul pornirii contează”** dacă |G-a − G-b| ≥ 0,005 la 2T, **sau** dacă unul are un **salt** în primii 100 de pași. „Salt” (definit acum): cea mai mare notă dintre pașii +10, +25, +50, +100 după mărire depășește nota de la P* cu ≥ 0,01. Pentru comparație măsor aceleași puncte și la S-s1.
- Raportez și notele la T, pentru toate brațele.

## 4. Ce cred că iese (predicția)
- Reproducerea trece (același cod, aceeași sămânță, aceeași bibliotecă), poate cu diferențe mici de rotunjire.
- Aplatizarea vine mai ales din **repetarea textului** (2,6 mil. simboluri; ~0,8 treceri la 1.000 de pași): cred P* între 8.000 și 14.000 de pași, cu nota în jur de 1,90–1,95. Lr constant ⇒ nota „tremură” puțin pe palier.
- Pe palier, modelul mic **nu mai câștigă** nimic în 2T, poate chiar pierde puțin (începe să învețe pe de rost).
- G: capacitate în plus, dar pe același text deja repetat. Cred că G **câștigă puțin la început, apoi învață și el pe de rost**; la 2T cred că G bate S cu **0,005–0,015** — adică la limita pragului de 0,01; înclin spre „nu ajută” sau „la limită”. Încredere mică.
- G-a vs G-b: cred că **G-b are un salt** (încălzirea nouă e scurtă, iar m și v goale pentru parametrii vechi deja învățați dau pași mari în primele zeci de pași) și rămâne puțin în urmă; G-a fără salt. Cred |G-a − G-b| la 2T sub 0,005, deci „felul pornirii contează” doar prin salt.

## 5. Ce nu va spune proba
Nimic despre Kronos sau despre placă. Palierul de aici e al unui model de 4 mil. parametri pe 8 MB de text repetat, cu lr constant — nu palierul unui model mare pe date multe.
